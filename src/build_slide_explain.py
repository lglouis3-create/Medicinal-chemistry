"""build_slide_explain.py: turns the per-deck slide explanation files (src/slide_explain_src/*.json, JSON arrays
with one object per PDF page: deck, page, kind, title, lines, said, cite, notes) into src/slide_explain.js, which
defines SLIDE_EXPLAIN (keyed "<deck>/<page>") and SLIDE_DECKS for the slide viewer. Adapted from the DEENT site's
tools/build_slide_explain.py.

    python3 build_slide_explain.py            (run from src/ or anywhere)

kind: "content" (explained), "skip" (title, reading or section page: picture shown, no panel) or "omit" (no
picture published, e.g. a page of the available PDF that carries personal marks).
Checks (an error stops the build): every content or skip page has its picture deck/<deck>/<NN>.webp and no omit
page has one; every page of the deck has exactly one entry; content pages have 2-4 lines and a title; the cite names
the slide; no "this slide lists"-type sentences, no study-advice words, no exclamation marks; a "said" line begins
"In class, Dr. ..." and is not used where the cite names no lecture. Notes are not published."""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC_DIR = os.path.join(HERE, 'slide_explain_src')

# per deck: the viewer label, the page count, the citation strings that point at this deck (file names as the
# questions' cite fields spell them), and the slide's own printed title for each page, for the picture card
DECKS = {
    'l13': {
        'label': 'Lecture 13: CYP450 (Dr. Sikazwe)',
        'pages': 60,
        'match': ['MCMet-9_15_2026.pdf', 'MCMet-9.15.2026.pdf', 'Lecture #13', 'Lecture 13'],
        'titles': {
            1: 'PTI (PHAR 4342) ADMET Lecture #13', 2: 'ADMET Lectures', 3: 'CYP450 or CYP Superfamily',
            4: 'Objectives', 5: 'Why CYPs(1)?', 6: 'Why CYPs(2)?', 7: 'Why CYPs(3)?',
            8: 'CYP Characteristics(1)', 9: 'CYP Characteristics(2)', 10: 'CYP Characteristics(3)',
            11: 'CYP Characteristics(4)', 12: 'CYPs Catalytic Cycle Recap', 13: 'CYP oxidative mechanisms',
            14: 'CYP Expression(1)', 15: 'CYP Expression(2)', 16: 'CYP Isoform Metabolism of Clinical Drugs',
            17: 'Sample Clinical Drug Substrates', 18: 'CYP Family Attributes', 19: 'CYP Families(1)',
            20: 'CYP1 Family(2)', 21: 'CYP1 Family(3)', 22: 'CYP2 Family(1)', 23: 'CYP2 Family(2)',
            24: 'CYP2 Family(3)', 25: 'CYP2 Family(4)', 26: 'CYP2 Family(5)', 27: 'CYP2 Family(6)',
            28: 'CYP2 Family(7)', 29: 'CYP2 Family(8)', 30: 'CYP3 Family(1)', 31: 'CYP3 Family(2)',
            32: 'CYP3 Family(3)', 33: 'Other CYP450 Inducers', 34: 'Other CYP Inhibitors',
            35: '3A4 and GFJ Interactions', 36: 'hCYP Bioactivation of Procarcinogens & Toxins - 25 Years Data',
            37: 'CYP Bioactivation of Procarcinogens & Toxins', 38: 'CYP Polymorphisms(1)',
            39: 'CYP Polymorphisms(2)', 40: 'CYP Polymorphism Effects(1)', 41: 'CYP Polymorphism Effects(2)',
            42: 'CYP Polymorphism Effects(3)', 43: 'Some practice Questions/Cases', 44: 'Q: What do I know about CYPs?',
            45: 'Q: In polypharmacy, it is preferrable for a drug to be metabolically deactivated by several enzymes. Why?',
            46: 'Q. TRUE/FALSE', 47: 'Q. Given tramadol\u2019s biotransformation below, how would polymorphism (UM vs. PM) affect ODT levels?',
            48: 'Pollev-1', 49: 'TRUE/FALSE (1)', 50: 'TRUE/FALSE(2)', 51: 'TRUE/FALSE(3)', 52: 'Pollev-2',
            53: 'Pollev-3', 54: 'Q: Given Dichlofenac\u2019s metabolites, what phase II enzyme family is involved?',
            55: 'Q: What enzyme family is essential for electrophilic xenobiotic deactivation?',
            56: 'Q: Identify all the phase II reactions the circled FGs can undergo.', 57: 'CASE #1',
            58: 'CASE #2', 59: 'CASE #3', 60: 'Study Aid'},
    },
}

