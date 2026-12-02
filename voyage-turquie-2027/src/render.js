// usage: node render.js jobs.json   (jobs: [{type:'pdf'|'png', html, out, transparent}])
const { chromium } = require('playwright');
const jobs = require(require('path').resolve(process.argv[2]));
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  for (const j of jobs) {
    await pg.goto('file://' + j.html, { waitUntil: 'load' });
    await pg.waitForTimeout(j.type === 'pdf' ? 1500 : 200);
    if (j.type === 'pdf') await pg.pdf({ path: j.out, format: 'A4', printBackground: true, preferCSSPageSize: true });
    else await pg.screenshot({ path: j.out, omitBackground: !!j.transparent });
  }
  await b.close();
})();
