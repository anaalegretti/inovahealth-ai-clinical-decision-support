// Gera os PDFs (A4) e prévias PNG a partir dos HTMLs em saida/
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  for (const name of ['pai-nosso-2a4anos', 'pai-nosso-5anos']) {
    const html = path.join(__dirname, 'saida', name + '.html');
    await p.goto('file://' + html);
    await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: path.join(__dirname, 'saida', name + '.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
    if (process.argv[2]) {
      await p.setViewportSize({ width: 794, height: 1123 });
      await p.screenshot({ path: path.join(process.argv[2], name + '.png'), fullPage: true });
    }
    console.log('ok', name);
  }
  await b.close();
})();
