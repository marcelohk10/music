#!/usr/bin/env python3
"""Refresh public track links, keeping recording versions distinct.

Run from any directory: python3 scripts/gerar_links.py
No credentials required. Sources: Apple/Deezer public catalogs, Spotify
playlist already linked by this site, and the site's YouTube catalog.
Only exact normalized artist/title matches are joined; parentheses are
normalized as punctuation, never discarded together with their contents.
"""
import concurrent.futures
import html
import json
import re
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
ARTIST = 'Marcelo Hacker'
APPLE_ARTIST_ID = 1792285627
DEEZER_ARTIST_ID = 300429321


def norm(text):
    text = unicodedata.normalize('NFD', text or '')
    return re.sub(r'[^a-z0-9]+', ' ', ''.join(
        c for c in text.lower() if not unicodedata.combining(c))).strip()


def get(url, **kwargs):
    response = requests.get(url, timeout=30, **kwargs)
    response.raise_for_status()
    return response


def embed(kind, ident):
    page = get(f'https://open.spotify.com/embed/{kind}/{ident}').text
    match = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', page)
    if not match:
        raise ValueError('Spotify embed has no public track metadata')
    # Retain public entity only; never save session/settings from this page.
    return json.loads(match[1])['props']['pageProps']['state']['data']['entity']


def main():
    rows = {}
    warnings = []

    def row(title):
        key = norm(title)
        return rows.setdefault(key, dict(nome=title, slug=key, spotify='', apple='',
                                         youtube='', deezer='', amazon='', fontes={}))

    def put(title, platform, url, source):
        item = row(title)
        # First exact title match wins deterministically, not a fuzzy match.
        if not item[platform]:
            item[platform] = url
            item['fontes'][platform] = source

    apple_url = 'https://itunes.apple.com/search'
    apple = get(apple_url, params=dict(term=ARTIST, entity='song', country='BR', limit=200)).json()
    for t in apple['results']:
        if t.get('artistId') == APPLE_ARTIST_ID and t.get('kind') == 'song' and t.get('isStreamable'):
            put(t['trackName'], 'apple', t['trackViewUrl'], apple_url)
            item = row(t['trackName'])
            item['artwork'] = t.get('artworkUrl100', '').replace('100x100', '600x600')
            release = dict(album=t['collectionName'], collectionId=t['collectionId'],
                           datePublished=t['releaseDate'][:10], durationSeconds=round(t['trackTimeMillis']/1000),
                           genre=t.get('primaryGenreName', ''), trackNumber=t.get('trackNumber'),
                           url=t['trackViewUrl'], albumUrl=t.get('collectionViewUrl', ''),
                           artistId=t['artistId'])
            item.setdefault('releases', []).append(release)
            for field in ['album', 'datePublished', 'durationSeconds', 'genre', 'trackNumber', 'collectionId', 'albumUrl']:
                item.setdefault(field, release[field])

    url = 'https://api.deezer.com/search?q=Marcelo%20Hacker&limit=100'
    for _ in range(10):
        data = get(url).json()
        for t in data.get('data', []):
            if t.get('artist', {}).get('id') == DEEZER_ARTIST_ID and t.get('readable'):
                put(t['title'], 'deezer', t['link'], url)
                item = row(t['title'])
                item.setdefault('durationSeconds', t.get('duration'))
                item.setdefault('album', t.get('album', {}).get('title', ''))
                item.setdefault('artwork', t.get('album', {}).get('cover_big', ''))
        url = data.get('next')
        if not url:
            break

    # Existing local YouTube catalog, including version labels.
    catalog = (ROOT / 'catalogo.html').read_text()
    section = catalog.split('<div class="catalog"', 1)[1].split('</div>', 1)[0]
    videos = re.findall(r'<a href="https://www.youtube.com/watch\?v=([\w-]{11})"[^>]*>([^<]+)</a>', section)

    def verify_video(pair):
        video, title = pair
        title = html.unescape(title)
        try:
            data = get('https://www.youtube.com/oembed', params={
                'url': f'https://www.youtube.com/watch?v={video}', 'format': 'json'}).json()
            if norm(data['title']) == norm(title) and norm(data.get('author_name')) in {
                    norm(ARTIST + ' - Topic'), norm(ARTIST + ' - Tema'), norm(ARTIST)}:
                return title, video
            warnings.append(f'YouTube: metadados divergentes para {title}')
        except Exception as exc:
            warnings.append(f'YouTube: não confirmado {title}: {type(exc).__name__}')
        return None

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for result in pool.map(verify_video, videos):
            if result:
                title, video = result
                put(title, 'youtube', f'https://music.youtube.com/watch?v={video}', 'YouTube oEmbed')
                row(title)['nome'] = title

    try:
        playlist = embed('playlist', '29tN4b3SS1Bpq0vrmU1U5T')
        spotify_tracks = list(playlist['trackList'])
        # Public artist metadata supplies additional exact tracks.
        artist = embed('artist', '3UcKjSUwvD2vVVGTCvi8Bd')
        spotify_tracks += artist.get('trackList', [])
        for t in spotify_tracks:
            if norm(t.get('subtitle')) == norm(ARTIST) and t.get('isPlayable') and t['uri'].startswith('spotify:track:'):
                put(t['title'], 'spotify', 'https://open.spotify.com/track/' + t['uri'].split(':')[-1],
                    'Spotify public embed metadata')
    except Exception as exc:
        warnings.append(f'Spotify indisponível: {type(exc).__name__}')

    result = dict(gerado_em=datetime.now(timezone.utc).isoformat(), artista=ARTIST,
                  faixas=sorted(rows.values(), key=lambda r: r['slug']), avisos=sorted(warnings))
    (ROOT / 'links.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    (ROOT / 'scripts/streaming-links.js').write_text(
        '// Generated by scripts/gerar_links.py; exact artist/title matches only.\n'
        'window.STREAMING_LINKS = ' + json.dumps({r['slug']: r for r in result['faixas']},
                                               ensure_ascii=False, indent=2) + ';\n')
    report = ['# Links de faixas', '', f"Atualizado: {result['gerado_em']}", '',
              'Correspondência exata de título e artista; versões preservadas. Vazio = botão oculto.', '',
              '| Faixa | Spotify | Apple | YouTube Music | Deezer | Amazon |',
              '| --- | --- | --- | --- | --- | --- |']
    for r in result['faixas']:
        report.append('| ' + r['nome'] + ' | ' + ' | '.join(
            f'[Faixa]({r[p]})' if r[p] else '—' for p in ['spotify', 'apple', 'youtube', 'deezer', 'amazon']) + ' |')
    report += ['', '## Verificações pendentes', ''] + sorted(warnings)
    (ROOT / 'LINKS_PLATAFORMAS.md').write_text('\n'.join(report) + '\n')
    print(f'{len(rows)} títulos/versões distintos')
    for p in ['spotify', 'apple', 'youtube', 'deezer', 'amazon']:
        print(p, sum(bool(r[p]) for r in rows.values()))
    print(f'{len(warnings)} verificações pendentes; ver LINKS_PLATAFORMAS.md')


if __name__ == '__main__':
    main()
