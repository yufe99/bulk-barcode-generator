#!/usr/bin/env python3
"""Low-KD inner pages for bulkbarcodegenerator.work (2026-12-26)."""
import os, json
ROOT = os.path.join(os.path.dirname(__file__), 'site')
CSS = """
:root{color-scheme:light dark;--bg:#e9ebed;--panel:#fff;--panel-2:#f4f5f7;--ink:#15181c;--muted:#59626d;--line:#d3d8de;--accent:#d92c1c;--accent-dark:#b81f11;--ok:#13704a;--band:#14171a;--radius:14px}
@media(prefers-color-scheme:dark){:root{--bg:#0f1114;--panel:#181b20;--panel-2:#1f232a;--ink:#edf0f3;--muted:#9ba5b1;--line:#2c313a;--accent:#e83a27;--ok:#4cc38a;--band:#0a0b0d}}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--ink);line-height:1.6}
.band{background:var(--band);color:#f2f4f6;padding:14px 0 30px}.wrap{max-width:880px;margin:0 auto;padding:0 18px}
.topbar{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
.brand{color:#fff;font-weight:800;text-decoration:none}.topnav a{color:#cfd6dd;text-decoration:none;margin-left:16px;font-size:.95rem}
.topnav a:hover{color:#fff}h1{font-size:2rem;line-height:1.15;margin:22px 0 8px}.lede{color:#c6cdd4;max-width:640px;margin:0}
.badges{display:flex;gap:8px;flex-wrap:wrap;list-style:none;padding:0;margin:16px 0 0}.badges li{border:1px solid #39414a;border-radius:999px;padding:3px 12px;font-size:.85rem;color:#e6eaee}
main{padding:26px 0 40px}.tool{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:22px;box-shadow:0 8px 24px rgba(20,24,30,.06)}
label{font-weight:700;display:block;margin-bottom:6px}input[type=text],textarea,select{width:100%;padding:11px 12px;border:1px solid var(--line);border-radius:8px;background:var(--panel-2);color:var(--ink);font-size:1rem;font-family:inherit}
.row{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:640px){.row{grid-template-columns:1fr}}
.btn{background:var(--accent);color:#fff;border:0;border-radius:8px;padding:11px 20px;font-weight:700;cursor:pointer;font-size:1rem}.btn:hover{background:var(--accent-dark)}
.btn2{background:transparent;color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:10px 16px;font-weight:600;cursor:pointer}
.actions{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}.out{margin-top:20px;text-align:center;background:#fff;border:1px solid var(--line);border-radius:10px;padding:18px;color:#111}
.out:empty{display:none}.msg{margin-top:12px;font-weight:600}.msg.ok{color:var(--ok)}.msg.err{color:var(--accent)}
.prose{margin-top:34px}.prose h2{margin-top:30px}.prose a{color:var(--accent)}footer{border-top:1px solid var(--line);padding:22px 0;color:var(--muted);font-size:.9rem}
footer a{color:var(--muted)}.sheet{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:16px}
.sheet .cell{background:#fff;color:#111;border:1px dashed #bbb;border-radius:6px;padding:10px;text-align:center}
@media print{body>*{display:none}.sheet{display:grid}}
"""
NAV = [('/vin-barcode-generator/','VIN'),('/barcode-check-digit-generator/','Check digit'),
       ('/pdf417-barcode-generator/','PDF417'),('/isbn-barcode-generator/','ISBN'),
       ('/barcode-label-generator/','Labels'),('/bulk-qr-code-generator/','Bulk QR'),('/pricing/','Pricing')]
FOOT = ' · '.join(f'<a href="{u}">{t}</a>' for u,t in [('/','Bulk barcode generator')]+NAV+
                  [('/terms/','Terms'),('/privacy/','Privacy'),('/refund/','Refund policy')])

def page(slug,title,desc,h1,lede,tool,prose,faq,script,extra_js=''):
    faq_ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
    faq_html='<h2>Frequently asked questions</h2>'+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in faq)
    nav=''.join(f'<a href="{u}">{t}</a>' for u,t in NAV)
    html=f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="https://bulkbarcodegenerator.work/{slug}/">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" href="/favicon.png">
