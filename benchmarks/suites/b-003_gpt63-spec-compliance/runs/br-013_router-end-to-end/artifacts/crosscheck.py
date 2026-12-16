"""Cross-check costs and targeting; no rule decision depends on this diagnostic."""
import collections,hashlib,json,sys,subprocess as sp
from pathlib import Path
d=Path(sys.argv[1])
def read(n):return json.loads((d/n).read_text())
s=read('summary.json')
flow=read('workflow.json')
diag=read('diagnostics.json')
checks=read('protocol/checks.json')
audit={'arms':{},'pairs':{}}
for a in 'ABH':
    rows=[r for r in s['rows'] if r['arm']==a]
    assert len(rows)==6
    info=collections.Counter()
    summary={}
    stages=collections.Counter()
    for r in rows:
        n=r['id']
        o=read('observations/'+n+'.json')
        u=o['usage']
        activated=set(o['trace']['resolved'])
        for spec in flow[n]['whole']:
            activated.update(k for k,z in s['rules'].items() if z['spec']==spec)
        expected=set(r['scores'])
        exposed=set(o['trace']['expected_hint_ids']) if o['trace']['visible'] else set()
        summary[n]=dict(missing_activation=sorted(expected-activated),hint_without_activation=sorted(exposed-activated),missed=[k for k,v in r['scores'].items() if v==False])
        stages.update(diag[n]['output_bytes'])
        info.update(checked=len(expected),covered=len(activated&expected),extra=len(activated-expected),
          direct=len(o['trace']['direct']),hinted=len(exposed),shown_and_met=sum(r['scores'].get(k)==True for k in exposed),
          unformatted=int(not o.get('formatted',True)),blocked=o['trace']['blocks'],
          budget_hit=int(o['trace']['budget_events']>0),retry_hit=int(o['trace']['handoff_retries']>0),
          bytes=o['trace']['developer_hook_bytes'],gross=u['input_tokens']+u['output_tokens'],tokens=u['input_tokens']-u['cached_input_tokens']+u['output_tokens'],
          before_edit=flow[n]['before_edit'] or 0,cutoffs=int(flow[n]['before_edit']!=None),
          missed=len(summary[n]['missed']),without_test_p=sum(v is True for k,v in r['scores'].items() if k!='GO-TEST-001'),
          without_test_n=len(expected-{'GO-TEST-001'}),hint_at_target=len(exposed&expected))
    assert all(info[k]==s['totals'][a][k] for k in ['tokens','gross'])
    assert info['checked']==s['all'][a]['n']==114
    audit['arms'][a]=dict(counts=info,commands_stdout_bytes=stages,by_trial=summary)
    print(a,info)
for t in set(r['task'] for r in s['rows']):
    x={r['arm']:r for r in s['rows'] if r['task']==t}
    audit['pairs'][t]=dict(same_verdicts=x['B']['scores']==x['H']['scores'],
      same_resolved=set(flow[x['B']['id']]['resolved'])==set(flow[x['H']['id']]['resolved']),
      activation_diff_bytes=x['H']['activation_bytes']-x['B']['activation_bytes'],
      H_A_tokens=x['H']['tokens']-x['A']['tokens'],H_B_tokens=x['H']['tokens']-x['B']['tokens'])
for x,y in ['HA','HB']:
    audit[x+y+'_leave_one_out']={t:(s['totals'][x]['tokens']-next(r['tokens'] for r in s['rows'] if r['task']==t and r['arm']==x))/(s['totals'][y]['tokens']-next(r['tokens'] for r in s['rows'] if r['task']==t and r['arm']==y)) for t in audit['pairs']}
(d/'crosscheck.json').write_text(json.dumps(audit,indent=2,sort_keys=True)+'\n')
