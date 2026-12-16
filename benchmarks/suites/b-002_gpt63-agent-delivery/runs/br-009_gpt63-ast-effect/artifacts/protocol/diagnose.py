"""Estimate which functions matter from actual paired executions, not a source symbol allowlist."""
from pathlib import Path
import hashlib,json,os,re,shutil,subprocess as sp,tempfile,time
from collections import defaultdict
from portable import discover,tokens

here=Path(__file__).resolve().parent
def go(root,project,*args,**extra):
    env=dict(HOME=str(root/'judge'),GOCACHE=str(root/'judge-cache'),PATH=os.environ['PATH'],
             GOFLAGS='-mod=vendor',GOPROXY='off',GOTOOLCHAIN='local',GOWORK='off',
             GOMODCACHE=sp.check_output(['go','env','GOMODCACHE'],text=True).strip(),**extra)
    return sp.run(['go','test','-count=1',*args],cwd=project,env=env,
                  timeout=75,stdout=sp.PIPE,stderr=sp.STDOUT,text=True,errors='replace')

def execute(root,project,spec,trace):
    with tempfile.TemporaryDirectory(dir=root) as td:
        dest=shutil.copytree(project,Path(td)/'module',ignore=shutil.ignore_patterns('.git'))
        tree=None
        if trace:
            tree=json.loads(sp.check_output([str(root/'index'),str(dest),'trace']))
        shutil.copyfile(here/'trace.go',dest/'zz_rh_trace.go')
        shutil.copyfile(here/'exercise.go',dest/'zz_rh_public_test.go')
        p=go(root,dest,'-run','^TestRHKPublicExample$','-v','.',RHK_PUBLIC=json.dumps(spec))
        events=[json.loads(line[9:]) for line in p.stdout.splitlines() if line.startswith('RH_EVENT ')]
        if p.returncode or len(events)!=2*len(spec['pairs']):
            raise ValueError('public examples failed to run: '+p.stdout[:500])
        return tree,events

def name(fn):
    return '.'.join(filter(None,(fn['Receiver'],fn['Name'])))

def ranked(tree,rows,question,lex):
    fn=tree['functions']
    sites=tree['sites']
    words=tokens(question)
    traces={}
    contrast=defaultdict(set)
    active=defaultdict(set)
    differences=defaultdict(set)
    for hit,control in zip(rows[::2],rows[1::2]):
        for key,stack in hit['paths'].items():
            traces.setdefault(int(key),stack)
        for key,n in hit['hits'].items():
            i=int(key)
            owner=sites[i]['Fn']
            active[owner].add(i)
            if key not in control['hits']:
                contrast[owner].add(i)
            if n!=control['hits'].get(key,0):
                differences[owner].add(i)
    out=[]
    for k,stack in traces.items():
        f=fn[k]
        word_hits=words & {s.lower() for s in f['Literals'] or [] if 1<len(s)<=35}
        errors=[i for i in contrast[k] if sites[i]['Kind']=='error']
        cases=[i for i in active[k] if sites[i]['Kind']=='case' and tokens(sites[i]['Text'])&words]
        delta=len(contrast[k])
        lex_match=any(x['path']==f['Path'] and x['line']==f['Start'] for x in lex['sources'])
        score=(12*bool(errors)+5*min(2,len(cases))+2*min(2,len(word_hits))+
               2*min(3,delta)+min(3,len(differences[k]))+int(lex_match))
        out.append(dict(path=f['Path'],symbol=f['Name'],receiver=f['Receiver'],line=f['Start'],end=f['End'],
                        score=score,novel_sites=sorted(sites[i]['Line'] for i in contrast[k]),
                        error_sites=sorted(sites[i]['Line'] for i in errors),matched_literals=sorted(word_hits),
                        path_to_function=[name(fn[i]) for i in stack]))
    return sorted(out,key=lambda x:(-x['score'],len(x['path_to_function']),x['path'],x['line']))

def analyze(root,project,question,spec):
    lex=discover(project,question)
    tree,events=execute(root,project,spec,True)
    ranking=ranked(tree,events,question,lex)
    results=[{k:r[k] for k in ('value','error','pass')} for r in events]
    return dict(sources=ranking[:5],tests=lex['tests'],docs=lex['docs'],lexical=lex['sources'],
                traced_functions=len(ranking),examples=results,spec=spec)

def render(index,initial):
    out=['# 任务定位','根据真实复现路径排序，候选可能不完整。核对调用与边界，保持兼容，做最小修改。',
         '补回归测试，交付前运行 python3 verify.py。它复测原用例及公共示例，并将当前测试移回原实现。须核对旧版是否因本问题出现断言失败，编译失败不算。另跑普通测试。简报结果和缺口。',
         '## 实现候选与观测调用栈']
    for f in index['sources']:
        out.append(f"- {f['path']}:{f['line']}"+' → '.join([' ']+f['path_to_function'][-5:])+
                   (' 差异行 '+','.join(map(str,f['novel_sites'][:4])) if f['novel_sites'] else ''))
    out+=['## 现有用例',', '.join(t['name'] for t in index['tests']),'## 修改前实测',initial]
    for r in index['examples'][::2]:
        out.append((r['error'] or r['value'])[:170])
    return '\n'.join(out)+'\n'
