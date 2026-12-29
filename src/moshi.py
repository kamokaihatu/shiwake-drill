# 模擬問題（自作274問）を index.html の問題の配列 H に入れる。使い方: python3 src/moshi.py
# id は mo<回>-<大問>-<番号>。学習記録のキーなので、公開後は並びを変えない（足すときは各回の最後に足す）。
import json,re,os,collections
from moshi_b import OUT
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','index.html')
h=open(P,encoding='utf8').read()
acc=json.loads(re.search(r'^const ACC=(\[.*?\]);',h,re.M).group(1))
gk={a for a,_ in json.loads(re.search(r'^const GK=(\[.*?\]);',h,re.M).group(1))}
T={1:"模擬 第1問 仕訳",2:"模擬 第2問 計算",3:"模擬 第3問",4:"模擬 第4問",5:"模擬 第5問 精算表"}
js=lambda x:json.dumps(x,ensure_ascii=False)
cnt=collections.Counter(); rows=[]; ng=set()
for s,p,k in sorted(OUT,key=lambda x:(x[1],x[0])):
    cnt[s,p]+=1; i=cnt[s,p]
    q=f"模擬第{s}回{'('+str(i)+')' if p<3 else ' 第'+str(p)+'問'} {k['q']}"
    r=f'{{id:"mo{s}-{p}-{i}",t:{js(T[p])},q:{js(q)},'
    if 'L' in k:
        li=[]
        for a in [x[0] for x in k['L']+k['R']]+k['d']:
            if a not in li: li.append(a)
            if a not in acc: ng.add(a)
        li.sort(key=lambda a:acc.index(a) if a in acc else 999)
        r+=f"L:{js(k['L'])},R:{js(k['R'])},list:{js(li)},"
    elif 'right' in k:
        o=list(k['wrong']); a=(s*7+i*3+p)%(len(o)+1); o.insert(a,k['right']); r+=f"o:{js(o)},a:{a},"
    else: r+=f"ans:{k['ans']},u:{js(k['u'])},f:{js(k['f'])},"
    rows.append(r+f"e:{js(k['e'])}}}")
print("ACCにない科目:",ng)
L=h.split('\n')
drop=[i for i,l in enumerate(L) if re.match(r'\{id:"(p\d\d|mo\d+)-',l)]
assert drop==list(range(drop[0],drop[-1]+1)) and L[drop[-1]+1]=='];'
L[drop[0]:drop[-1]+1]=[r+',' for r in rows[:-1]]+[rows[-1]]
open(P,'w',encoding='utf8').write('\n'.join(L))
print(len(drop),'→',len(rows),dict(collections.Counter(p for _,p in cnt.elements())))
