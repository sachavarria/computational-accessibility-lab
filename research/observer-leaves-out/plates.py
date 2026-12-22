from pathlib import Path
import csv
from xml.etree import ElementTree as ET

with open('cells.csv') as f:
    trials = {int(r['item']):r for r in csv.DictReader(f)}
fields = ['group','time','id','digits']
pairs = []
for block in Path('tables.txt').read_text().strip().split('\n\n'):
    head,*rows = [line.split() for line in block.splitlines()]
    g,t,group,end,time,identity = head
    letters = ''.join(r[1] for r in rows)
    pair = []
    for n,idx,values in [(g,[0,4],[group,end]),(t,[2,3],[time,identity])]:
        trial = trials[int(n)]
        answer, = [r[1] for r in rows if [r[i] for i in idx]==values]
        assert answer == trial['reply'] == trial['expected']
        for k in fields:
            s=trial[k+'_rows']
            assert set(s)<=set(letters) and len(set(s))==len(s)==int(trial[k+'_count'])
        pair.append((n,trial,rows))
    pairs.append(pair)
for j,want in enumerate([[14,9,9,12],[6,13,13,13]]):
    assert [sum(int(p[j][1][k+'_count']) for p in pairs) for k in fields]==want

def plate(name,subset,large):
    parts=[]
    desc=[]
    step=141 if large else 115
    def text(x,y,label,size=12,color='#182c46'):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="middle">{label}</text>')
    for i,pair in enumerate(subset):
        for col,(n,trial,rows) in enumerate(pair):
            x=col*180
            y=i*step
            color=['#2546a8','#a63d20'][col]
            text(x+90,y+16,n+' / '+['Group + digits','Time + ID'][col],13,color)
            desc.append('Trial '+n)
            for j,k in enumerate(['G','T','ID','Digits']):
                text(x+37+j*35,y+34,k,10)
            for l,(g,r,t,d,b) in enumerate(rows):
                cy=y+49+l*(24 if large else 18)
                text(x+10,cy+4,r)
                kept=[]
                for j,v in enumerate([g,t,d,b]):
                    cx=x+37+j*35
                    show=r in trial[fields[j]+'_rows']
                    if show: kept.append(fields[j]+' '+v)
                    w=33 if large else 14
                    h=22 if large else 14
                    fill=color if show else '#dce2e8'
                    parts.append(f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" fill="{fill}"/>')
                    if large and show: text(cx,cy+4,v,11,'white')
                desc.append(r+' '+(', '.join(kept) or 'empty'))
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {len(subset)*step}" font-family="Space, sans-serif" role="img" aria-label="{"; ".join(desc)}">'+''.join(parts)+'</svg>'
    ET.fromstring(svg)
    Path(name+'.svg').write_text(svg+'\n')
plate('two',[pairs[1]],True)
plate('atlas',pairs,False)
