"""Minimal SNBT reader for the FTB Quests files (both our one-line output and FTB's own reformatting)."""
import re

TOKEN = re.compile(r'\s*(?:("(?:[^"\\]|\\.)*")|([{}\[\]:,])|([^\s{}\[\]:,"]+))')


def loads(text):
    toks = []
    pos = 0
    text = text.strip()
    while pos < len(text):
        m = TOKEN.match(text, pos)
        if not m:
            raise ValueError('bad SNBT near offset %d' % pos)
        pos = m.end()
        if m.group(1) is not None:
            toks.append(('s', re.sub(r'\\(.)', r'\1', m.group(1)[1:-1])))
        elif m.group(2) is not None:
            if m.group(2) != ',':
                toks.append(('p', m.group(2)))
        else:
            toks.append(('w', m.group(3)))
    i = 0

    def value():
        nonlocal i
        kind, tok = toks[i]
        i += 1
        if kind == 's':
            return tok
        if kind == 'w':
            if tok in ('true', 'false'):
                return tok == 'true'
            m = re.fullmatch(r'(-?\d+(?:\.\d+)?)[bBsSlLfFdD]?', tok)
            if m:
                return float(m.group(1)) if '.' in m.group(1) else int(m.group(1))
            return tok
        if tok == '{':
            out = {}
            while toks[i] != ('p', '}'):
                key = toks[i][1]
                i += 2  # key and ':'
                out[key] = value()
            i += 1
            return out
        if tok == '[':
            out = []
            while toks[i] != ('p', ']'):
                out.append(value())
            i += 1
            return out
        raise ValueError('unexpected %r' % tok)

    return value()


def load(path):
    with open(path, encoding='utf-8') as f:
        return loads(f.read())
