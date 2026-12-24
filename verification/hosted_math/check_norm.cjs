'use strict';
// Run with the same Playwright and MathJax installation as the hosted check.
const assert = require('node:assert/strict');
const {chromium} = require('playwright');
const {mathCompiler, inspectArticle} = require('./capture_hosted_math.cjs');
(async () => {
  const compile = mathCompiler();
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    async function compare(tex, command, variable) {
      const op = '<mo data-latex="'+command+'">‖</mo>';
      await page.setContent('<main><math>'+op+'<mi>'+variable+'</mi>'+op+'</math></main>');
      const result = await page.locator('main').evaluate(inspectArticle, [{mml:compile(tex,false)}]);
      return result.math[0];
    }
    const norm = String.raw`\|x\|`;
    const good = await compare(norm, '\\|', 'x');
    assert.equal(good.structural_match,true);
    assert.deepEqual(good.operator_aliases,['norm-fence','norm-fence']);
    assert.equal((await compare(norm,'\\|','y')).structural_match,false);
    assert.equal((await compare(norm,'\\parallel','x')).structural_match,false);
    assert.equal((await compare(String.raw`\parallel x \parallel`,'\\|','x')).structural_match,false);
    console.log('Passed norm fences, changed operand and parallel-relation controls.');
  } finally {
    await browser.close();
  }
})().catch(e => {console.error(e); process.exitCode=1;});
