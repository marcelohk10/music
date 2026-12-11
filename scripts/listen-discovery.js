(() => {
    if (!window.mountInlineYouTube) return;

    const room = document.getElementById('listening-room');
    const heading = document.getElementById('now-playing-title');
    const frame = document.getElementById('discovery-player');
    const streaming = document.getElementById('discovery-streaming');
    const apple = document.getElementById('discovery-apple');
    const share = document.getElementById('discovery-share');
    const next = document.getElementById('discovery-next');
    const status = document.getElementById('discovery-status');
    const moods = [...document.querySelectorAll('[data-mood]')];
    const tracks = [...document.querySelectorAll('#music-list .track')].map(card => {
        const page = new URL(card.querySelector('a[href^="faixas/"]').href);
        const videoId = new URL(card.querySelector('.links .primary').href).searchParams.get('v');
        return {
            name: card.dataset.track,
            page,
            slug: card.id,
            videoId,
            appleMusic: card.querySelector('.links a[href^="https://music.apple.com/"]').href,
            links: card.querySelector('.links')
        };
    });
    const featured = tracks.find(track => track.slug === 'noite-sem-lua-ao-vivo');
    const played = new Set();
    let current;
    let player;

    function measure(event, track, extra = {}) {
        gtag('event', event, {
            ...extra,
            musica: track.name,
            artista: 'Marcelo Hacker',
            youtube_video_id: track.videoId,
            source_page: 'ouvir.html',
            player_location: 'discovery',
            transport_type: 'beacon'
        });
    }

    function choose(track, method, extra = {}) {
        if (track !== current) {
            player?.destroy();
            current = track;
            heading.textContent = track.name;
            status.textContent = '';
            streaming.href = 'https://music.youtube.com/watch?v=' + track.videoId;
            apple.href = track.appleMusic;
            tracks.forEach(item => item.button.setAttribute('aria-pressed', String(item === track)));
            moods.forEach(mood => {
                if (mood.hash === '#' + track.slug) mood.setAttribute('aria-current', 'true');
                else mood.removeAttribute('aria-current');
            });
            player = window.mountInlineYouTube(frame, {
                videoId: track.videoId,
                title: track.name,
                onEvent(event, extra) {
                    measure(event, track, extra);
                    if (event === 'youtube_playback_started' && !played.has(track.slug)) {
                        played.add(track.slug);
                        if (played.size === 2) measure('discovery_second_track_played', track);
                    }
                }
            });
        }
        if (method) {
            const url = new URL(location.href);
            url.searchParams.set('faixa', track.slug);
            url.hash = '';
            history.replaceState(history.state, '', url);
            measure('discovery_track_selected', track, { selection_method: method, ...extra });
            heading.focus({ preventScroll: true });
            room.scrollIntoView({ block: 'start' });
        }
    }

    tracks.forEach(track => {
        const button = document.createElement('button');
        button.type = 'button';
        button.className = 'select-track';
        button.textContent = '▶ Ouvir aqui';
        button.setAttribute('aria-label', 'Ouvir ' + track.name + ' aqui');
        button.setAttribute('aria-controls', room.id);
        button.addEventListener('click', () => choose(track, 'list'));
        track.button = button;
        track.links.prepend(button);
    });

    moods.forEach(link => {
        const track = tracks.find(item => '#' + item.slug === link.hash);
        if (!track) return;
        link.addEventListener('click', event => {
            if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
            event.preventDefault();
            choose(track, 'mood', { mood: link.dataset.mood });
        });
    });

    next.addEventListener('click', () => {
        const index = tracks.indexOf(current);
        choose(tracks[(index + 1) % tracks.length], 'next');
    });
    for (const [link, platform] of [[streaming, 'YouTube Music'], [apple, 'Apple Music']]) {
        link.addEventListener('click', () => {
            player?.pause();
            measure('click_streaming', current, {
                link_tipo: platform,
                plataforma: platform,
                destino_tipo: 'direto',
                destino: 'faixa',
                cta_position: 'discovery_player',
                destination_url: link.href
            });
        });
    }
    share.addEventListener('click', async () => {
        const track = current;
        const url = new URL(track.page);
        url.search = new URLSearchParams({
            utm_source: 'marcelo_site',
            utm_medium: 'share',
            utm_campaign: 'descobrir_musicas',
            utm_content: track.slug
        });
        try {
            if (navigator.share) {
                await navigator.share({ title: track.name + ' — Marcelo Hacker', url: url.href });
                measure('share_track', track, { method: 'web_share' });
            } else {
                await navigator.clipboard.writeText(url.href);
                status.textContent = 'Link copiado para compartilhar.';
                measure('share_track', track, { method: 'clipboard' });
            }
        } catch (error) {
            if (error?.name !== 'AbortError') {
                const link = document.createElement('a');
                link.href = url.href;
                link.textContent = 'Abrir a página da faixa';
                status.replaceChildren('Para compartilhar, copie o endereço da faixa. ', link);
            }
        }
    });

    room.hidden = false;
    const requested = new URLSearchParams(location.search).get('faixa') || location.hash.slice(1);
    choose(tracks.find(track => track.slug === requested) || featured || tracks[0]);
})();
