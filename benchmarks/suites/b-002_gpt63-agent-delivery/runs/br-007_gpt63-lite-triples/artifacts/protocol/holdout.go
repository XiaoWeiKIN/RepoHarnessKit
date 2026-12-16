package main

import (
	"context"
	"crypto/rand"
	"database/sql"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"net/http/httptest"
	"os"
	"strings"
	"testing"
	"time"

	"github.com/XiaoWeiKIN/apm-control-plane/internal/appconfig"
	"github.com/XiaoWeiKIN/apm-control-plane/internal/auth"
	"github.com/XiaoWeiKIN/apm-control-plane/internal/config"
	"github.com/XiaoWeiKIN/apm-control-plane/internal/policy"
	g "github.com/XiaoWeiKIN/apm-control-plane/internal/storage/gormrepo"
	pb "github.com/open-telemetry/opamp-go/protobufs"
)

const holdCap = uint64(pb.AgentCapabilities_AgentCapabilities_AcceptsRemoteConfig | pb.AgentCapabilities_AgentCapabilities_ReportsRemoteConfig | pb.AgentCapabilities_AgentCapabilities_ReportsStatus)

type rig struct {
	t     *testing.T
	ctx   context.Context
	s     *g.Store
	db    *sql.DB
	ws    string
	p     auth.Principal
	creds *auth.Authenticator
	rev   string
}

