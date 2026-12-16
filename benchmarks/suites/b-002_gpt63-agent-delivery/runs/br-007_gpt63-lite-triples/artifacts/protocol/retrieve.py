"""APM terminology index. No fault IDs, private tests or grader data."""
import re

# Project vocabulary maps symptom terms to names used in the repository.
families = {
    'policy': (('policy-resolution','selector','策略解析','解析结果'),
               ('policies','policy-resolution','PolicyResolution','PolicyAPI'),
               ('selector','binding','priority','resolution','冲突','作用域','优先级','service','匹配','相同')),
    'publish': (('policy-rollout','分批','冻结'),
                ('policy-rollout','policy_rollout','PolicyRollout','RolloutAndResume','p32_rollout'),
                ('rollout','冻结','idempot','batch','override','snapshot','limit','filter','重试','筛选','候选','幂等')),
    'delivery': (('回执','assignment','ack','上报配置'),
                 ('reconcile','RemoteConfig','ACK','delivery'),
                 ('ack','applied','failed','stale','observed','hash','diagnostic','status','error','回执','审计')),
}

def retrieve(project, prompt):
    def hits(s, words):
        return sum(bool(re.search(r'(?<![a-z])ack(?![a-z])',s.lower())) if w.lower()=='ack'
                   else w.lower() in s.lower() for w in words)
    family = max(families, key=lambda k:hits(prompt,families[k][0]))
    cues, terms, vocabulary = families[family]
    if not hits(prompt,cues):
        raise ValueError('No known business domain')
    def rank(p):
        return 5*hits(p.stem,terms)+hits(p.stem,vocabulary)
    doc=min((project/'docs/architecture').glob('*.md'),key=lambda p:(-rank(p),p.name))
    lines=doc.read_text().splitlines()
    candidates=[(hits(s,vocabulary),i,s) for i,s in enumerate(lines,1)
                if len(s)>16 and not s.startswith(('#','>','    ')) and hits(s,vocabulary)]
    excerpt=[]
    size=0
    for score,i,s in sorted(candidates,key=lambda x:(-x[0],x[1])):
        if size+len(s)>1050:
            continue
        excerpt.append((i,s))
        size+=len(s)
        if len(excerpt)==7:
            break
    tests=[]
    for folder in ('cmd/server','internal/storage/gormrepo'):
        path=min((project/folder).glob('*_integration_test.go'),key=lambda p:(-rank(p),p.name))
        if not rank(path):
            raise ValueError('No related integration suite')
        src=path.read_text()
        functions=list(re.finditer(r'(?m)^func (Test\w+)\(t \*testing\.T\) \{',src))
        for j,m in enumerate(functions):
            end=functions[j+1].start() if j+1<len(functions) else len(src)
            part=src[m.start():end]
            if 'APM_TEST_POSTGRES_DSN' not in part:
                continue
            first=src.count('\n',0,m.start())+1
            examples=[]
            for line_no,line in enumerate(part.splitlines(),first):
                msg=re.search(r't\.(?:Fatal|Error)f?\("([^"]+)"',line)
                if msg and (hits(msg[1],vocabulary) or len(msg[1])>24):
                    examples.append((hits(msg[1],vocabulary),line_no,msg[1]))
            selected=sorted(examples,key=lambda e:(-e[0],e[1]))[:5]
            tests.append(dict(path=str(path.relative_to(project)),name=m[1],line=first,
                              examples=[(i,s) for _,i,s in sorted(selected,key=lambda e:e[1])]))
    if not tests:
        raise ValueError('No PostgreSQL contracts found')
    return dict(domain=family,doc=str(doc.relative_to(project)),lines=sorted(excerpt),tests=tests)

def render(selection, initial):
    result = ['# 本次任务的仓库指引',
              '按现有业务合同做最小完整修改，补回归测试。保持 API、数据隔离和事务约束。改动范围扩大时复查相关实现和测试。',
              '下方是自动检索到的原文和测试失败提示，按需查看源文件上下文。优先使用具体业务断言核对结果。',
              '交付前运行 python3 verify.py。它委托本机隔离环境运行所选原有 PostgreSQL 集成测试，使用当前生产 Go 代码。若失败则修正并重跑。另跑离线 Go 测试。简报行为变化、验证与缺口。',
              '## '+selection['doc']]
    result += [f'L{i} {s}' for i,s in selection['lines']]
    result += ['## 关联用例']
    for t in selection['tests']:
        result.append(f"- {t['path']} L{t['line']} {t['name']}")
        result += [f'  - L{i} {s}' for i,s in t['examples']]
    result += ['## 编辑前数据库实测',initial]
    return '\n\n'.join(result)+'\n'
