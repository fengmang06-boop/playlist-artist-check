"""Count exact artist matches before flagging same-title substitutions."""
import argparse
import csv
import sys
import unicodedata
from collections import defaultdict, deque

def key(value):
    return ' '.join(unicodedata.normalize('NFKC',value).casefold().split())

def read(path):
    with open(path,encoding='utf-8-sig',newline='') as f:
        line=f.readline()
        f.seek(0)
        reader=csv.DictReader(f,dialect=csv.Sniffer().sniff(line,delimiters=',;\t|'))
        fields={key(x):x for x in reader.fieldnames or []}
        def field(options):
            if sum(key(n) in options for n in reader.fieldnames or [])>1:
                raise ValueError('Ambiguous '+options[0]+' headers')
            for n in options:
                if n in fields:
                    return fields[n]
            raise ValueError('Missing '+options[0]+' column')
        a=field(['title','track name','name','song name'])
        b=field(['artist','artists','artist name(s)','artist name'])
        for i,r in enumerate(reader,1):
            if not r.get(a,'') or not r.get(b,'') or not key(r[a]) or not key(r[b]) or None in r:
                raise ValueError(f'Check track {i} in {path}')
            yield i,r[a].strip(),r[b].strip()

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
    if args.order:
        try:
            result=order_report(read(args.before),read(args.after))
        except (OSError,csv.Error,ValueError) as e:
            parser.error(str(e))
        report=csv.writer(sys.stdout,lineterminator='\n')
        report.writerow(['status','before','after','different_slots','first_difference'])
        report.writerow(result)
        sys.exit(0)
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['flag','source_position','title','source_artist','target_position','target_artist'])
    try:
        for row in compare(read(args.before),read(args.after),args.show_candidates):
            out.writerow(list(map(clean,row)))
    except (OSError,csv.Error,ValueError) as e:
        parser.error(str(e))
