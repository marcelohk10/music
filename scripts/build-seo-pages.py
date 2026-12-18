#!/usr/bin/env python3
"""Build crawlable music and album pages from the verified link catalog."""
import html
import json
import re
import unicodedata
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
BASE = 'https://marcelohk10.github.io/music/'
DATA = json.loads((ROOT / 'links.json').read_text(encoding='utf-8'))
TRACKS = DATA['faixas']


def esc(value):
    return html.escape(str(value or ''), quote=True)


def slug(value):
    value = unicodedata.normalize('NFKD', value or '')
    value = ''.join(char for char in value if not unicodedata.combining(char)).lower()
    return re.sub(r'[^a-z0-9]+', '-', value).strip('-')


def duration(seconds):
    if not seconds:
        return ''
    return f'{int(seconds)//60}:{int(seconds)%60:02d}'


def page_shell(title, description, canonical, body, schema, image='', prefix='../'):
    image = image or 'default-cover.jpg'
    return f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(description[:155])}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{esc(canonical)}">
<meta property="og:type" content="music.song"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description[:200])}"><meta property="og:url" content="{esc(canonical)}">
<meta property="og:image" content="{esc(image if image.startswith('http') else BASE+image)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description[:200])}"><meta name="twitter:image" content="{esc(image if image.startswith('http') else BASE+image)}">
<link rel="stylesheet" href="{esc(prefix)}scripts/seo-content.css">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-2VQ0ZJ5JEY"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-2VQ0ZJ5JEY',{{transport:'beacon'}});</script>
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False).replace('</','<\\/')}</script>
</head><body><a class="skip" href="#main">Pular para o conteúdo</a><div class="wrap">
<nav class="site-nav" aria-label="Navegação principal"><a class="brand" href="{esc(prefix)}">Marcelo Hacker</a><a href="{esc(prefix)}musicas.html">Todas as músicas</a><a href="{esc(prefix)}catalogo.html">Discografia</a><a href="{esc(prefix)}guia-musica-brasileira.html">Guia de música brasileira</a><a href="{esc(prefix)}ouvir.html">Ouvir por clima</a><a href="https://www.instagram.com/marcelo_hacker_/" target="_blank" rel="noopener noreferrer">Instagram @marcelo_hacker_</a></nav>
{body}<footer><a href="{esc(prefix)}">Início</a><a href="{esc(prefix)}musicas.html">Músicas</a><a href="{esc(prefix)}catalogo.html">Discografia</a><a href="{esc(prefix)}guia-musica-brasileira.html">Guia de música brasileira</a><a href="https://www.instagram.com/marcelo_hacker_/">Instagram oficial</a><p>Marcelo Hacker · Catálogo de música brasileira. Os gêneros informados nas fichas refletem os metadados das plataformas consultadas.</p></footer>
</div></body></html>'''


def make_track(track, albums):
    name = track['nome']
    filename = slug(name) + '.html'
    relative = 'faixas/' + filename
    url = BASE + relative
    album = track.get('album') or 'Lançamento de Marcelo Hacker'
    genre = track.get('genre') or ''
    album_slug = slug(album)
    album_tracks = albums.get(album, [])
    siblings = [t for t in album_tracks if t['slug'] != track['slug']][:5]
    yt = track.get('youtube') or ''
    video_id = re.search(r'[?&]v=([A-Za-z0-9_-]{11})', yt)
    artwork = track.get('artwork') or (f'https://i.ytimg.com/vi/{video_id[1]}/hqdefault.jpg' if video_id else BASE+'default-cover.jpg')
    ver = next((x for x in ['(Ao Vivo)', '(Remix)', '(Acústico)', '(Cover)', 'Ao Vivo', 'Remix', 'Acústico', 'Cover'] if x.lower() in name.lower()), '')
    intro = f'{name} é uma faixa de Marcelo Hacker'
    if album_tracks:
        intro += f' incluída em {album}'
    if genre:
        intro += f'. A plataforma Apple Music classifica este lançamento como {genre}'
    intro += '. Confira o nome completo e a versão desta gravação antes de escolher onde ouvir.'
    facts = [('<dt>Artista</dt><dd>Marcelo Hacker</dd>')]
    if album_tracks:
        facts.append(f'<div><dt>Álbum ou projeto</dt><dd><a href="../albuns/{esc(album_slug)}.html">{esc(album)}</a></dd></div>')
    else:
        facts.append(f'<div><dt>Lançamento</dt><dd>{esc(album)}</dd></div>')
    if genre:
        facts.append(f'<div><dt>Gênero informado no catálogo Apple</dt><dd>{esc(genre)}</dd></div>')
    if track.get('datePublished'):
        facts.append(f'<div><dt>Data de lançamento</dt><dd><time datetime="{esc(track["datePublished"])}">{esc(track["datePublished"])}</time></dd></div>')
    if duration(track.get('durationSeconds')):
        facts.append(f'<div><dt>Duração informada</dt><dd>{duration(track["durationSeconds"])}</dd></div>')
    if ver:
        facts.append(f'<div><dt>Versão</dt><dd>{esc(ver.strip("()"))}</dd></div>')
    platforms = [('YouTube Music', track.get('youtube')), ('Spotify', track.get('spotify')),
                 ('Apple Music', track.get('apple')), ('Deezer', track.get('deezer')),
                 ('Amazon Music', track.get('amazon'))]
    buttons = ''.join(f'<a class="button secondary" href="{esc(link)}" target="_blank" rel="noopener noreferrer">Ouvir no {esc(label)}</a>' for label, link in platforms if link)
    if yt:
        buttons += f'<a class="button" href="https://www.youtube.com/watch?v={video_id[1]}" target="_blank" rel="noopener noreferrer">Assistir vídeo oficial no YouTube</a>'
    if not buttons:
        buttons = '<p class="note">Os links de reprodução desta faixa ainda não foram confirmados.</p>'
    more = ''
    if siblings:
        more = '<section class="panel"><h2>Outras faixas do mesmo projeto</h2><div class="grid">' + ''.join(
            f'<a class="tile" href="{esc(slug(t["nome"]))}.html"><strong>{esc(t["nome"])}</strong><small>{esc(t.get("genre") or "Faixa do catálogo")}</small></a>'
            for t in siblings) + '</div></section>'
    if yt:
        player = f'<script data-track-page data-track="{esc(name)}" data-youtube-id="{video_id[1]}" src="../scripts/track-page.js" defer></script>'
    else:
        player = '<script data-track-page data-track="'+esc(name)+'" src="../scripts/track-page.js" defer></script>'
    body = f'''<main id="main"><nav class="crumbs" aria-label="Trilha de navegação"><a href="../">Início</a><span>›</span><a href="../musicas.html">Músicas</a>{f'<span>›</span><a href="../albuns/{esc(album_slug)}.html">{esc(album)}</a>' if album_tracks else ''}<span>›</span><span>{esc(name)}</span></nav>
