"""OCR all image-only PDFs in raw/papers/ that lack text extraction.
Writes <basename>.ocr.txt alongside each PDF. Uses EasyOCR (CPU).
Skips PDFs that already have .ocr.txt with content >100 chars.
"""
import os
import sys
import time
import fitz
import easyocr

PAPERS = 'raw/papers'
PAGES_PER_PDF = 4  # title page + abstract + intro = usually enough
DPI = 180  # balance speed vs accuracy

# Target list: image-only PDFs (0 chars from pypdf/pymupdf)
IMAGE_ONLY = [
    '00ehb411.pdf', '03ehb290.pdf', '05ajsp173.pdf', '05pr533.pdf',
    '05rs275.pdf', '05spq121.pdf', '06spq270.pdf', '07SPQ461.pdf',
    '08AJSPExchange196.pdf', '09PNAS115520.pdf', '116.pdf', '1980as.pdf',
    '240.pdf', '248.pdf', '265.pdf', '422.pdf', '83jpsp.pdf',
    '84JPSP1069.pdf', '86JPR129.pdf', '86JPSP67.pdf', '87.pdf',
    '88AJS833.pdf', '88SPQ265.pdf', '88SPQ32.pdf', '94.pdf',
    '98ajs165.pdf', '98ajsp315.pdf', '99ajsp145.pdf', '99rs27.pdf',
    '_triangle.pdf', 'ajs83.pdf', 'commitment.pdf', 'play.pdf',
    'psp81.pdf', 'spq2000yk.pdf',
]

print(f'OCR target: {len(IMAGE_ONLY)} PDFs', flush=True)
print('Initializing EasyOCR (en)...', flush=True)
t0 = time.time()
reader = easyocr.Reader(['en'], gpu=False, verbose=False)
print(f'Reader init: {time.time()-t0:.1f}s', flush=True)

done = skip = fail = 0
for i, fn in enumerate(IMAGE_ONLY, 1):
    pdf = os.path.join(PAPERS, fn)
    ocr_path = pdf[:-4] + '.ocr.txt'
    if not os.path.exists(pdf):
        print(f'[{i}/{len(IMAGE_ONLY)}] MISSING {fn}', flush=True)
        fail += 1
        continue
    if os.path.exists(ocr_path):
        with open(ocr_path, encoding='utf-8') as f:
            if len(f.read()) > 100:
                print(f'[{i}/{len(IMAGE_ONLY)}] SKIP {fn} (already OCR\'d)', flush=True)
                skip += 1
                continue
    t_pdf = time.time()
    try:
        doc = fitz.open(pdf)
        n = min(len(doc), PAGES_PER_PDF)
        parts = []
        for p in range(n):
            page = doc[p]
            pix = page.get_pixmap(dpi=DPI)
            img_bytes = pix.tobytes('png')
            blocks = reader.readtext(img_bytes, detail=0, paragraph=True)
            page_text = '\n'.join(blocks)
            parts.append(f'--- PAGE {p+1} ---\n{page_text}')
        doc.close()
        full = f'# OCR (EasyOCR) of {fn} - first {n} pages, {DPI} DPI\n\n' + '\n\n'.join(parts)
        with open(ocr_path, 'w', encoding='utf-8') as f:
            f.write(full)
        elapsed = time.time() - t_pdf
        chars = sum(len(p) for p in parts)
        print(f'[{i}/{len(IMAGE_ONLY)}] OK   {fn} ({elapsed:.1f}s, {chars} chars, {n} pages)', flush=True)
        done += 1
    except Exception as e:
        print(f'[{i}/{len(IMAGE_ONLY)}] FAIL {fn}: {e}', flush=True)
        fail += 1

print(f'\n=== DONE === done={done} skip={skip} fail={fail}', flush=True)
