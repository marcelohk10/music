/* Run with NODE_PATH pointing at jsdom. No external resources or GA hits. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { JSDOM } = require('jsdom');
const root = path.resolve(__dirname, '..');
const read = file => fs.readFileSync(path.join(root, file), 'utf8');

async function load(query = '', previous = '', apple = false) {
  const dom = new JSDOM(read('index.html'), {
    url: 'https://marcelohk10.github.io/music/index.html' + query,
    runScripts: 'outside-only'
  });
  const w = dom.window;
  w.gtag = (...args) => events.push(args);
  const events = [];
  const mounted = [];
  w.console.warn = () => {};
  w.Math.random = () => 0;
  if (apple) Object.defineProperty(w.navigator, 'userAgent', { value: 'iPhone' });
  if (previous) w.localStorage.setItem('homeLastTrack', previous);
  w.mountInlineYouTube = (el, config) => {
    mounted.push(config);
    return { destroy() {}, pause() {} };
  };
  w.eval(read('scripts/streaming-links.js'));
  w.eval(read('scripts/streaming-resolver.js'));
  const main = [...w.document.querySelectorAll('script:not([src])')]
    .find(s => s.textContent.includes('async function searchMusic()'));
  w.eval(main.textContent);
  w.searchItunes = async () => ({ results: [] });
  w.lookupItunes = async () => ({ results: [] });
  w.searchDeezer = async () => null;
  await new Promise(resolve => setTimeout(resolve, 5));
  return { dom, w, events, mounted };
}

(async () => {
  const home = await load();
  const first = home.w.localStorage.getItem('homeLastTrack');
  assert.equal(home.mounted.length, 1);
  assert.equal(home.events.filter(e => e[1] === 'page_view').length, 1);
  assert.equal(home.w.document.querySelector('#home-next').textContent.includes('sertanejo'), false);
  assert(home.mounted[0].title.startsWith(home.w.document.querySelector('#home-track-title').textContent));
  const second = await load('', first);
  assert.notEqual(second.w.localStorage.getItem('homeLastTrack'), first);
  home.dom.window.close(); second.dom.window.close();

  for (const [song, platform] of [
    ['Bandido Acústico', 'Spotify'], ['Calorê', 'Spotify'],
    ['Bonita Bonita', 'Spotify'], ['Noite Sem Lua (Ao Vivo)', 'YouTube Music'],
    ['Noite Sem Lua (Remix)', 'YouTube Music']
  ]) {
    const { dom, w, events, mounted } = await load('?' + new URLSearchParams({ artista: 'Marcelo Hacker', musica: song }));
    const links = [...w.document.querySelectorAll('.platform-btn')];
    assert(links.length >= 5, song);
    assert(links.every(a => w.StreamingResolver.isTrack(a.href) || w.StreamingResolver.isSearch(a.href)), song);
    const primary = w.document.querySelector('#primary-listen-button');
    assert.equal(primary.dataset.platform, platform, song);
    assert.equal(w.document.querySelector('#home-listen').hidden, true);
    assert.equal(mounted.length, 1, song);
    assert.equal(events.filter(e => e[1] === 'page_view').length, 1);
    const page = events.find(e => e[1] === 'page_view')[2];
    assert.equal(w.StreamingResolver.normalize(page.musica), w.StreamingResolver.normalize(song));
    primary.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const click = events.find(e => e[1] === 'click_streaming')[2];
    assert.equal(click.destino, 'faixa');
    assert.equal(click.link_tipo, platform);
    assert.equal(click.transport_type, 'beacon');
    assert(w.document.querySelector('a[href="https://www.instagram.com/marcelo_hacker_/"]'));
    if (song.includes('Ao Vivo')) assert(links.some(a => a.dataset.platform === 'Spotify' && w.StreamingResolver.isSearch(a.href)));
    dom.window.close();
  }
  const ios = await load('?artista=Marcelo%20Hacker&musica=Calor%C3%AA', '', true);
  assert.equal(ios.w.document.querySelector('#primary-listen-button').dataset.platform, 'Apple Music');
  for (const [legacy, canonical] of [
    ['paraiso', 'Paraíso do Crime (Inspired Rap Remix)'],
    ['bandido', 'Bandido (Cover)'], ['bonita', 'Bonita Bonita'],
    ['noite sem lua', 'Noite Sem Lua (Ao Vivo)']
  ]) {
    assert.equal(ios.w.StreamingResolver.find('Marcelo Hacker', legacy)?.nome, canonical);
  }
  for (const track of Object.values(ios.w.STREAMING_LINKS)) {
    for (const p of ['spotify', 'apple', 'youtube', 'deezer']) {
      if (track[p]) assert(ios.w.StreamingResolver.isTrack(track[p]), `${track.nome}: ${p}`);
    }
  }
  assert.equal(ios.w.StreamingResolver.isTrack('https://open.spotify.com/search/Marcelo'), false);
  assert.equal(ios.w.StreamingResolver.isTrack('https://music.apple.com/br/album/test/123'), false);
  ios.dom.window.close();
  console.log('PASS: rotation, song URLs, direct links, iPhone, analytics and Instagram');
})().catch(error => { console.error(error); process.exit(1); });
