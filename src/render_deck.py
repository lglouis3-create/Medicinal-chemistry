#!/usr/bin/env python3
"""Render a lecture deck to the pictures the slide viewer shows (PHAR 4342 Medicinal Chemistry).

    python3 render_deck.py l13                 every page of the Lecture 13 deck
    python3 render_deck.py l13 --only 20 21    just these pages
    python3 render_deck.py l13 --sheets DIR    also write contact sheets to DIR, for a look
                                               before the pictures are committed

Writes deck/<deck id>/<NN>.webp at the repository root (NN = the PDF page, two digits),
WIDTH px wide, WebP quality QUALITY, adapted from the DEENT site's render_deck.py.
The decks themselves are never committed: they are read from src/decks/ (DECKS below
names the file each deck id is rendered from). Pages listed in OMIT are not drawn.

Settings (2026-12-21, Lecture 13, 60 pages): 1200 px wide at WebP q70 keeps the
smallest table text on the substrate slides legible and the folder a few MB.

Contact details are covered before a page is saved, as on DEENT: every text line that
holds an email address, the words "office hours" or a Poll Everywhere join address is
painted over in the color of the slide beside it. Text positions come from
`pdftotext -bbox-layout` (poppler), so no extra Python package is needed.
"""
import os, re, subprocess, sys, tempfile
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WIDTH, QUALITY = 1200, 70
DECKS = {'l13': 'MCMet-9_15_2026.pdf'}
OMIT = {'l13': {57}}           # deck id -> pages not drawn: l13 57 carries freehand highlighter strokes (personal marks)

COVER = [re.compile(r'[\w.+-]+@[\w-]+\.[\w.-]+'), re.compile(r'office\s+hours?', re.I),
         re.compile(r'pollev\.com/\S', re.I)]


def cover_rects(pdf, p):
    """Rectangles (fractions of the page) of the text lines on page p to paint over."""
    out = subprocess.run(['pdftotext', '-bbox-layout', '-f', str(p), '-l', str(p), pdf, '-'],
                         capture_output=True, text=True, check=True).stdout
    out = re.sub(r'\sxmlns="[^"]+"', '', out, count=1)
    root = ET.fromstring(out)
    page = root.find('.//page')
    W, H = float(page.get('width')), float(page.get('height'))
    rects = []
    for line in page.iter('line'):
        text = ' '.join(w.text or '' for w in line.iter('word'))
        if any(c.search(text) for c in COVER):
            rects.append(tuple(float(line.get(k)) for k in ('xMin', 'yMin', 'xMax', 'yMax')))
    return [(a / W, b / H, c / W, d / H) for a, b, c, d in rects]


def encode(png, dest, cover):
    from PIL import Image, ImageDraw
    im = Image.open(png).convert('RGB')
    if cover:
        dr = ImageDraw.Draw(im)
        for x0, y0, x1, y1 in cover:
            xa, xb = max(0, int(x0 * im.width - 8)), min(im.width - 1, int(x1 * im.width + 8))
            ya, yb = max(0, int(y0 * im.height - 2)), min(im.height - 1, int(y1 * im.height + 2))
            sx = max(0, xa - 6)
            for y in range(ya, yb + 1):
                dr.line([(xa, y), (xb, y)], fill=im.getpixel((sx, y)))
    im.save(dest, 'WEBP', quality=QUALITY, method=6)
    return im.size, os.path.getsize(dest)


def sheet(deck, files, out_dir):
    from PIL import Image, ImageDraw
    cols, tw, per = 6, 300, 30
    ims = [(n, Image.open(f).convert('RGB')) for n, f in files]
    ims = [(n, im.resize((tw, round(tw * im.height / im.width)))) for n, im in ims]
    th = max(im.height for _, im in ims)
    for k, start in enumerate(range(0, len(ims), per), 1):
        part = ims[start:start + per]
        rows = (len(part) + cols - 1) // cols
        s = Image.new('RGB', (cols * (tw + 6), rows * (th + 20)), 'white')
        dr = ImageDraw.Draw(s)
        for i, (n, im) in enumerate(part):
            x, y = (i % cols) * (tw + 6), (i // cols) * (th + 20)
            s.paste(im, (x, y + 16))
            dr.text((x + 3, y + 2), f'{deck} {n}', fill='red')
        s.save(os.path.join(out_dir, f'{deck}_{k}.png'))


def main():
    a = sys.argv[1:]
    if not a or a[0] not in DECKS:
        sys.exit(f'usage: render_deck.py <{"|".join(DECKS)}> [--only N ...] [--sheets DIR]')
    did = a[0]
    only = [int(x) for x in a[a.index('--only') + 1:] if x.isdigit()] if '--only' in a else None
    sheets = a[a.index('--sheets') + 1] if '--sheets' in a else None
    pdf = os.path.join(HERE, 'decks', DECKS[did])
    if not os.path.isfile(pdf):
        sys.exit(f'ERROR: {pdf} is not there (download the deck from Google Drive into src/decks/)')
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True,
                                                         check=True).stdout).group(1))
    dest = os.path.join(ROOT, 'deck', did)
    os.makedirs(dest, exist_ok=True)
    total, covered, done = 0, [], []
    with tempfile.TemporaryDirectory() as t:
        for p in (only or range(1, n + 1)):
            if p in OMIT.get(did, set()):
                continue
            base = os.path.join(t, f'p{p}')
            subprocess.run(['pdftoppm', '-png', '-scale-to-x', str(WIDTH), '-scale-to-y', '-1', '-f', str(p),
                            '-l', str(p), '-singlefile', pdf, base], check=True, stderr=subprocess.DEVNULL)
            cov = cover_rects(pdf, p)
            if cov:
                covered.append(str(p))
            out = os.path.join(dest, f'{p:02d}.webp')
            size, b = encode(base + '.png', out, cov)
            total += b
            done.append((p, out))
    print(f'{did}: {len(done)} pages, {total / 1e6:.2f} MB under deck/{did}/, '
          f'largest {max(os.path.getsize(f) for _, f in done) // 1024} kB')
    print('contact details covered on page(s): ' + (', '.join(covered) or 'none'))
    if sheets:
        os.makedirs(sheets, exist_ok=True)
        sheet(did, done, sheets)


if __name__ == '__main__':
    main()
