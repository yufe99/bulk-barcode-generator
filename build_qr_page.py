#!/usr/bin/env python3
"""Generate /bulk-qr-code-generator/ from the homepage tool (2026-12-24).

The QR page reuses the exact homepage generator (same embedded JsBarcode /
qrcode libraries, same FREE_LIMIT=20, same Pro notice and pricing copy) with
QR preselected and QR-specific title/heading/copy. Run after editing
site/index.html:  python3 build_qr_page.py
"""
import os, re

ROOT = os.path.join(os.path.dirname(__file__), 'site')
home_path = os.path.join(ROOT, 'index.html')
home = open(home_path).read()

# Internal link from homepage footer (idempotent).
if '/bulk-qr-code-generator/' not in home:
    home = home.replace(
        '<span><a href="/pricing/">Pricing</a>',
        '<span><a href="/bulk-qr-code-generator/">Bulk QR code generator</a> · <a href="/pricing/">Pricing</a>', 1)
    open(home_path, 'w').write(home)

t = home
def rep(old, new):
    global t
    assert old in t, old[:80]
    t = t.replace(old, new, 1)

rep('<title>Bulk Barcode Generator — Free, from Excel or CSV</title>',
    '<title>Bulk QR Code Generator — Free, from a List, CSV or Excel</title>')
rep('<meta name="description" content="Free bulk barcode generator. Paste a list or upload an Excel or CSV file to create Code 128, EAN-13, UPC-A, Code 39 and QR codes in bulk. Download PNG, SVG, ZIP or Avery 5160 label sheets — no sign-up, no watermark." />',
    '<meta name="description" content="Free bulk QR code generator. Paste a list of links or text, or upload a CSV or Excel file, to create QR codes in bulk. Download PNG, SVG, ZIP or Avery 5160 label sheets — no sign-up, no watermark." />')
rep('<link rel="canonical" href="https://bulkbarcodegenerator.work/" />',
    '<link rel="canonical" href="https://bulkbarcodegenerator.work/bulk-qr-code-generator/" />')
rep('<h1>Bulk Barcode <span class="scan">Generator</span></h1>',
    '<h1>Bulk QR Code <span class="scan">Generator</span></h1>')
rep('Turn a spreadsheet column into print-ready barcodes. Paste a list or drop in an Excel or CSV file — get Code&nbsp;128, EAN-13, UPC-A, Code&nbsp;39 or QR codes back as images, a ZIP, or a label sheet.',
    'Turn a list of links into print-ready QR codes. Paste one link or text value per line, or drop in a CSV or Excel file — get QR codes back as PNG or SVG images, a ZIP, or a label sheet.')
rep('<h2><label for="codes">Your codes</label></h2>',
    '<h2><label for="codes">Your links / text</label></h2>')
rep('placeholder="SKU-10042&#10;SKU-10043&#10;SKU-10044"',
    'placeholder="https://example.com/p/10042&#10;https://example.com/p/10043&#10;https://example.com/returns"')
rep('<h2>Barcode type</h2>', '<h2>Code type</h2>')
rep('<input type="radio" name="format" id="f-code128" value="CODE128" checked />',
    '<input type="radio" name="format" id="f-code128" value="CODE128" />')
rep('<input type="radio" name="format" id="f-qr" value="QR" />',
    '<input type="radio" name="format" id="f-qr" value="QR" checked />')
rep('Print the value under the barcode', 'Print the value under the QR code')

article = """<article>
          <h2>How the bulk QR code generator works</h2>
          <ol class="steps-list">
            <li><span><strong>Add your list.</strong> Paste one link or text value per line, or upload a CSV or Excel file — the first column is read and the header row skipped. Each line becomes one QR code.</span></li>
            <li><span><strong>Check the preview.</strong> QR codes render as you type, in your browser. Rows that are too long for one QR code (about 2,331 bytes) are flagged by line number.</span></li>
            <li><span><strong>Download.</strong> Grab a single PNG or SVG, a ZIP of your batch (Free: 20 per batch), or an Avery 5160 label sheet (30 labels per page) ready to print.</span></li>
          </ol>
          <h2>Bulk QR codes from a spreadsheet</h2>
          <p>If your links already live in a spreadsheet — product pages, table menus, asset tags, event check-ins — copy the column and paste it above, or upload the .xlsx or .csv file directly. Tabs and extra columns are handled, duplicates are kept, and ZIP files are named after your values in list order, so they match back to the spreadsheet rows they came from.</p>
          <p>QR codes hold links and longer text that a 1D barcode cannot. Need Code 128, EAN-13, UPC-A or Code 39 instead? Switch the code type above, or use the <a href="/">bulk barcode generator</a> homepage. Everything runs locally in your browser — your list is never uploaded.</p>
        </article>"""
t, n = re.subn(r'<article>.*?</article>', article, t, count=1, flags=re.S)
assert n == 1

faq = """<section class="faq" aria-label="Frequently asked questions">
        <h2>Frequently asked questions</h2>
        <details>
          <summary>Is this bulk QR code generator really free?</summary>
          <p>Yes — preview is unlimited, single PNG and SVG downloads have no watermark, and ZIP / Avery 5160 PDF export is free up to 20 QR codes per batch with no account. Pro Monthly ($4.99/mo) exports 5,000 per month with ZIP bulk export, thermal label presets and saved templates; Pro Yearly ($39/yr) is unlimited; One Batch ($4.99 one-time) exports one job of up to 20,000 rows. See <a href="/pricing/">pricing</a>.</p>
        </details>
        <details>
          <summary>How do I generate QR codes from a CSV or Excel file?</summary>
          <p>Upload the .csv or .xlsx file above, or copy a column in Excel or Google Sheets and paste it in. The first column is used, the header row skipped, and each row becomes one QR code. The list stays editable so you can fix typos without re-uploading.</p>
        </details>
        <details>
          <summary>What can each QR code contain?</summary>
          <p>Any text: a URL, a product or asset ID, plain text, or structured payloads your scanners understand. Keep each value under about 2,331 bytes — shorter values scan more reliably, especially printed small.</p>
        </details>
        <details>
          <summary>Are my links uploaded to a server?</summary>
          <p>No. Spreadsheet parsing, QR drawing, ZIP packing and PDF layout all run in your browser — your list is never transmitted.</p>
        </details>
        <details>
          <summary>Which label sheets does the PDF fit?</summary>
          <p>Avery 5160 (and compatible 30-up address labels): US Letter, 3 columns by 10 rows of 2⅝″ × 1″ labels. Print at 100% scale with “fit to page” turned off, and scan a test label before a full print run.</p>
        </details>
      </section>"""
t, n = re.subn(r'<section class="faq".*?</section>', faq, t, count=1, flags=re.S)
assert n == 1

out = os.path.join(ROOT, 'bulk-qr-code-generator')
os.makedirs(out, exist_ok=True)
open(os.path.join(out, 'index.html'), 'w').write(t)

# Sitemap: add QR page if missing.
sm_path = os.path.join(ROOT, 'sitemap.xml')
sm = open(sm_path).read()
if 'bulk-qr-code-generator' not in sm:
    sm = sm.replace('</urlset>',
        '  <url><loc>https://bulkbarcodegenerator.work/bulk-qr-code-generator/</loc>'
        '<lastmod>2026-12-24</lastmod><changefreq>weekly</changefreq><priority>0.9</priority></url>\n</urlset>')
    open(sm_path, 'w').write(sm)
print('qr page built', len(t))
