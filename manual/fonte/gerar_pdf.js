// Gera o PDF do manual a partir de manual.html (Chromium via Playwright).
// Uso, a partir da raiz do repositório:
//   python3 manual/fonte/diagramas.py
//   node manual/fonte/gerar_pdf.js
const path = require('path');
const { chromium } = require('playwright');

const AQUI = __dirname;
const SAIDA = path.join(AQUI, '..', 'Manual_de_Apoio_Desenvolvimento_com_IA.pdf');

const rodape = `
<div style="width:100%;font-family:Inter,Arial,sans-serif;font-size:7.5pt;color:#555;padding:0 18mm;display:flex;justify-content:space-between;">
  <span>Manual de apoio ao desenvolvimento de códigos com IA · Edição 2.0 · Material complementar e não oficial</span>
  <span><span class="pageNumber"></span> / <span class="totalPages"></span></span>
</div>`;

(async () => {
  const navegador = await chromium.launch();
  const pagina = await navegador.newPage();
  await pagina.goto('file://' + path.join(AQUI, 'manual.html'), { waitUntil: 'networkidle' });
  await pagina.evaluate(() => document.fonts.ready);
  await pagina.pdf({
    path: SAIDA,
    format: 'A4',
    printBackground: true,
    displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate: rodape,
    preferCSSPageSize: true,
  });
  await navegador.close();
  console.log('PDF gerado:', SAIDA);
})();
