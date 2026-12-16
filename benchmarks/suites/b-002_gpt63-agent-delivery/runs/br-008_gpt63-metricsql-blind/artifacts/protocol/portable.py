"""Vocabulary-free lexical retriever for a Go module. Input is the current tree and request only."""
from collections import Counter
import math, re
from pathlib import Path

def tokens(s):
    words=set()
    for word in re.findall(r'[a-zA-Z][a-zA-Z0-9_]*|[\u4e00-\u9fff]+',s):
        if ord(word[0])>127:
            words.update(word[i:i+2] for i in range(len(word)-1))
        else:
            words.add(word.lower())
            split=re.sub(r'([a-z0-9])([A-Z])',r'\1 \2',word.replace('_',' '))
            words.update(split.lower().split())
    return {w for w in words if len(w)>1}

def discover(root,question):
    docs,code,tests=[],[],[]
    for file in sorted(root.rglob('*')):
        if not file.is_file() or file.is_symlink() or file.suffix not in ('.md','.go','.rst'):
            continue
        rel=file.relative_to(root)
        if any(p.startswith('.') or p in {'testdata','vendor','node_modules'} for p in rel.parts):
            continue
        if file.stat().st_size>1_500_000:
            continue
        text=file.read_text(errors='replace')
        path=str(rel)
        if file.suffix!='.go':
            for i,line in enumerate(text.splitlines(),1):
                if 12<=len(line.strip())<=350:
                    docs.append((path,i,'',line.strip()))
            continue
        test=path.endswith('_test.go')
        blocks=list(re.finditer(r'(?m)^func (?:\([^)]+\) )?(\w+)\(',text))
        for j,m in enumerate(blocks):
            sym=m[1]
            start=text.count('\n',0,m.start())+1
            body=text[m.start():blocks[j+1].start() if j+1<len(blocks) else len(text)]
            if test:
                if sym.startswith('Test') and len(sym)>4 and '*testing.T' in body[:180]:
                    tests.append((path,start,sym,body[:6000]))
            else:
                preceding=text[:m.start()].rstrip('\n').splitlines()
                comment=[]
                for line in reversed(preceding[-6:]):
                    if not line.strip().startswith('//'): break
                    comment.insert(0,line.strip())
                if comment and len(' '.join(comment))<=420:
                    docs.append((path,start-len(comment),sym,' '.join(comment)))
                code.append((path,start,sym,body[:3500]))
    query=tokens(question)
    entries=code+docs+tests
    corpus={item:tokens(item[3])|tokens(item[2]) for item in entries}
    df=Counter(k for group in corpus.values() for k in group)
    weight={k:math.log((len(entries)+1)/(1+df[k]))+1 for k in df}
    def score(item, q):
        path,_,sym,_=item
        def overlap(group):
            return sum(weight.get(w,0) for w in sorted(q&group))
        return ((overlap(corpus[item])+2*overlap(tokens(sym))+overlap(tokens(Path(path).stem))) /
                (1+math.log(1+len(corpus[item]))*.25))
    def rank(items,q):
        return sorted((x for x in items if score(x,q)>0),key=lambda x:(-score(x,q),x[:3]))
    sources=rank(code,query)[:5]
    expand=set().union(*(tokens(x[2]) for x in sources)) if sources else set()
    def extended(items):
        return sorted(rank(items, query|expand),
                      key=lambda x:(-(score(x,query)+.32*score(x,expand-query)),x[:3]))
    excerpts=[]
    size=0
    for p,line,sym,s in extended(docs):
        if size+len(s)>1100:continue
        excerpts.append(dict(path=p,line=line,text=s))
        size+=len(s)
        if len(excerpts)>=7:break
    selected=[]
    for p,line,sym,body in extended(tests)[:5]:
        lines=[(n+line,t.strip()) for n,t in enumerate(body.splitlines()) if 5<len(t.strip())<=165 and n>0]
        lines.sort(key=lambda x:(-len(tokens(x[1])&query),x[0]))
        selected.append(dict(path=p,line=line,name=sym,examples=lines[:2]))
    return dict(sources=[dict(path=p,line=i,symbol=s) for p,i,s,_ in sources],
                docs=excerpts,tests=selected)

def render(index,baseline):
    lines=['# 当前任务','在现有业务合同内做最小完整修改，补回归测试。下面是自动检索结果，按源码核对相关性，必要时扩大搜索。没有命中的要求仍然适用。',
           '交付前运行 python3 verify.py 复测所选仓库原有用例，再验证自己的测试。失败时定位原因并复测，报告实际范围和缺口。','## 可能相关的实现']
    lines.extend(f"- {x['path']} L{x['line']} {x['symbol']}" for x in index['sources'])
    lines.append('## 文档与源代码注释')
    lines.extend(f"- {x['path']} L{x['line']} {x['text']}" for x in index['docs'])
    lines.append('## 可能相关的现有测试')
    for t in index['tests']:
        lines.append(f"- {t['path']} L{t['line']} {t['name']}")
        lines.extend(f'  - L{i} {s}' for i,s in t['examples'])
    lines.extend(['## 首次本地实测',baseline])
    return '\n'.join(lines)+'\n'
