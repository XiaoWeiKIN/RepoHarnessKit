from pathlib import Path
import json
import shutil
import sys

POL = 'internal/policy/policy.go'
SEL = 'internal/storage/gormrepo/policies.go'
PUB = 'internal/storage/gormrepo/policy_rollouts.go'
ACK = 'internal/storage/gormrepo/reconcile.go'
BUG = 'return s.ServiceName == a.ServiceName'
FIX = BUG + ' && (s.Environment == "" || s.Environment == a.Environment)'
faults = {
    'resolve': {
        'ServiceEnv': (POL, FIX, BUG),
        'Specificity': (SEL, 'rank > top || (rank == top && item.Priority > selected.Priority)', 'item.Priority > selected.Priority || (item.Priority == selected.Priority && rank > top)'),
        'Tie': (SEL, 'item.BindingID < selected.BindingID','item.BindingID > selected.BindingID'),
        'ConflictHTTP': ('cmd/server/policies.go','"policy binding conflict", http.StatusConflict','"policy binding conflict", http.StatusUnprocessableEntity'),
    },
    'rollout': {
        'Filter': ('cmd/server/rollouts.go','Environment: body.Environment, ServiceName: body.ServiceName,','Environment: body.Environment,'),
        'Overflow': (PUB, 'Limit(maxRolloutTargets + 1)','Limit(maxRolloutTargets)'),
        'ActorReplay': (PUB, 'policyRevisionID, filter, batchSize, actor})','policyRevisionID, filter, batchSize, ""})'),
        'Override': (PUB, 'if resolved.PolicyRevisionID != policyRevisionID {','if resolved.PolicyRevisionID != policyRevisionID && resolved.ScopeType != policy.ScopeInstance {'),
    },
    'receipt': {
        'FailureText': ('cmd/server/main.go',', Error: raw.ErrorMessage}', '}'),
        'Unsent': (ACK, 'reported.Hash == assignment.DesiredHash && assignment.LastSentAt != nil','reported.Hash == assignment.DesiredHash'),
        'Duplicate': (ACK, 'if oldHash != reported.Hash || oldStatus != reported.Status', 'if reported.Status == "APPLIED" || oldHash != reported.Hash || oldStatus != reported.Status'),
        'Drift': (ACK, 'state == "APPLIED" && reported.Hash != assignment.DesiredHash','state == "APPLIED" && reported.Status == "FAILED" && reported.Hash != assignment.DesiredHash'),
    }
}

def edit(path, old, new):
    text = path.read_text()
    assert text.count(old) == 1, old
    path.write_text(text.replace(old,new))

def prepare(base, dest, task=None, single=None):
    shutil.copytree(base,dest)
    edit(dest/POL, BUG, FIX)
    for key,(file,old,new) in faults.get(task,{}).items():
        if single is None or single == key:
            edit(dest/file,old,new)

if __name__ == "__main__":
    root=Path(sys.argv[1])
    prepare(root/'seed',root/'reference')
    for task in faults:
        prepare(root/'seed',root/task,task)