<style>{CSS}</style>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-T6WWGXW56Y"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-T6WWGXW56Y');</script>
<script type="application/ld+json">{json.dumps(faq_ld)}</script>
</head><body>
<header class="band"><div class="wrap">
<div class="topbar"><a class="brand" href="/">Bulk Barcode Generator</a><nav class="topnav">{nav}</nav></div>
<h1>{h1}</h1><p class="lede">{lede}</p>
<ul class="badges"><li><b>Free</b> · no sign-up</li><li>No watermark</li><li>Runs in your browser</li></ul>
</div></header>
<main class="wrap">
<section class="tool" aria-label="Tool">{tool}<div class="msg" id="msg" role="status"></div><div class="out" id="out"></div></section>
<div class="prose">{prose}{faq_html}
<h2>Need a whole list?</h2><p>Paste a spreadsheet column into the <a href="/">bulk barcode generator</a> to make Code 128, EAN-13, UPC-A, Code 39 or QR codes in batches — free export up to 20 per batch, Pro from $4.99/month for 5,000. See <a href="/pricing/">pricing</a>.</p>
</div></main>
<footer><div class="wrap"><span>{FOOT}</span><br><span>Barcodes are generated locally in your browser. Always scan a test label before a full print run. Contact: hello@bulkbarcodegenerator.work</span></div></footer>
<script src="https://cdn.jsdelivr.net/npm/jsbarcode@3.12.1/dist/JsBarcode.all.min.js"></script>
{extra_js}<script>
const $=id=>document.getElementById(id);
function dl(name,href){{const a=document.createElement('a');a.href=href;a.download=name;a.click()}}
function svgPng(svgEl,name){{const xml=new XMLSerializer().serializeToString(svgEl);
 dl(name+'.svg',URL.createObjectURL(new Blob([xml],{{type:'image/svg+xml'}})));
 const img=new Image();img.onload=()=>{{const c=document.createElement('canvas');c.width=img.width*3;c.height=img.height*3;
 const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);x.drawImage(img,0,0,c.width,c.height);
 dl(name+'.png',c.toDataURL('image/png'))}};img.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(xml)}}
{script}
</script></body></html>"""
    os.makedirs(os.path.join(ROOT,slug),exist_ok=True)
    open(os.path.join(ROOT,slug,'index.html'),'w').write(html)
    print(slug,len(html))

# VIN
page('vin-barcode-generator','VIN Barcode Generator — Free Code 39 VIN Labels',
 'Generate a scannable Code 39 barcode from a 17-character VIN, free in your browser. Download PNG or SVG for key tags, folders and inventory labels.',
 'VIN Barcode Generator',
 'Turn a 17-character vehicle identification number into a scannable Code 39 barcode — the symbology used on VIN plates and dealer key tags. Free, no sign-up, nothing uploaded.',
 '''<label for="vin">Vehicle identification number (17 characters)</label>
<input type="text" id="vin" maxlength="17" placeholder="1HGCM82633A004352" autocomplete="off" spellcheck="false" style="text-transform:uppercase">
<div class="actions"><button class="btn" id="go">Generate barcode</button>
<button class="btn2" id="dlbtn" hidden>Download PNG + SVG</button></div>''',
 '''<h2>Why Code 39 for VINs?</h2><p>VIN barcodes on door-jamb plates, windshield tags and dealer paperwork are almost always Code 39 (also called Code 3 of 9), because it encodes the full VIN alphabet — digits plus capital letters — without compression tricks. Scanners in service lanes, auctions and DMV offices read it natively. This generator validates the VIN first: 17 characters, no I, O or Q (excluded from VINs so they are not confused with 1 and 0), then renders the barcode at print size.</p>
<h2>Check digit warning</h2><p>The 9th character of a North American VIN is a check digit. If you mistype one character, the barcode will still scan — it will just scan the wrong VIN. Always compare the printed label against the title or dash plate, and scan a test label before sticking a batch on key tags.</p>
<h2>Common uses</h2><p>Dealer key tags and stock folders, fleet and rental inventory, auction lane cards, service write-up sheets, and parts or tire-storage labels tied to a specific vehicle.</p>''',
 [("What barcode type is used for a VIN?","Code 39. It is the standard symbology on VIN plates and dealer tags because it encodes letters and digits directly."),
  ("Is this free?","Yes — generate and download as many single VIN barcodes as you like, no sign-up or watermark. For spreadsheet batches use the bulk generator."),
  ("Why was my VIN rejected?","VINs are exactly 17 characters and never contain I, O or Q. Check for typos, especially 0 vs O and 1 vs I.")],
 '''let cur=null;
function gen(){const v=$('vin').value.trim().toUpperCase();const m=$('msg');$('out').innerHTML='';$('dlbtn').hidden=true;
 if(!/^[A-HJ-NPR-Z0-9]{17}$/.test(v)){m.className='msg err';m.textContent='Enter a valid 17-character VIN (letters I, O and Q never appear in a VIN).';return}
 m.className='msg ok';m.textContent='Valid VIN format.';
 $('out').innerHTML='<svg id="bc"></svg>';JsBarcode('#bc',v,{format:'CODE39',width:2,height:90,displayValue:true,fontSize:18,margin:10});
 cur=v;$('dlbtn').hidden=false}
$('go').onclick=gen;$('vin').addEventListener('keydown',e=>{if(e.key==='Enter')gen()});
$('dlbtn').onclick=()=>svgPng(document.querySelector('#bc'),'vin-'+cur);''')

# Check digit
page('barcode-check-digit-generator','Barcode Check Digit Generator — EAN-13, UPC-A, EAN-8, ISBN',
 'Calculate the correct check digit for EAN-13, UPC-A, EAN-8 and ISBN-13 barcodes instantly, free in your browser, and preview the finished barcode.',
 'Barcode Check Digit Generator',
 'Type the digits you have and get the missing check digit — for EAN-13, UPC-A, EAN-8 and ISBN-13 — plus a preview of the completed barcode. Free, instant, no sign-up.',
 '''<div class="row"><div><label for="type">Barcode type</label>
<select id="type"><option value="EAN13">EAN-13 (12 digits in)</option><option value="UPC">UPC-A (11 digits in)</option>
<option value="EAN8">EAN-8 (7 digits in)</option><option value="ISBN13">ISBN-13 (12 digits in)</option></select></div>
<div><label for="digits">Digits without check digit</label>
<input type="text" id="digits" inputmode="numeric" placeholder="590123412345" autocomplete="off"></div></div>
<div class="actions"><button class="btn" id="go">Calculate check digit</button>
<button class="btn2" id="dlbtn" hidden>Download PNG + SVG</button></div>''',
 '''<h2>How the check digit works</h2><p>EAN, UPC and ISBN-13 all use the same modulo-10 scheme: digits in alternating positions are multiplied by 1 and 3, summed, and the check digit is whatever makes the total a multiple of 10. It exists so a scanner (or a cashier typing by hand) can catch a misread. If you already have a full code and want to verify it, enter all but the last digit — the result should match your last digit.</p>
<h2>Where check digits trip people up</h2><p>Spreadsheets love to eat leading zeros, which silently changes the digit count and the check digit. UPC-A codes starting with 0 are the classic case. If your calculated digit disagrees with a printed label, first check whether a leading zero went missing in Excel — format the column as text before pasting codes in.</p>
<h2>From one code to a batch</h2><p>Once your numbers are right, the <a href="/">bulk generator</a> turns a whole column of them into print-ready labels, a ZIP of images, or an Avery-style sheet.</p>''',
 [("How many digits do I enter?","All digits except the check digit: 12 for EAN-13 and ISBN-13, 11 for UPC-A, 7 for EAN-8."),
  ("Can I verify an existing barcode?","Yes — enter every digit except the last; if the calculated digit matches the printed last digit, the code is valid."),
  ("Is it free?","Yes, unlimited calculations and downloads, no sign-up.")],
 '''let cur=null;
const LEN={EAN13:12,UPC:11,EAN8:7,ISBN13:12};
function checkDigit(d){let s=0;for(let i=0;i<d.length;i++){const n=+d[d.length-1-i];s+=n*(i%2?1:3)}return (10-s%10)%10}
function gen(){const t=$('type').value,d=$('digits').value.replace(/\\D/g,''),m=$('msg');$('out').innerHTML='';$('dlbtn').hidden=true;
 if(d.length!==LEN[t]){m.className='msg err';m.textContent='Enter exactly '+LEN[t]+' digits for this type (you entered '+d.length+').';return}
 const full=d+checkDigit(d);cur=full;
 m.className='msg ok';m.textContent='Check digit: '+full.slice(-1)+'  →  full code: '+full;
 $('out').innerHTML='<svg id="bc"></svg>';
 JsBarcode('#bc',full,{format:t==='ISBN13'?'EAN13':t,width:2.2,height:90,displayValue:true,fontSize:18,margin:10});
 $('dlbtn').hidden=false}
$('go').onclick=gen;$('digits').addEventListener('keydown',e=>{if(e.key==='Enter')gen()});
$('dlbtn').onclick=()=>svgPng(document.querySelector('#bc'),'barcode-'+cur);''')

# PDF417
page('pdf417-barcode-generator','PDF417 Barcode Generator — Free, Download PNG',
 'Create PDF417 2D barcodes free in your browser — the stacked symbology on ID cards, boarding passes and shipping labels. Download PNG, no sign-up.',
 'PDF417 Barcode Generator',
 'Encode text, IDs or shipment data into a PDF417 barcode — the stacked 2D symbology on driver licenses, boarding passes and logistics labels. Free, local, no watermark.',
 '''<label for="txt">Text or data to encode</label>
<textarea id="txt" rows="4" placeholder="e.g. shipment ID, ticket data, or any text up to ~1,800 characters"></textarea>
<div class="row" style="margin-top:14px"><div><label for="ec">Error correction level</label>
<select id="ec"><option value="2">2 — compact</option><option value="4" selected>4 — balanced</option><option value="6">6 — robust</option><option value="8">8 — maximum</option></select></div>
<div><label for="cols">Columns</label>
<select id="cols"><option value="0">Auto</option><option value="3">3</option><option value="5">5</option><option value="8">8</option><option value="12">12</option></select></div></div>
<div class="actions"><button class="btn" id="go">Generate PDF417</button>
<button class="btn2" id="dlbtn" hidden>Download PNG</button></div>''',
 '''<h2>What PDF417 is for</h2><p>PDF417 packs far more data than a 1D barcode — up to about 1,800 text characters — in a stacked rectangle that ordinary imagers and many laser scanners can read. That is why it sits on the back of driver licenses, on airline boarding passes, vehicle registrations, and warehouse and shipping labels where the label itself must carry the data, not just a lookup key.</p>
<h2>Error correction, in plain terms</h2><p>Higher levels add redundant codewords so the symbol still scans when part of it is scratched, folded or badly printed — at the cost of a bigger symbol. Level 4 is a sane default for printed labels; go higher for labels that will be handled roughly, lower when space is tight and print quality is controlled.</p>
<h2>Print size matters</h2><p>Keep the quiet zone (blank margin) around the symbol and print at a size your scanner can resolve — test-scan before a production run, especially if you shrink the PNG into a label template.</p>''',
 [("How much data fits in a PDF417?","Roughly 1,800 text characters at low error correction, less at higher levels. This tool accepts up to that range."),
  ("Is my data uploaded?","No — the barcode is drawn locally in your browser."),
  ("What format is the download?","A high-resolution PNG with a proper quiet zone, ready for label software or documents.")],
 '''$('go').onclick=()=>{const t=$('txt').value,m=$('msg');$('dlbtn').hidden=true;
 if(!t.trim()){m.className='msg err';m.textContent='Enter some text or data first.';return}
 try{$('out').innerHTML='<canvas id="cv"></canvas>';
  bwipjs.toCanvas('cv',{bcid:'pdf417',text:t,scale:3,eclevel:+$('ec').value,columns:+$('cols').value,padding:12,backgroundcolor:'FFFFFF'});
  m.className='msg ok';m.textContent='PDF417 generated — test-scan before printing a batch.';$('dlbtn').hidden=false}
 catch(e){m.className='msg err';m.textContent='Could not encode that data: '+e.message}};
$('dlbtn').onclick=()=>dl('pdf417-barcode.png',document.querySelector('#cv').toDataURL('image/png'));''',
 extra_js='<script src="https://cdn.jsdelivr.net/npm/bwip-js@4.5.1/dist/bwip-js-min.js"></script>\n')

# ISBN
page('isbn-barcode-generator','ISBN Barcode Generator — Free Book Barcode (EAN-13)',
 'Turn an ISBN-13 (or ISBN-10) into a print-ready EAN-13 book barcode, free in your browser. Download PNG or SVG for your back cover.',
 'ISBN Barcode Generator',
 'Paste your ISBN and get the EAN-13 barcode that goes on the back cover — with the ISBN printed above the bars, the way bookstores expect. Free, no sign-up.',
 '''<label for="isbn">ISBN-13 or ISBN-10 (hyphens OK)</label>
<input type="text" id="isbn" placeholder="978-3-16-148410-0" autocomplete="off" spellcheck="false">
<div class="actions"><button class="btn" id="go">Generate book barcode</button>
<button class="btn2" id="dlbtn" hidden>Download PNG + SVG</button></div>''',
 '''<h2>How book barcodes work</h2><p>Since 2007 the ISBN itself is the barcode number: an ISBN-13 starting with 978 (or 979) encodes directly as an EAN-13, with the human-readable ISBN printed above the bars. Older ISBN-10s convert by prefixing 978 to the first nine digits and recalculating the check digit — this tool does that conversion for you and shows the resulting ISBN-13 so you can confirm it matches your copyright page.</p>
<h2>Price add-ons</h2><p>Some publishers add a 5-digit price add-on to the right of the main symbol. Many retailers now prefer no add-on (or 90000 for "no price encoded") because prices change. If your distributor asks for one, generate the main barcode here and add the price code in your cover layout tool; when in doubt, ask the distributor before printing.</p>
<h2>Placement and size</h2><p>Standard placement is the lower-right of the back cover, at least 37 × 26 mm including the quiet zones, black bars on white. Do not stretch the symbol non-proportionally, and always scan a printed proof with a phone app before approving the cover.</p>''',
 [("Can I enter an ISBN-10?","Yes — it is converted to ISBN-13 (978 prefix, new check digit) and the converted number is shown for you to verify."),
  ("Do I need a price add-on?","Usually not. Many channels prefer no add-on; check your distributor's spec before adding one."),
  ("Is it free for commercial books?","Yes — the barcode image is yours to print, no watermark or sign-up.")],
 '''let cur=null;
function cd(d){let s=0;for(let i=0;i<d.length;i++){const n=+d[d.length-1-i];s+=n*(i%2?1:3)}return (10-s%10)%10}
function gen(){const raw=$('isbn').value.replace(/[^0-9Xx]/g,'').toUpperCase(),m=$('msg');$('out').innerHTML='';$('dlbtn').hidden=true;
 let isbn13=null;
 if(/^\\d{13}$/.test(raw)&&/^(978|979)/.test(raw)){if(cd(raw.slice(0,12))!==+raw[12]){m.className='msg err';m.textContent='That ISBN-13 check digit does not match — re-check the number.';return}isbn13=raw}
 else if(/^\\d{9}[0-9X]$/.test(raw)){const core='978'+raw.slice(0,9);isbn13=core+cd(core)}
 else{m.className='msg err';m.textContent='Enter a valid ISBN-13 (978/979…) or ISBN-10.';return}
 cur=isbn13;m.className='msg ok';m.textContent='ISBN-13: '+isbn13;
 $('out').innerHTML='<div style="font-family:monospace;font-size:15px;letter-spacing:2px">ISBN '+isbn13+'</div><svg id="bc"></svg>';
 JsBarcode('#bc',isbn13,{format:'EAN13',width:2.2,height:90,displayValue:true,fontSize:18,margin:10});
 $('dlbtn').hidden=false}
$('go').onclick=gen;$('isbn').addEventListener('keydown',e=>{if(e.key==='Enter')gen()});
$('dlbtn').onclick=()=>svgPng(document.querySelector('#bc'),'isbn-'+cur);''')

# Labels
page('barcode-label-generator','Barcode Label Generator — Free Printable Label Sheets',
 'Make printable barcode label sheets free in your browser: paste codes, pick copies per code, print or save as PDF. Code 128, EAN-13, UPC-A and Code 39.',
 'Barcode Label Generator',
 'Paste your codes, choose how many labels of each, and print a clean sheet — or save it as PDF. Free for everyday batches, no sign-up, nothing uploaded.',
 '''<label for="codes">Codes, one per line</label>
<textarea id="codes" rows="5" placeholder="SKU-10042&#10;SKU-10043&#10;5901234123457"></textarea>
<div class="row" style="margin-top:14px"><div><label for="fmt">Barcode type</label>
<select id="fmt"><option value="CODE128">Code 128 (SKUs, any text)</option><option value="EAN13">EAN-13 (13 digits)</option>
<option value="UPC">UPC-A (12 digits)</option><option value="CODE39">Code 39 (letters + digits)</option></select></div>
<div><label for="copies">Copies of each label</label>
<select id="copies"><option>1</option><option>2</option><option selected>3</option><option>5</option><option>10</option></select></div></div>
<div class="actions"><button class="btn" id="go">Build label sheet</button>
<button class="btn2" id="printbtn" hidden>Print / save as PDF</button></div>
<div class="sheet" id="sheet"></div>''',
 '''<h2>Printing tips</h2><p>Print at 100% scale (turn off "fit to page") so bar widths stay as designed, and use the printer dialog's "Save as PDF" if you want a file for a print shop. Matte label stock scans more reliably than glossy. Whatever the setup, scan one label from the first sheet before running the whole batch — a mis-scaled sheet is the most common cause of unscannable labels.</p>
<h2>Which type for which job</h2><p>Code 128 is the default for SKUs, bin locations and asset tags because it encodes any text compactly. EAN-13 and UPC-A are for retail products with GS1-issued numbers. Code 39 suits VINs and legacy industrial tags. If a code does not fit the chosen type (wrong digit count for EAN/UPC), it is flagged instead of silently mangled.</p>
<h2>Bigger batches</h2><p>For spreadsheet-driven runs — hundreds of rows, ZIP downloads, Avery 5160 sheets — use the <a href="/">bulk barcode generator</a>: free export up to 20 per batch, Pro from $4.99/month.</p>''',
 [("Can I save the sheet as a PDF?","Yes — use Print / save as PDF and choose the PDF destination in your browser's print dialog."),
  ("What label stock should I use?","Any matte sheet labels work for testing; for fixed die-cut layouts like Avery 5160, the bulk generator has an exact template."),
  ("Is it free?","Yes for everyday sheets, no sign-up or watermark.")],
 '''$('go').onclick=()=>{const lines=$('codes').value.split(/\\n/).map(s=>s.trim()).filter(Boolean),m=$('msg'),sheet=$('sheet');
 sheet.innerHTML='';$('printbtn').hidden=true;
 if(!lines.length){m.className='msg err';m.textContent='Paste at least one code.';return}
 const fmt=$('fmt').value,copies=+$('copies').value;let bad=0,total=0;
 lines.forEach(code=>{for(let i=0;i<copies;i++){const cell=document.createElement('div');cell.className='cell';
  cell.innerHTML='<svg></svg>';sheet.appendChild(cell);
  try{JsBarcode(cell.querySelector('svg'),code,{format:fmt,width:1.6,height:52,displayValue:true,fontSize:13,margin:6});total++}
  catch(e){cell.innerHTML='<span style="color:#b81f11">Invalid for '+fmt+': '+code+'</span>';bad++}}});
 m.className=bad?'msg err':'msg ok';
 m.textContent=total+' label(s) ready'+(bad?(' · '+bad+' invalid code(s) flagged'):'')+'. Scan a test label before the full run.';
 if(total)$('printbtn').hidden=false};
$('printbtn').onclick=()=>window.print();''')

print('pages built')
