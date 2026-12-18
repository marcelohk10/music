/* Shared enhancements for the static, high-intent song landing pages. */
(() => {
  const config = document.querySelector('script[data-track-page]');
  const card = document.querySelector('.card');
  if (!config || !card) return;

  const trackName = config.dataset.track || card.querySelector('h1')?.textContent.trim() || 'Música';
  const videoId = config.dataset.youtubeId;
  const sourcePage = location.pathname.split('/').pop() || 'index.html';
  const pageUrl = location.href.split('#')[0];
  const ga = (eventName, params = {}) => {
    if (typeof window.gtag !== 'function') return;
    const search = new URLSearchParams(location.search);
    const attribution = {};
    for (const key of ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'gclid']) {
      const value = search.get(key);
      if (value) attribution[key] = value;
    }
    window.gtag('event', eventName, {
      artista: 'Marcelo Hacker',
      musica: trackName,
      source_page: sourcePage,
      ...attribution,
      ...params
    });
  };

  // Keep every platform available on every static song page. Prefer a
  // confirmed track URL; when none exists, offer a clearly labeled search.
  const resolver = window.StreamingResolver;
  const record = resolver?.find('Marcelo Hacker', trackName);
  const services = [
    { name: 'Spotify', key: 'spotify', host: 'open.spotify.com', cls: '' },
    { name: 'Apple Music', key: 'apple', host: 'music.apple.com', cls: '' },
    { name: 'YouTube Music', key: 'youtube', host: 'music.youtube.com', cls: '' },
    { name: 'Deezer', key: 'deezer', host: 'www.deezer.com', cls: '' },
    { name: 'Amazon Music', key: 'amazon', host: 'music.amazon.com.br', cls: '' }
  ];
  const searchUrl = service => {
    const query = encodeURIComponent(`Marcelo Hacker ${trackName}`);
    const urls = {
      spotify: `https://open.spotify.com/search/${query}`,
      apple: `https://music.apple.com/br/search?term=${query}`,
      youtube: `https://music.youtube.com/search?q=${query}`,
      deezer: `https://www.deezer.com/search/${query}`,
      amazon: `https://music.amazon.com.br/search/${query}`
    };
    return urls[service.key];
  };
  const existingFor = service => [...card.querySelectorAll('a.button[href]')].find(link => {
    try { return new URL(link.href).hostname === service.host; } catch { return false; }
  });
  services.forEach(service => {
    const existing = existingFor(service);
    if (existing && resolver?.isTrack(existing.href)) return;
    if (existing && resolver?.isSearch(existing.href)) {
      existing.textContent = `Encontrar no ${service.name}`;
      return;
    }
    if (existing) existing.remove();
    const direct = record?.[service.key] && resolver?.isTrack(record[service.key])
      ? record[service.key] : '';
    const link = document.createElement('a');
    link.className = 'button secondary';
    link.href = direct || searchUrl(service);
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    link.textContent = direct ? `Ouvir no ${service.name}` : `Encontrar no ${service.name}`;
    link.dataset.platformFallback = direct ? 'direto' : 'busca';
    const videoButton = card.querySelector('a.button[href*="youtube.com/watch"]');
    if (videoButton) videoButton.before(link);
    else card.append(link);
  });

  // Normalize the existing click_streaming event while preserving the CTA label
  // and distinguishing direct track links from platform searches.
  card.querySelectorAll('a.button[href]').forEach(link => {
    let url;
    try { url = new URL(link.href); } catch { return; }
    const host = url.hostname.toLowerCase();
    const platform = host === 'music.youtube.com' ? 'YouTube Music'
      : host.includes('youtube') || host === 'youtu.be' ? 'YouTube'
      : host.includes('spotify') ? 'Spotify'
      : host.includes('apple.com') ? 'Apple Music'
      : host.includes('deezer') ? 'Deezer'
      : host.includes('soundcloud') ? 'SoundCloud'
      : host.includes('tiktok') ? 'TikTok Music'
      : host.includes('amazon') ? 'Amazon Music'
      : 'Outro';
    const isSearch = /\/search(?:\/|$)/i.test(url.pathname) || url.searchParams.has('term') || url.searchParams.has('q');
    link.addEventListener('click', () => ga('click_streaming', {
      link_tipo: platform,
      plataforma: platform,
      cta_label: link.textContent.trim(),
      destino_tipo: isSearch ? 'busca' : 'direto',
      destino: isSearch ? 'busca' : 'faixa',
      destination_url: link.href,
      transport_type: 'beacon'
    }));
  });

  // Offer a share action that records a share only after the browser confirms it.
  const shareButton = document.createElement('button');
  shareButton.className = 'button secondary';
  shareButton.type = 'button';
  shareButton.textContent = 'Compartilhar esta música';
  shareButton.setAttribute('aria-label', `Compartilhar ${trackName}`);
  const shareRow = document.createElement('p');
  shareRow.append(shareButton);
  card.insertBefore(shareRow, card.querySelector('p:last-of-type'));
  shareButton.addEventListener('click', async () => {
    const shareData = { title: `${trackName} — Marcelo Hacker`, text: `Ouça ${trackName}, de Marcelo Hacker.`, url: pageUrl };
    try {
      if (navigator.share) await navigator.share(shareData);
      else if (navigator.clipboard?.writeText) {
        await navigator.clipboard.writeText(pageUrl);
        shareButton.textContent = 'Link copiado!';
      } else {
        shareButton.textContent = 'Copie o endereço desta página';
        return;
      }
      ga('share_track', { method: navigator.share ? 'web_share' : 'clipboard' });
    } catch (error) {
      if (error?.name !== 'AbortError') shareButton.textContent = 'Não foi possível compartilhar';
    }
  });

  if (!videoId) return;

  const style = document.createElement('style');
  style.textContent = `
    .track-player{margin:24px 0 0;border:1px solid #373340;border-radius:18px;padding:18px;background:#17151d}
    .track-player h2{margin:0 0 12px;font-size:1.15rem;line-height:1.3}
    .track-player-frame{aspect-ratio:16/9;background:#000;border-radius:12px;overflow:hidden}
    .track-player iframe{display:block;width:100%;height:100%;border:0}
    .track-player-note{font-size:.85rem;margin:10px 0 0;color:#aaa6b2}
    .button:focus-visible{outline:3px solid #fff;outline-offset:3px}
    button.button{cursor:pointer;font:inherit}
  `;
  document.head.append(style);

  const section = document.createElement('section');
  section.className = 'track-player';
  section.setAttribute('aria-label', `Vídeo oficial de ${trackName}`);
  const heading = document.createElement('h2');
  heading.textContent = `Assista e ouça ${trackName}`;
  const frame = document.createElement('div');
  frame.className = 'track-player-frame';
  const iframe = document.createElement('iframe');
  iframe.id = 'official-track-player';
  iframe.title = `Vídeo oficial de ${trackName}, de Marcelo Hacker`;
  iframe.loading = 'lazy';
  iframe.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
  iframe.allowFullscreen = true;
  iframe.src = `https://www.youtube.com/embed/${encodeURIComponent(videoId)}?enablejsapi=1&origin=${encodeURIComponent(location.origin)}&rel=0`;
  frame.append(iframe);
  const note = document.createElement('p');
  note.className = 'track-player-note';
  note.textContent = 'A reprodução acontece no player oficial do YouTube.';
  section.append(heading, frame, note);
  card.after(section);

  let player;
  let playing = false;
  let lastTime = null;
  let watchedRanges = [];
  let watchedSeconds = 0;
  const sentMilestones = new Set();
  const addWatchedRange = (start, end) => {
    watchedRanges.push([start, end]);
    watchedRanges.sort((a, b) => a[0] - b[0]);
    const merged = [];
    for (const range of watchedRanges) {
      const previous = merged[merged.length - 1];
      if (previous && range[0] <= previous[1] + 0.25) previous[1] = Math.max(previous[1], range[1]);
      else merged.push([...range]);
    }
    watchedRanges = merged;
    watchedSeconds = merged.reduce((total, range) => total + range[1] - range[0], 0);
  };
  const samplePlayback = () => {
    if (!player || !playing) return;
    try {
      const now = player.getCurrentTime();
      const duration = player.getDuration();
      if (!Number.isFinite(now) || !Number.isFinite(duration) || duration <= 0) return;
      if (lastTime !== null) {
        const delta = now - lastTime;
        if (delta > 0 && delta <= 3) addWatchedRange(lastTime, now);
      }
      lastTime = now;
      const percent = watchedSeconds / duration * 100;
      for (const milestone of [25, 50, 75]) {
        if (percent >= milestone && !sentMilestones.has(milestone)) {
          sentMilestones.add(milestone);
          ga('youtube_playback_progress', {
            youtube_video_id: videoId,
            percent: milestone,
            watched_seconds_approx: Math.round(watchedSeconds),
            transport_type: 'beacon'
          });
        }
      }
    } catch { /* The player may not be ready or may be restricted by the browser. */ }
  };
  window.setInterval(samplePlayback, 1000);

  const initializePlayer = () => {
    if (!window.YT?.Player || player) return;
    player = new YT.Player(iframe, {
      events: {
        onStateChange(event) {
          if (event.data === YT.PlayerState.PLAYING) {
            if (!playing) {
              lastTime = null;
              ga('youtube_playback_started', { youtube_video_id: videoId, transport_type: 'beacon' });
            }
            playing = true;
          } else {
            playing = false;
            try { lastTime = player.getCurrentTime(); } catch { lastTime = null; }
          }
          if (event.data === YT.PlayerState.ENDED) {
            let duration = 0;
            try { duration = player.getDuration(); } catch { /* no-op */ }
            if (duration > 0 && watchedSeconds / duration >= .9) {
              ga('youtube_playback_completed', {
                youtube_video_id: videoId,
                watched_seconds_approx: Math.round(watchedSeconds),
                transport_type: 'beacon'
              });
            }
          }
        }
      }
    });
  };
  if (window.YT?.Player) initializePlayer();
  else {
    const previousReady = window.onYouTubeIframeAPIReady;
    window.onYouTubeIframeAPIReady = () => {
      if (typeof previousReady === 'function') previousReady();
      initializePlayer();
    };
    if (!document.querySelector('script[src="https://www.youtube.com/iframe_api"]')) {
      const api = document.createElement('script');
      api.src = 'https://www.youtube.com/iframe_api';
      api.async = true;
      document.head.append(api);
    }
  }
})();
