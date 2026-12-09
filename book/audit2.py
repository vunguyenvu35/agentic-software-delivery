import re
from audit import load, heads
def struct(p):
    lines=load(p); S=[]; cur='pre'; d={}
    for i,l,c in lines:
        m=None if c else re.match(r'^(#{1,3}) (.*)',l)
        if m:
            S.append([cur,d]); 
            t=m.group(2); n=re.match(r'((?:[A-H]\.)?\d+(?:\.\d+)?|Chương \d+|Chapter \d+|Phụ lục [A-H]|Appendix [A-H]|PHẦN [IVX]+|PART [IVX]+)',t)
            cur=(m.group(1), n.group(1).replace('Chương','Ch').replace('Chapter','Ch').replace('Phụ lục','App').replace('Appendix','App').replace('PHẦN','P').replace('PART','P') if n else '?')
            d={'tab':0,'bul':0,'num':0,'code':0,'chk':0,'quote':0}
        elif c: 
            if l.startswith('```'):pass
        else:
            if l.startswith('|') and not re.match(r'^\|[-| :]+\|$',l): d['tab']+=1
            elif l.startswith('- [ ]'): d['chk']+=1
            elif l.startswith('- '): d['bul']+=1
            elif re.match(r'^\d+\. ',l): d['num']+=1
            elif l.startswith('> '): d['quote']+=1
    S.append([cur,d]); return S
a=struct('content.md'); b=struct('content_en.md')
print(len(a),len(b))
for (ha,da),(hb,db) in zip(a,b):
    if ha[0]!=hb[0] or (ha[1]!=hb[1] and '?' not in (ha[1],hb[1])): print('HEAD',ha,hb)
    elif da!=db: print('DIFF',ha,{k:(da[k],db[k]) for k in da if da[k]!=db[k]})
