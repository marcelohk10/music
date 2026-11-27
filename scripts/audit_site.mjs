import https from 'node:https';

async function main() {
const base = process.env.SITE_BASE_URL || 'https://marcelohk10.github.io/music/';
const pages = ['index.html', 'catalogo.html', 'album.html', 'faixa.html?faixa=calore', 'ouvir.html'];
const issues = [];
const checked = [];

function request(url, method = 'GET') {
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => req.destroy(new Error('timeout após 12s')), 12000);
    const req = https.request(url, { method }, response => {
      if (response.statusCode >= 300 && response.statusCode < 400 && response.headers.location) {
        response.resume();
        clearTimeout(timer);
        resolve(request(new URL(response.headers.location, url), method));
        return;
      }
      let body = '';
      if (method === 'GET') response.setEncoding('utf8').on('data', chunk => { body += chunk; });
      response.on('end', () => { clearTimeout(timer); resolve({ status: response.statusCode, body }); });
    });
    req.on('error', error => { clearTimeout(timer); reject(error); });
    req.end();
  });
}

for (const path of pages) {
  const pageUrl = new URL(path, base);
  try {
    const response = await request(pageUrl);
    checked.push({ url: pageUrl.href, status: response.status });
    if (response.status < 200 || response.status >= 300) {
      issues.push(`Página ${pageUrl.pathname} respondeu HTTP ${response.status}`);
      continue;
    }

    const html = response.body;
    const candidates = [...html.matchAll(/(?:href|src)=["']([^"']+)["']/gi)].map(match => match[1]);
    const localUrls = [...new Set(candidates
      .filter(value => value && !value.startsWith('#') && !/^(?:data:|javascript:|mailto:|tel:)/i.test(value))
      .filter(value => !value.includes('${') && !value.includes('`'))
      .map(value => new URL(value.replaceAll('&amp;', '&'), pageUrl))
      .filter(url => url.origin === new URL(base).origin && !url.pathname.endsWith('/'))
      .map(url => url.href))];

    await Promise.all(localUrls.map(async url => {
      try {
        const assetResponse = await request(url, 'HEAD');
        checked.push({ url, status: assetResponse.status });
        if (assetResponse.status < 200 || assetResponse.status >= 300) issues.push(`Recurso interno ${new URL(url).pathname} respondeu HTTP ${assetResponse.status}`);
      } catch (error) {
        issues.push(`Falha ao consultar recurso interno ${url}: ${error.message}`);
      }
    }));
  } catch (error) {
    issues.push(`Falha ao consultar página ${pageUrl.href}: ${error.message}`);
  }
}

const lines = [
  '## Auditoria automática do site musical',
  `Data: ${new Date().toISOString()}`,
  `URLs consultadas: ${checked.length}`,
  issues.length ? `Problemas: ${issues.length}` : 'Problemas: nenhum encontrado',
  ...issues.map(issue => `- ${issue}`),
  '',
  'Esta rotina confirma respostas HTTP de páginas e recursos internos; não confirma reprodução de áudio, cliques reais nem ouvintes.'
];
console.log(lines.join('\n'));
if (process.env.GITHUB_STEP_SUMMARY) {
  const { appendFile } = await import('node:fs/promises');
  await appendFile(process.env.GITHUB_STEP_SUMMARY, `${lines.join('\n')}\n`);
}
if (issues.length) process.exitCode = 1;
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
