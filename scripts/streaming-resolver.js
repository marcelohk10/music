/* Track-only destinations. Never substitute a search or another version. */
(() => {
  const normalize = value => (value || '').normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  const platforms = {
    'Spotify': 'spotify', 'Apple Music': 'apple', 'YouTube Music': 'youtube',
    'Deezer': 'deezer', 'Amazon Music': 'amazon'
  };
  // Older campaign/catalog URLs used short slugs. Resolve them to the exact
  // catalog recording so the landing page can immediately show its artwork
  // and confirmed platform links.
  const legacyAliases = {
    'bonita': 'bonita bonita',
    'bandido': 'bandido cover',
    'paraiso': 'paraiso do crime inspired rap remix',
    'noite sem lua': 'noite sem lua ao vivo'
  };
  function isTrack(url) {
    try {
      const u = new URL(url);
      if (u.protocol !== 'https:') return false;
      if (/search|busca/i.test(u.pathname) || u.searchParams.has('q') || u.searchParams.has('term')) return false;
      return (u.hostname === 'open.spotify.com' && /^\/track\/[a-zA-Z0-9]{22}$/.test(u.pathname))
        || (u.hostname === 'music.apple.com' && /^\/[a-z]{2}\/(album|song)\//.test(u.pathname)
          && (u.pathname.includes('/song/') || /^\d+$/.test(u.searchParams.get('i') || '')))
        || (['music.youtube.com', 'www.youtube.com', 'youtube.com'].includes(u.hostname)
          && u.pathname === '/watch' && /^[\w-]{11}$/.test(u.searchParams.get('v') || ''))
        || (['www.deezer.com', 'deezer.com'].includes(u.hostname) && /^\/(?:[a-z]{2}\/)?track\/\d+$/.test(u.pathname));
    } catch { return false; }
  }
  function isSearch(url) {
    try {
      const u = new URL(url);
      if (u.protocol !== 'https:') return false;
      return (u.hostname === 'open.spotify.com' && /^\/search(?:\/|$)/i.test(u.pathname))
        || (u.hostname === 'music.apple.com' && /^\/[a-z]{2}\/search(?:\/|$)/i.test(u.pathname) && u.searchParams.has('term'))
        || (u.hostname === 'music.youtube.com' && u.pathname === '/search' && u.searchParams.has('q'))
        || (['www.deezer.com', 'deezer.com'].includes(u.hostname) && /^\/search\//i.test(u.pathname))
        || (u.hostname === 'music.amazon.com.br' && /^\/search\//i.test(u.pathname));
    } catch { return false; }
  }
  const find = (artist, title) => {
    if (normalize(artist) !== 'marcelo hacker') return null;
    const key = normalize(title);
    return window.STREAMING_LINKS?.[key]
      || window.STREAMING_LINKS?.[legacyAliases[key]]
      || null;
  };
  window.StreamingResolver = { normalize, platforms, isTrack, isSearch, find };
})();