<header class="hero"><img class="cover" src="{esc(artwork)}" alt="Capa de {esc(album)}, lançamento de Marcelo Hacker" loading="eager"><div><div class="eyebrow">Música de Marcelo Hacker</div><h1>{esc(name)}</h1><p class="intro">{esc(intro)}</p></div></header>
<section class="card"><h2>Ouça {esc(name)}</h2><p>Escolha a plataforma em que você prefere ouvir. Cada botão leva à página da faixa quando o link direto está disponível.</p>{buttons}</section>
<section class="panel"><h2>Ficha da gravação</h2><dl class="facts">{''.join(facts)}</dl></section>{player}{more}
<section class="panel"><h2>Descubra mais música brasileira</h2><p>Explore outros títulos no <a href="../musicas.html">catálogo completo de Marcelo Hacker</a> ou leia o <a href="../guia-musica-brasileira.html">guia de gêneros e referências da música brasileira</a>.</p></section></main>'''
    schema = {'@context':'https://schema.org','@type':'MusicRecording','name':name,
              'byArtist':{'@type':'MusicGroup','name':'Marcelo Hacker','url':BASE+'catalogo.html'},
              'url':url,'inLanguage':'pt-BR','image':artwork}
    if track.get('datePublished'): schema['datePublished'] = track['datePublished']
    if duration(track.get('durationSeconds')): schema['duration'] = f'PT{int(track["durationSeconds"])//60}M{int(track["durationSeconds"])%60}S'
    if genre: schema['genre'] = genre
    if yt: schema['sameAs'] = [track['youtube']]
    target = ROOT / 'faixas' / filename
    if not target.exists():
        target.write_text(page_shell(name+' — Marcelo Hacker | Música oficial', intro, url, body, schema, artwork), encoding='utf-8')
    return relative


def main():
    albums = defaultdict(list)
    for track in TRACKS:
        if track.get('album'):
            albums[track['album']].append(track)
    pages = []
    for track in TRACKS:
        pages.append(make_track(track, albums))

    # Static track pages share the same verified-link resolver as the dynamic
    # listener page. This also upgrades older hand-written pages on rebuild.
    for track_page in sorted((ROOT / 'faixas').glob('*.html')):
        markup = track_page.read_text(encoding='utf-8')
        if 'scripts/streaming-links.js' not in markup:
            scripts = ('<script src="../scripts/streaming-links.js" defer></script>\n'
                       '<script src="../scripts/streaming-resolver.js" defer></script>\n')
            markup = markup.replace('</head>', scripts + '</head>', 1)
            track_page.write_text(markup, encoding='utf-8')

    (ROOT / 'albuns').mkdir(exist_ok=True)
    album_pages = []
    for album, tracks in sorted(albums.items()):
        group = next((r for r in tracks if r.get('albumUrl') or r.get('collectionId')), tracks[0])
        album_url = BASE + 'albuns/' + slug(album) + '.html'
        art = group.get('artwork') or BASE+'default-cover.jpg'
        year = (group.get('datePublished') or '')[:4]
        genre = group.get('genre') or ''
        cards = ''.join(
            f'<li><a class="tile" href="../faixas/{esc(slug(t["nome"]))}.html"><strong>{esc(t["nome"])}</strong><small>{esc(t.get("genre") or "Faixa do projeto")}{(" · " + duration(t["durationSeconds"])) if t.get("durationSeconds") else ""}</small></a></li>'
            for t in tracks)
        desc = f'{album}, projeto de Marcelo Hacker com {len(tracks)} faixas.' + (f' Lançado em {year}.' if year else '') + (f' Classificado como {genre} no catálogo.' if genre else '')
        body = f'''<main id="main"><nav class="crumbs"><a href="../">Início</a><span>›</span><a href="../musicas.html">Músicas</a><span>›</span><span>{esc(album)}</span></nav>
