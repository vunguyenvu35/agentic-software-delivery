import re,sys
def load(p):
    L=open(p).read().split('\n'); out=[]; code=False
    for i,l in enumerate(L,1):
        if l.startswith('```'): code=not code; continue
        out.append((i,l,code))
    return out
def heads(lines):
    H={}
    for i,l,c in lines:
        if c: continue
        m=re.match(r'^(#{1,3}) (.*)',l)
        if m: H.setdefault(m.group(1),[]).append((i,m.group(2)))
    return H
for p,lang in [('content.md','vi'),('content_en.md','en')]:
    lines=load(p); H=heads(lines)
    secs=set(); chaps=set(); apps=set()
    for i,t in H.get('##',[]):
        m=re.match(r'([A-H]?\.?\d+(\.\d+)?|[A-H]\.\d+)\b',t)
        m=re.match(r'((?:[A-H]\.)?\d+(?:\.\d+)?)\s',t)
        if m: secs.add(m.group(1))
    for i,t in H.get('#',[]):
        m=re.match(r'(Chương|Chapter) (\d+)',t)
        if m: chaps.add(m.group(2))
        m=re.match(r'(Phụ lục|Appendix) ([A-H])',t)
        if m: apps.add(m.group(2))
    print('==',p,'chapters',sorted(chaps,key=int),'apps',sorted(apps),'n secs',len(secs))
    # numbering sequence of chapters
    ch=[int(re.match(r'(?:Chương|Chapter) (\d+)',t).group(1)) for i,t in H['#'] if re.match(r'(Chương|Chapter) \d+',t)]
    if ch!=list(range(1,len(ch)+1)): print('CHAPTER SEQ',ch)
    # sections within chapter sequence
    cur=None;prev=0
    for i,t in H.get('##',[]):
        m=re.match(r'(\d+)\.(\d+)\s',t)
        if m:
            c,s=int(m.group(1)),int(m.group(2))
            if c!=cur: cur=c; prev=0
            if s!=prev+1: print('SEC SEQ line',i,t)
            prev=s
    for i,t in H.get('##',[]):
        m=re.match(r'([A-H])\.(\d+)\s',t)
    # refs
    rx=[(r'(?:mục|section|sections|Mục|Section)\s+((?:[A-H]\.)?\d+\.\d+|[A-H]\.\d+)','sec'),
        (r'(?:Chương|Chapter|chương|chapter)\s+(\d+)(?:\.(\d+))?','chap'),
        (r'\b([A-H]\.\d{1,2})\b','sec'),
        (r'(?:Phụ lục|Appendix|phụ lục|appendix)\s+([A-H])\b','app')]
    for i,l,c in lines:
        if c or l.startswith('!['): continue
        for r,k in rx:
            for m in re.finditer(r,l):
                if k=='sec' and m.group(1) not in secs: print(f'{lang} L{i} missing sec {m.group(1)}: {l[:90]}')
                if k=='chap':
                    if m.group(1) not in chaps: print(f'{lang} L{i} missing chap {m.group(1)}')
                    if m.group(2) and f'{m.group(1)}.{m.group(2)}' not in secs: print(f'{lang} L{i} missing sec {m.group(1)}.{m.group(2)}')
                if k=='app' and m.group(1) not in apps: print(f'{lang} L{i} missing app {m.group(1)}')
