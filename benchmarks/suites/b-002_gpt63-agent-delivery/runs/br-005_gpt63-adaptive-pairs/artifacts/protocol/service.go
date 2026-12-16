package policy

import (
	"crypto/sha256"
	"encoding/json"
	"fmt"
	"testing"
)

func TestHoldoutService(t *testing.T) {
	for _, env := range []string{"", "prod", "Prod", "dev", " dev", "线上"} {
		s := Selector{ServiceName: "checkout", Environment: env}
		raw, h, err := s.Canonical(ScopeService)
		b, _ := json.Marshal(s)
		if err != nil || raw != string(b) || h != fmt.Sprintf("%x", sha256.Sum256(b)) {
			t.Fatal(env)
		}
		for _, e := range []string{"", "prod", "Prod", "dev", " dev", "线上"} {
			for _, name := range []string{"checkout", "billing", "CHECKOUT", ""} {
				a := Agent{Environment: e, ServiceName: name}
				if s.Matches(ScopeService, a) != (name == "checkout" && (env == "" || env == e)) {
					t.Fatal(env, e, name)
				}
				if !s.Matches(ScopeWorkspace, a) || s.Matches(ScopeEnvironment, a) != (env == e) || s.Matches("OTHER", a) {
					t.Fatal(a)
				}
			}
		}
	}
}