<header class="hero"><img class="cover" src="{esc(art)}" alt="Capa de {esc(album)}, de Marcelo Hacker"><div><div class="eyebrow">Discografia de Marcelo Hacker</div><h1>{esc(album)}</h1><p class="intro">{esc(desc)} Esta página reúne os títulos identificados neste projeto e oferece a ficha de cada faixa.</p></div></header>
<section class="card"><h2>Faixas de {esc(album)}</h2><p>{len(tracks)} títulos identificados no catálogo. Abra uma música para conferir sua versão, duração e links de reprodução disponíveis.</p><ul class="catalog-list">{cards}</ul></section><p><a href="../guia-musica-brasileira.html">Leia também: guia de gêneros da música brasileira</a></p></main>'''
        schema = {'@context':'https://schema.org','@type':'MusicAlbum','name':album,'byArtist':{'@type':'MusicGroup','name':'Marcelo Hacker'},'url':album_url,'image':art,'numTracks':len(tracks),'track':[{'@type':'MusicRecording','name':t['nome'],'url':BASE+'faixas/'+slug(t['nome'])+'.html'} for t in tracks]}
        if year: schema['datePublished'] = year
        if genre: schema['genre'] = genre
        target = ROOT/'albuns'/(slug(album)+'.html')
        if not target.exists():
            target.write_text(page_shell(album+' — Faixas e discografia | Marcelo Hacker',desc,album_url,body,schema,art),encoding='utf-8')
        album_pages.append('albuns/'+slug(album)+'.html')

    # Static, searchable list; JavaScript filters only after the complete links are in HTML.
    items = []
    for t in sorted(TRACKS,key=lambda r:r['nome'].casefold()):
        path='faixas/'+slug(t['nome'])+'.html'
        metadata=' · '.join(x for x in [t.get('album',''),t.get('genre',''),duration(t.get('durationSeconds'))] if x)
        items.append(f'<li><a class="tile" href="{esc(path)}"><strong>{esc(t["nome"])}</strong><small>{esc(metadata or "Música de Marcelo Hacker")}</small></a></li>')
    description=f'Lista de {len(TRACKS)} músicas e versões de Marcelo Hacker, com páginas individuais, álbuns, datas e links para ouvir.'
    body=f'''<main id="main"><nav class="crumbs"><a href="index.html">Início</a><span>›</span><span>Todas as músicas</span></nav>
