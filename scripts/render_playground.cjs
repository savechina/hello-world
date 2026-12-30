// Fixed local exhibits for the book illustration handoff.
// Render both drafts at full size. The small proof is exported from the second draft.
const fs = require('node:fs');
const path = require('node:path');
const {chromium} = require('playwright');

(async () => {
  const browser = await chromium.launch({executablePath:process.env.CHROMIUM_EXECUTABLE_PATH});
  try {
    const page = await browser.newPage({viewport:{width:1200,height:800}});
    const svg = fs.readFileSync(path.resolve(__dirname, '../review/playground.svg'), 'utf8');
    await page.setContent('<style>body{margin:0}svg{display:block}</style>'+svg);
    const save = async letter => page.locator('svg').screenshot({
      path:path.resolve(__dirname, '../src/images/field-'+letter+'.png')
    });
    await save('b');
    await page.locator('#receiver').evaluate(node => node.style.display = 'none');
    await save('c');
    await page.locator('#receiver').evaluate(node => node.style.display = '');
    await page.locator('svg').evaluate(node => {
      node.setAttribute('width',240);
      node.setAttribute('height',160);
    });
    await save('a');
  } finally {
    await browser.close();
  }
})().catch(e => {console.error(e);process.exitCode=1;});
