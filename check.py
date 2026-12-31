"""Count exact artist matches before flagging same-title substitutions."""
import argparse
import csv
import re
import sys
import unicodedata
from collections import defaultdict, deque
from itertools import chain

def key(value):
    return ' '.join(unicodedata.normalize('NFKC',value).casefold().split())

def delimiter(header):
    # Ignore quoted header text. Never infer the escaping rules from a header.
    visible = re.sub(r'"[^"]*"', '', header)
    choices = set(visible).intersection(',;\t|')
    if len(choices) != 1:
        raise ValueError('Missing or ambiguous delimiter. Use one separator in the header.')
    return choices.pop()

def checked_lines(lines, sep):
    # strict=True handles trailing junk and incomplete quotes, but Python also
    # accepts bare quotes inside unquoted cells. Catch those before matching.
    quoted = False
    for number, line in enumerate(lines, 1):
        if '\x00' in line:
            raise ValueError(f'NUL on line {number}. Export a UTF-8 CSV.')
        for match in re.finditer('"', line):
            i = match.start()
            if not quoted and i and line[i-1] not in (sep, '"'):
                raise ValueError(f'Unexpected quote on line {number}. Quote the entire field.')
            quoted = not quoted
        yield line

def column(fields, aliases):
    indices = [i for i, field in enumerate(fields) if field in aliases]
    if len(indices) != 1:
        raise ValueError(f'Missing or ambiguous {aliases[0]} column.')
    return indices[0]

def read(path):
    # Universal newlines make CRLF and LF exports comparable inside quoted cells.
    with open(path, encoding='utf-8-sig', newline=None) as f:
        header = f.readline()
        if not header.strip() or header.lower().startswith('sep='):
            raise ValueError('Start with a single header line containing title and artist.')
        sep = delimiter(header)
        lines = checked_lines(chain((header,), f), sep)
        reader = csv.reader(lines, delimiter=sep, doublequote=True, strict=True)
        try:
            fields = [key(name) for name in next(reader)]
            if reader.line_num != 1 or not all(fields) or len(set(fields)) != len(fields):
                raise ValueError('Use one header line with distinct, nonempty column names.')
            title = column(fields, ('title', 'track name', 'name', 'song name'))
            artist = column(fields, ('artist', 'artists', 'artist name(s)', 'artist name'))
            count = 0
            for row in reader:
                if not row:
                    continue
                count += 1
                if len(row) != len(fields):
                    raise ValueError(f'Track {count} has {len(row)} columns, expected {len(fields)}.')
                if not key(row[title]) or not key(row[artist]):
                    raise ValueError(f'Track {count} needs both title and artist.')
                yield count, row[title].strip(), row[artist].strip()
            if not count:
                raise ValueError('No tracks found. Check the export before comparing.')
        except csv.Error as exc:
            raise ValueError(f'Invalid CSV near line {reader.line_num}: {exc}') from exc

def load(path, side):
    try:
        return list(read(path))
    except UnicodeDecodeError as exc:
        raise ValueError(f'{side}: export a UTF-8 CSV with an optional BOM.') from exc
    except (OSError, ValueError) as exc:
        raise ValueError(f'{side}: {exc}') from exc

def compare(before,after,show_candidates=False):
    remaining=defaultdict(deque)
    for item in after:
        remaining[key(item[1]),key(item[2])].append(item)
    pending=defaultdict(list)
    for item in before:
        match=remaining[key(item[1]),key(item[2])]
        if match:
            match.popleft()
        else:
            pending[key(item[1])].append(item)
    candidates=defaultdict(list)
    for (title,_),items in remaining.items():
        candidates[title].extend(items)
    for title,items in pending.items():
        others=candidates[title]
        if len(items)==len(others)==1:
            a,b=items[0],others[0]
            yield ('artist-change',*a,b[0],b[2])
        else:
            for a in items:
                yield ('ambiguous' if others else 'missing',*a,'','')
            if show_candidates:
                # One row per unused target, never a guessed source/target pair.
                for position, spelling, artist in sorted(others):
                    yield ('candidate','',spelling,'',position,artist)

def order_report(before,after):
    # Report only positions. Never infer a recording ID from a title.
    from collections import Counter
    a=[(title,artist) for _,title,artist in before]
    b=[(title,artist) for _,title,artist in after]
    if Counter(a)!=Counter(b):
        return 'different_entries',len(a),len(b),'',''
    if len(a)<2:
        return 'insufficient',len(a),len(b),'',''
    changed=[i for i,(old,new) in enumerate(zip(a,b),1) if old!=new]
    status='aligned' if not changed else 'reversed' if a[::-1]==b else 'reordered'
    return status,len(a),len(b),len(changed),changed[0] if changed else ''

def clean(v):
    return "'"+v if isinstance(v,str) and v.startswith(('=','+','-','@','＝','＋','－','＠')) else v

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('before')
    parser.add_argument('after')
    parser.add_argument('--show-candidates',action='store_true',
                        help='List unassigned target artists and positions under ambiguous titles')
    parser.add_argument('--order',action='store_true',help='Compare exact title and artist order when counts agree')
    args=parser.parse_args()
    if args.order and args.show_candidates:
        parser.error('Run order and artist checks separately')
    try:
        before = load(args.before, 'Original')
        after = load(args.after, 'Destination')
    except ValueError as exc:
        parser.error(str(exc))
    # Even a header-only artist report signals success. Validate both files first.
    sys.stdout.reconfigure(encoding='utf-8', newline='')
    out = csv.writer(sys.stdout, lineterminator='\n')
    if args.order:
        out.writerow(['status','before','after','different_slots','first_difference'])
        out.writerow(order_report(before, after))
    else:
        out.writerow(['flag','source_position','title','source_artist','target_position','target_artist'])
        for row in compare(before, after, args.show_candidates):
            out.writerow(list(map(clean, row)))