<header><div class="eyebrow">Catálogo musical</div><h1>Músicas de Marcelo Hacker</h1><p class="intro">Pesquise pelo nome da faixa, álbum ou gênero. Cada resultado abre uma página com a versão exata e os links disponíveis para ouvir.</p></header>
<section class="panel"><label for="catalog-search"><strong>Buscar no catálogo</strong></label><p><input class="search" id="catalog-search" type="search" placeholder="Ex.: Noite Sem Lua, remix, pop…" autocomplete="off"></p><p id="catalog-count" aria-live="polite">{len(TRACKS)} músicas</p><ul id="track-list" class="catalog-list">{''.join(items)}</ul></section>
<nav class="toc"><a href="catalogo.html">Discografia e letras</a><a href="guia-musica-brasileira.html">Guia de música brasileira</a><a href="ouvir.html">Ouvir por clima</a></nav></main>
<script src="scripts/catalog-filter.js" defer></script>'''
    schema={'@context':'https://schema.org','@type':'CollectionPage','name':'Músicas de Marcelo Hacker','url':BASE+'musicas.html','description':description,'mainEntity':{'@type':'ItemList','numberOfItems':len(TRACKS),'itemListElement':[{'@type':'ListItem','position':i+1,'name':t['nome'],'url':BASE+'faixas/'+slug(t['nome'])+'.html'} for i,t in enumerate(sorted(TRACKS,key=lambda r:r['nome'].casefold()))]}}
    (ROOT/'musicas.html').write_text(page_shell('Músicas de Marcelo Hacker — Todas as faixas e versões',description,BASE+'musicas.html',body,schema,prefix=''),encoding='utf-8')

    genre_groups = defaultdict(list)
    for track in TRACKS:
        if track.get('genre'):
            genre_groups[track['genre']].append(track)
    genres = ''.join(f'<li><strong>{esc(g)}</strong>: {len(items)} lançamentos marcados assim nas fichas consultadas.</li>' for g,items in sorted(genre_groups.items()))
    guide_description = 'Guia de música brasileira com caminhos para conhecer pop, sertanejo e rap, artistas de referência e as faixas de Marcelo Hacker.'
    guide_body = f'''<main id="main" class="article"><nav class="crumbs"><a href="index.html">Início</a><span>›</span><span>Guia de música brasileira</span></nav>