func (r rig) check(err error) {
	r.t.Helper()
	if err != nil {
		r.t.Fatal("SETUP", err)
	}
}
func makeRig(t *testing.T, n int) rig {
	r := rig{t: t, ctx: context.Background()}
	var b [12]byte
	_, err := rand.Read(b[:])
	r.check(err)
	r.ws = "bench-" + hex.EncodeToString(b[:])
	r.p = auth.Principal{WorkspaceID: r.ws, CredentialID: "agent"}
	r.creds = auth.New([]appconfig.Credential{{ID: "admin", WorkspaceID: r.ws, Token: "test"}})
	dsn := os.Getenv("HOLDOUT_DSN")
	r.s, err = g.Open(r.ctx, appconfig.Database{Driver: "postgres", DSN: dsn, MaxOpen: 4, MaxIdle: 1, MaxLifetime: time.Minute})
	r.check(err)
	t.Cleanup(func() { r.s.Close() })
	r.db, err = sql.Open("pgx", dsn)
	r.check(err)
	t.Cleanup(func() { r.db.Close() })
	for j := 1; j <= n; j++ {
		r.agent(j, "shop")
	}
	r.rev = r.revision("normal", 0.2)
	return r
}
func heldID(i int) string { return fmt.Sprintf("%032x", i) }
func (r rig) agent(i int, svc string) {
	_, err := r.s.Observe(r.ctx, r.p, heldID(i), g.Observation{SeenAt: time.Now().UTC(), Transport: "http", Capabilities: holdCap, Description: &g.Description{Kind: config.JavaAgentKind, Service: svc, Environment: "prod"}})
	r.check(err)
}
func (r rig) revision(name string, rate float64) string {
	_, rev, err := r.s.CreatePolicy(r.ctx, r.ws, "admin", name, rate)
	r.check(err)
	return rev.PolicyRevisionID
}
func (r rig) bind(rev, scope string, sel policy.Selector, priority int) string {
	row, err := r.s.CreatePolicyBinding(r.ctx, r.ws, "admin", g.BindingInput{PolicyRevisionID: rev, ScopeType: scope, Selector: sel, Priority: priority})
	r.check(err)
	return row.BindingID
}
func (r rig) count(table string) int {
	var n int
	r.check(r.db.QueryRow("SELECT count(*) FROM "+table+" WHERE workspace_id=$1", r.ws).Scan(&n))
	return n
}
func (r rig) resolve() (int, g.PolicyResolution) {
	id := heldID(1)
	req := httptest.NewRequest("GET", "/api/v1/agents/"+id+"/policy-resolution", nil)
	req.SetPathValue("uid", id)
	req.Header.Set("Authorization", "Bearer test")
	w := httptest.NewRecorder()
	policyAPI(r.s, r.creds).ServeHTTP(w, req)
	var out g.PolicyResolution
	if w.Code == 200 {
		r.check(json.Unmarshal(w.Body.Bytes(), &out))
	}
	return w.Code, out
}
func TestHoldResolve(t *testing.T) {
	t.Run("ServiceEnv", func(t *testing.T) {
		r := makeRig(t, 1)
		r.bind(r.rev, policy.ScopeService, policy.Selector{ServiceName: "shop", Environment: "dev"}, 1)
		if c, _ := r.resolve(); c != 404 {
			t.Errorf("cross-environment match, status %d", c)
		}
	})
	t.Run("Specificity", func(t *testing.T) {
		r := makeRig(t, 1)
		r.bind(r.rev, policy.ScopeWorkspace, policy.Selector{}, 99)
		id := r.bind(r.revision("specific", 0.7), policy.ScopeInstance, policy.Selector{InstanceUID: heldID(1)}, 1)
		if c, x := r.resolve(); c != 200 || x.BindingID != id {
			t.Errorf("specific binding lost to priority, status %d", c)
		}
	})
	t.Run("Tie", func(t *testing.T) {
		r := makeRig(t, 1)
		a := r.bind(r.rev, policy.ScopeWorkspace, policy.Selector{}, 1)
		b := r.bind(r.revision("same", 0.2), policy.ScopeWorkspace, policy.Selector{}, 1)
		if c, x := r.resolve(); c != 200 || x.BindingID != min(a, b) {
			t.Errorf("equal-content tie, status %d", c)
		}
	})
	t.Run("ConflictHTTP", func(t *testing.T) {
		r := makeRig(t, 1)
		r.bind(r.rev, policy.ScopeWorkspace, policy.Selector{}, 1)
		r.bind(r.revision("other", 0.8), policy.ScopeWorkspace, policy.Selector{}, 1)
		if c, _ := r.resolve(); c != 409 {
			t.Errorf("conflict status %d", c)
		}
	})
	t.Run("GuardWildcard", func(t *testing.T) {
		r := makeRig(t, 1)
		id := r.bind(r.rev, policy.ScopeService, policy.Selector{ServiceName: "shop"}, 1)
		if c, out := r.resolve(); c != 200 || out.BindingID != id || r.count("config_revisions")+r.count("agent_assignments") != 0 {
			t.Error("wildcard or read-only contract")
		}
	})
	t.Run("GuardPriority", func(t *testing.T) {
		r := makeRig(t, 1)
		r.bind(r.rev, policy.ScopeWorkspace, policy.Selector{}, 0)
		r.bind(r.revision("other", 0.8), policy.ScopeWorkspace, policy.Selector{}, 0)
		id := r.bind(r.rev, policy.ScopeWorkspace, policy.Selector{}, 1)
		if c, x := r.resolve(); c != 200 || x.BindingID != id {
			t.Error("lower conflict must not affect winner")
		}
	})
}
func (r rig) pub(actor, key string) (g.RolloutView, error) {
	return r.s.PublishPolicyRollout(r.ctx, r.ws, actor, r.rev, g.PolicyRolloutFilter{}, 1, key)
}
func rolloutRig(t *testing.T, n int) rig {
	r := makeRig(t, n)
	r.bind(r.rev, policy.ScopeWorkspace, policy.Selector{}, 1)
	return r
}
func TestHoldRollout(t *testing.T) {
	t.Run("Filter", func(t *testing.T) {
		r := rolloutRig(t, 2)
		r.agent(3, "billing")
		body := fmt.Sprintf("{\"policy_revision_id\":%q,\"service_name\":\"shop\",\"environment\":\"prod\",\"batch_size\":1}", r.rev)
		req := httptest.NewRequest("POST", "/api/v1/policy-rollouts", strings.NewReader(body))
		req.Header.Set("Authorization", "Bearer test")
		w := httptest.NewRecorder()
		adminRolloutHandler(r.s, r.creds, nil).ServeHTTP(w, req)
		var x g.RolloutView
		if w.Code != 202 || json.Unmarshal(w.Body.Bytes(), &x) != nil || len(x.Targets) != 2 || x.Targets[0].InstanceUID != heldID(1) || x.Targets[1].InstanceUID != heldID(2) {
			t.Errorf("filter: status %d, targets %d", w.Code, len(x.Targets))
		}
	})
	t.Run("Overflow", func(t *testing.T) {
		r := rolloutRig(t, 17)
		_, e := r.pub("admin", "")
		if !errors.Is(e, g.ErrInvalidRollout) || r.count("config_revisions")+r.count("config_releases") != 0 {
			t.Error("oversized cohort must reject without writes")
		}
	})
	t.Run("ActorReplay", func(t *testing.T) {
		r := rolloutRig(t, 2)
		_, e := r.pub("admin", "k")
		r.check(e)
		if _, e = r.pub("other", "k"); !errors.Is(e, g.ErrReleaseConflict) || r.count("config_revisions") != 1 {
			t.Error("same key, different actor")
		}
	})
	t.Run("Override", func(t *testing.T) {
		r := rolloutRig(t, 3)
		r.bind(r.revision("special", 0.8), policy.ScopeInstance, policy.Selector{InstanceUID: heldID(3)}, 2)
		v, e := r.pub("admin", "")
		if e != nil || len(v.Targets) != 2 || v.Targets[0].InstanceUID != heldID(1) || v.Targets[1].InstanceUID != heldID(2) {
			t.Error("included overridden instance")
		}
	})
	t.Run("GuardReplay", func(t *testing.T) {
		r := rolloutRig(t, 2)
		a, e := r.pub("admin", "k")
		r.check(e)
		r.agent(3, "shop")
		b, e := r.pub("admin", "k")
		if e != nil || b.ReleaseID != a.ReleaseID || len(b.Targets) != 2 || r.count("config_revisions") != 1 || r.count("agent_assignments") != 1 {
			t.Error("retry must retain snapshot and first batch")
		}
	})
	t.Run("GuardMax", func(t *testing.T) {
		r := rolloutRig(t, 16)
		v, e := r.pub("admin", "")
		if e != nil || len(v.Targets) != 16 {
			t.Error("16 must fit")
		}
	})
}
func receiptRig(t *testing.T, offer bool) (rig, string) {
	r := makeRig(t, 1)
	snap, e := config.CompileJavaSampling(0.2)
	r.check(e)
	rev, e := r.s.CreateConfigRevision(r.ctx, r.ws, "admin", snap)
	r.check(e)
	_, e = r.s.PublishAgentConfig(r.ctx, r.ws, heldID(1), rev.ConfigRevisionID, "admin", "")
	r.check(e)
	if offer {
		v, _, e := r.s.ReconcileAgentConfig(r.ctx, r.ws, heldID(1), nil, true)
		r.check(e)
		if v == nil {
			t.Fatal("missing offer")
		}
	}
	return r, rev.ConfigHash
}
func (r rig) current() g.AgentAssignmentRecord {
	v, e := r.s.GetAgentAssignment(r.ctx, r.ws, heldID(1))
	r.check(e)
	return v
}
func (r rig) ack(h string) g.AgentAssignmentRecord {
	_, _, e := r.s.ReconcileAgentConfig(r.ctx, r.ws, heldID(1), &g.ConfigStatus{Hash: h, Status: "APPLIED"}, false)
	r.check(e)
	return r.current()
}
func TestHoldReceipt(t *testing.T) {
	t.Run("FailureText", func(t *testing.T) {
		r, h := receiptRig(t, true)
		reg := newRegistry(r.s, time.Second)
		reg.delivery = r.s
		uid, _ := hex.DecodeString(heldID(1))
		hash, _ := hex.DecodeString(h)
		_, _, e := reg.update(r.ctx, r.p, false, nil, &pb.AgentToServer{InstanceUid: uid, SequenceNum: 1, Capabilities: holdCap, RemoteConfigStatus: &pb.RemoteConfigStatus{Status: pb.RemoteConfigStatuses_RemoteConfigStatuses_FAILED, LastRemoteConfigHash: hash, ErrorMessage: "bad content"}})
		r.check(e)
		a := r.current()
		var msg string
		r.check(r.db.QueryRow("SELECT last_error FROM release_targets WHERE workspace_id=$1", r.ws).Scan(&msg))
		if a.State != "FAILED" || a.LastError != "bad content" || msg != a.LastError {
			t.Error("failure text lost")
		}
	})
	t.Run("Unsent", func(t *testing.T) {
		r, h := receiptRig(t, false)
		a := r.ack(h)
		if a.State != "PENDING" || a.ObservedHash == nil || *a.ObservedHash != h {
			t.Errorf("unoffered hash state %s", a.State)
		}
	})
	t.Run("Duplicate", func(t *testing.T) {
		r, h := receiptRig(t, true)
		a := r.ack(h)
		n := r.count("config_events")
		b := r.ack(h)
		if b.State != "APPLIED" || b.RowVersion != a.RowVersion || r.count("config_events") != n {
			t.Error("duplicate caused write")
		}
	})
	t.Run("Drift", func(t *testing.T) {
		r, h := receiptRig(t, true)
		r.ack(h)
		a := r.ack(strings.Repeat("0", 64))
		if a.State != "PENDING" || a.DesiredHash != h {
			t.Errorf("contradiction left %s", a.State)
		}
	})
	t.Run("GuardMatch", func(t *testing.T) {
		r, h := receiptRig(t, true)
		if a := r.ack(h); a.State != "APPLIED" || a.LastError != "" {
			t.Error("valid receipt rejected")
		}
	})
	t.Run("GuardRetry", func(t *testing.T) {
		r, _ := receiptRig(t, true)
		v, exists, e := r.s.ReconcileAgentConfig(r.ctx, r.ws, heldID(1), nil, true)
		if v != nil || !exists || e != nil || r.current().AttemptCount != 1 {
			t.Error("retry window")
		}
	})
}