# a sentence that only says where a fact is written teaches nothing; study advice and exclamations are not written
BAD = [r'(?:^|[.;]\s+)(?:this|the) slide (?:lists|shows|says|is)\b', r'(?:^|[.;]\s+)slide \d+ (?:lists|shows|says)\b',
       r'\bremember\b', r'\bmake sure\b', r'\bkey takeaway\b', r'\bmemori[sz]e\b', r'!']


def main():
    files = sorted(glob.glob(os.path.join(SRC_DIR, '*.json')))
    out, errs, seen, omit = {}, [], {}, {}
    count = {'content': 0, 'skip': 0, 'omit': 0}
    for f in files:
        for e in json.load(open(f, encoding='utf-8')):
            deck, page, kind = e['deck'], int(e['page']), e.get('kind', 'content')
            where = f'{os.path.basename(f)} {deck}:{page}'
            if deck not in DECKS:
                errs.append(f'{where}: deck not in DECKS'); continue
            if (deck, page) in seen:
                errs.append(f'{where}: page listed twice')
            seen[(deck, page)] = kind
            pic = os.path.exists(os.path.join(ROOT, 'deck', deck, f'{page:02d}.webp'))
            if kind not in count:
                errs.append(f'{where}: unknown kind {kind!r}'); continue
            count[kind] += 1
            if kind == 'omit':
                if pic: errs.append(f'{where}: omitted page has a published picture')
                omit.setdefault(deck, []).append(page)
                continue
            if not pic:
                errs.append(f'{where}: no slide picture'); continue
            if kind != 'content':
                continue
            lines = [l.strip() for l in e.get('lines', []) if l.strip()]
            if not 2 <= len(lines) <= 4: errs.append(f'{where}: {len(lines)} lines (2-4)')
            if not (e.get('title') or '').strip(): errs.append(f'{where}: no title')
            cite = e.get('cite', '')
            if not re.search(r'\bslides?\s+\d', cite): errs.append(f'{where}: cite names no slide: {cite!r}')
            said = (e.get('said') or '').strip()
            if said:
                if not said.startswith('In class, Dr. '): errs.append(f'{where}: said does not begin "In class, Dr. "')
                if not re.search(r'\blecture\s+\d', cite): errs.append(f'{where}: said given but cite names no lecture')
            own = ' '.join(lines + [e.get('title', '')])
            for b in BAD:
                # the said line reports the lecture and may quote study advice; the explanation itself may not
                if re.search(b, own, re.I): errs.append(f'{where}: matches {b!r}')
            rec = {'title': e['title'], 'lines': lines, 'cite': cite}
            if said: rec['said'] = said[len('In class, '):]   # the viewer prints its own "In class:" label
            out[f'{deck}/{page}'] = rec
    for deck, d in DECKS.items():
        missing = [p for p in range(1, d['pages'] + 1) if (deck, p) not in seen]
        if missing: errs.append(f'{deck}: no entry for pages {missing}')
    for x in errs: print('ERROR', x)
    if errs:
        print(f'{len(errs)} errors; slide_explain.js not written'); sys.exit(1)
    decks = {k: {'label': d['label'], 'pages': d['pages'], 'match': d['match'],
                 'titles': {str(p): t for p, t in sorted(d['titles'].items())},
                 **({'omit': sorted(omit[k])} if k in omit else {})} for k, d in DECKS.items()}
    js = ('/* slide_explain.js: per-slide explanations shown under the slide in the viewer, and the decks the viewer\n'
          '   pictures come from (deck/<deck>/<NN>.webp). Generated by build_slide_explain.py from\n'
          '   slide_explain_src/*.json; do not edit by hand. */\n'
          'const SLIDE_EXPLAIN = ' + json.dumps(out, ensure_ascii=False, indent=1) + ';\n'
          'const SLIDE_DECKS = ' + json.dumps(decks, ensure_ascii=False, indent=1) + ';\n')
    open(os.path.join(HERE, 'slide_explain.js'), 'w', encoding='utf-8').write(js)
    print(f"slide_explain.js: {count['content']} explained pages, {count['skip']} skipped, {count['omit']} omitted; "
          f"decks {sorted(DECKS)}")


if __name__ == '__main__':
    main()