<header><div class="eyebrow">Escuta, gêneros e repertórios</div><h1>Um guia para explorar música brasileira</h1><p class="intro">Música brasileira reúne tradições, cenas locais e experiências muito diferentes. Este guia é um ponto de partida: apresenta algumas referências conhecidas, mostra como distinguir gêneros e versões, e conecta esses caminhos ao catálogo independente de Marcelo Hacker.</p></header>
<section id="catalogo"><h2>O que aparece neste catálogo</h2><p>Os metadados atuais das gravações de Marcelo Hacker registram gêneros como:</p><ul>{genres}</ul><p>Essas etiquetas descrevem como cada faixa está classificada no catálogo consultado. Uma palavra no título, como “acústico” ou “remix”, identifica uma versão ou proposta e não determina, sozinha, o gênero da gravação.</p><p>Explore as <a href="musicas.html">{len(TRACKS)} músicas e versões listadas</a> ou visite a <a href="catalogo.html">discografia e as letras disponíveis</a>.</p></section>
<section id="sertanejo"><h2>Sertanejo: repertório, narrativa e versões</h2><p>Para entender as muitas formas do sertanejo, vale ouvir repertórios de épocas e artistas diferentes. Marília Mendonça, cantora e compositora goiana, é uma referência central do feminejo e da presença de narradoras no sertanejo contemporâneo; o <a href="https://dicionariompb.com.br/artista/marilia-mendonca/" target="_blank" rel="noopener noreferrer">Dicionário Cravo Albin</a> documenta sua trajetória e discografia.</p><p>Na discografia de Marcelo Hacker, <a href="albuns/sertanejo-remix.html">Sertanejo (Remix)</a> reúne versões remixadas, enquanto as páginas de <a href="faixas/noite-sem-lua-ao-vivo.html">Noite Sem Lua (Ao Vivo)</a> e <a href="faixas/noite-sem-lua-remix.html">Noite Sem Lua (Remix)</a> mantêm cada versão identificada pelo título. O nome completo ajuda a chegar à gravação pretendida.</p></section>
<section id="pop-funk"><h2>Pop, funk e música urbana</h2><p>O pop circula por diferentes ritmos e formatos; o funk tem cenas e histórias próprias, ligadas às comunidades que o criaram. Anitta oferece um exemplo de artista brasileira cuja obra transita por funk e pop: o <a href="https://dicionariompb.com.br/artista/anitta/" target="_blank" rel="noopener noreferrer">Dicionário Cravo Albin</a> registra projetos como <em>Funk Generation</em> e a passagem por outros ritmos.</p><p>Para conhecer as gravações de Marcelo Hacker que aparecem como pop no catálogo, comece por <a href="faixas/bonita-bonita.html">Bonita Bonita</a> ou explore o EP <a href="albuns/pop-piratas-brasil-ep.html">Pop Piratas Brasil</a>. <a href="faixas/calore.html">Calorê</a> e <a href="faixas/bandido-acustico.html">Bandido Acústico</a> estão marcadas como música latina urbana na Apple Music. Cada página informa o lançamento e apresenta os links de reprodução encontrados.</p></section>
<section id="rap"><h2>Rap: palavra, ritmo e contexto</h2><p>O rap convida a prestar atenção à métrica, à voz e à história contada nos versos. Os Racionais MC’s, grupo formado em São Paulo em 1988, são uma referência fundamental para conhecer o rap nacional. O <a href="https://dicionariompb.com.br/grupo/racionais-mcs/" target="_blank" rel="noopener noreferrer">Dicionário Cravo Albin</a> apresenta os integrantes, a discografia e a trajetória do grupo.</p><p>No catálogo de Marcelo Hacker, <a href="faixas/paraiso-do-crime-inspired-rap-remix.html">Paraíso do Crime (Inspired Rap Remix)</a> identifica a influência no próprio nome, sem sugerir participação de outro artista. A faixa integra <a href="albuns/la-lutita-de-classe-bebe.html">La Lutita de Classe Bebe</a>.</p></section>
<section id="mpb"><h2>MPB, tropicalismo e escuta de repertório</h2><p>MPB é um termo amplo, usado para repertórios e movimentos de períodos diferentes. Para conhecer o tropicalismo e a obra de Caetano Veloso, um caminho concreto é ouvir o álbum coletivo <em>Tropicália ou Panis et Circensis</em> e consultar a <a href="https://www.caetanoveloso.com.br/discografia/tropicalia-ou-panis-et-circensis/" target="_blank" rel="noopener noreferrer">discografia oficial de Caetano Veloso</a>. Uma seleção de discos torna a história musical mais fácil de explorar do que uma lista solta de palavras-chave.</p></section>
<section id="versoes"><h2>Ao vivo, remix, acústico e cover</h2><ul><li><strong>Ao vivo:</strong> o título identifica uma gravação de apresentação.</li><li><strong>Remix:</strong> sinaliza uma versão remixada; consulte a página para identificar a faixa e o lançamento associados.</li><li><strong>Acústico:</strong> indica uma proposta de arranjo, mas o gênero deve ser conferido pelos metadados do lançamento.</li><li><strong>Cover:</strong> identifica uma interpretação de uma composição já existente.</li></ul><p>Compare <a href="faixas/enganar-a-dor.html">Enganar a Dor</a> com <a href="faixas/enganar-a-dor-remix.html">Enganar a Dor (Remix)</a>, e <a href="faixas/bandido-cover.html">Bandido (Cover)</a> com <a href="faixas/bandido-acustico.html">Bandido Acústico</a>. São gravações e títulos distintos no catálogo.</p></section>
<section id="sobre"><h2>Sobre Marcelo Hacker</h2><p>Marcelo Hacker publica um catálogo independente de música brasileira com faixas de pop, sertanejo, música latina urbana e projetos de remix. O catálogo reúne singles, EPs, álbuns e versões ao vivo, com títulos e créditos apresentados nas páginas de cada lançamento. Em “Calorê”, por exemplo, os créditos do lançamento identificam Marcelo Hacker como compositor e letrista.</p><p>Conheça a <a href="sobre-marcelo-hacker.html">página do artista</a>, siga o perfil oficial no <a href="https://www.instagram.com/marcelo_hacker_/" target="_blank" rel="noopener noreferrer">Instagram @marcelo_hacker_</a> ou escolha uma faixa no <a href="musicas.html">catálogo completo</a>.</p></section>
<p class="source-note">As referências a Marília Mendonça, Anitta, Racionais MC’s e Caetano Veloso indicam artistas para pesquisa e escuta. Elas não significam que esses artistas participem das gravações de Marcelo Hacker.</p></main>'''
    guide_schema={'@context':'https://schema.org','@type':'Article','headline':'Um guia para explorar música brasileira','description':guide_description,'inLanguage':'pt-BR','mainEntityOfPage':BASE+'guia-musica-brasileira.html','author':{'@type':'Organization','name':'Marcelo Hacker — Discografia oficial'},'about':[{'@type':'MusicGenre','name':g} for g in sorted(genre_groups)]}
    (ROOT/'guia-musica-brasileira.html').write_text(page_shell('Guia de música brasileira: gêneros e artistas | Marcelo Hacker',guide_description,BASE+'guia-musica-brasileira.html',guide_body,guide_schema,prefix=''),encoding='utf-8')

    about_description='Conheça Marcelo Hacker, os projetos e os gêneros presentes em seu catálogo de música brasileira.'
    about_body='''<main id="main" class="article"><nav class="crumbs"><a href="index.html">Início</a><span>›</span><span>Sobre Marcelo Hacker</span></nav><header><div class="eyebrow">Artista e catálogo oficial</div><h1>Marcelo Hacker</h1><p class="intro">Um catálogo independente de música brasileira, com singles, álbuns e diferentes versões para ouvir e explorar.</p></header>
