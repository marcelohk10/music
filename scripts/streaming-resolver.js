/* Track-only destinations. Never substitute a search or another version. */
(() => {
  const normalize = value => (value || '').normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  const platforms = {
    'Spotify': 'spotify', 'Apple Music': 'apple', 'YouTube Music': 'youtube',
    'Deezer': 'deezer', 'Amazon Music': 'amazon'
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
  const find = (artist, title) => normalize(artist) === 'marcelo hacker'
    ? window.STREAMING_LINKS?.[normalize(title)] || null : null;
  window.StreamingResolver = { normalize, platforms, isTrack, find };
})();