<section><h2>Sobre o artista</h2><p>Marcelo Hacker publica músicas em português e projetos que passam por pop, sertanejo, música latina urbana e rap. Os títulos, créditos, versões e links de cada lançamento estão reunidos em páginas individuais para facilitar a descoberta e a escuta.</p><p>O catálogo combina singles como <a href="faixas/calore.html">Calorê</a>, <a href="faixas/bonita-bonita.html">Bonita Bonita</a> e <a href="faixas/bandido-acustico.html">Bandido Acústico</a> com projetos como <a href="albuns/sertanejo-remix.html">Sertanejo (Remix)</a>, <a href="albuns/revolucao-remix.html">Revolução (Remix)</a> e <a href="albuns/la-lutita-de-classe-bebe.html">La Lutita de Classe Bebe</a>.</p><p>Os créditos publicados para “Calorê” identificam Marcelo Hacker como compositor e letrista. Para outros lançamentos, consulte os créditos e dados específicos exibidos pela plataforma de música.</p></section>
<section><h2>Encontre uma música</h2><p>Pesquise por título, versão, álbum ou gênero no <a href="musicas.html">catálogo completo</a>. Para conhecer referências de pop brasileiro, sertanejo e rap, consulte o <a href="guia-musica-brasileira.html">guia de música brasileira</a>.</p><p>Instagram oficial: <a href="https://www.instagram.com/marcelo_hacker_/" target="_blank" rel="noopener noreferrer">@marcelo_hacker_</a>.</p></section></main>'''
    about_schema={'@context':'https://schema.org','@type':'MusicGroup','name':'Marcelo Hacker','url':BASE+'sobre-marcelo-hacker.html','genre':sorted(genre_groups),'sameAs':['https://www.instagram.com/marcelo_hacker_/','https://www.youtube.com/channel/UCu_bso2vSgtbnhvvf4s4QjQ','https://music.apple.com/br/artist/marcelo-hacker/1792285627','https://open.spotify.com/artist/3UcKjSUwvD2vVVGTCvi8Bd','https://www.deezer.com/artist/300429321']}
    (ROOT/'sobre-marcelo-hacker.html').write_text(page_shell('Marcelo Hacker — Artista de música brasileira',about_description,BASE+'sobre-marcelo-hacker.html',about_body,about_schema,prefix=''),encoding='utf-8')

    # Build structured-data and sitemap from the actual static routes, omitting
    # generic query-string shells so Google sees one canonical page per recording.
    import re as _re
    catalog_path=ROOT/'catalogo.html'
    catalog_html=catalog_path.read_text(encoding='utf-8')
    schema_block=_re.search(r'(<script\s+type="application/ld\+json"\s*>\s*)(.*?)(\s*</script>)',catalog_html,_re.S)
    if schema_block:
        try: obj=json.loads(schema_block.group(2))
        except (ValueError,TypeError): obj={}
        if obj.get('@type')=='MusicGroup':
            obj['track']=[{'@type':'MusicRecording','name':t['nome'],'byArtist':{'@type':'MusicGroup','name':'Marcelo Hacker'},'url':BASE+'faixas/'+slug(t['nome'])+'.html'} for t in TRACKS]
            obj['sameAs']=list(dict.fromkeys((obj.get('sameAs') or [])+['https://www.instagram.com/marcelo_hacker_/','https://open.spotify.com/artist/3UcKjSUwvD2vVVGTCvi8Bd']))
            replacement=schema_block.group(1)+json.dumps(obj,ensure_ascii=False,indent=2)+schema_block.group(3)
            catalog_html=catalog_html[:schema_block.start()]+replacement+catalog_html[schema_block.end():]
            catalog_path.write_text(catalog_html,encoding='utf-8')
    # The root canonical is the homepage; do not list the duplicate /index.html.
    static_urls=['','sobre-marcelo-hacker.html','musicas.html','catalogo.html','ouvir.html']
    static_urls += sorted('faixas/'+p.name for p in (ROOT/'faixas').glob('*.html'))
    static_urls += sorted('albuns/'+p.name for p in (ROOT/'albuns').glob('*.html'))
    static_urls += ['guia-musica-brasileira.html']
    today=date.today().isoformat()
    entries='\n'.join(f'  <url><loc>{BASE}{route}</loc><lastmod>{today}</lastmod></url>' for route in dict.fromkeys(static_urls))
    (ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+entries+'\n</urlset>\n',encoding='utf-8')
    print(f'Conteúdo SEO: {len(pages)} faixas, {len(album_pages)} álbuns e {len(static_urls)} URLs no sitemap.')
    print(f'Geradas {len(pages)} páginas de música, {len(album_pages)} de álbum e musicas.html')


if __name__=='__main__':main()
