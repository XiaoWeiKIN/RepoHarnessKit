package policy

import (
	"crypto/sha256"
	"encoding/json"
	"errors"
	"fmt"
	"testing"
)

func TestHoldoutUTF8(t *testing.T) {
	for _, v := range []string{"a\xff", "a\xc3", "\xed\xa0\x80", "X\x80Y", "\xc0\xaf", "t\xe2\x82"} {
		for _, x := range []struct {
			k string
			s Selector
		}{{ScopeEnvironment, Selector{Environment: v}}, {ScopeService, Selector{ServiceName: v}}, {ScopeService, Selector{ServiceName: "x", Environment: v}}, {ScopeWorkspace, Selector{Environment: v}}, {ScopeInstance, Selector{InstanceUID: v}}} {
			raw, h, err := x.s.Canonical(x.k)
			if raw != "" || h != "" || !errors.Is(err, ErrInvalid) {
				t.Fatal(x)
			}
		}
	}
	for _, v := range []string{"�", "hello�", "中<>&", "\u0000", "e\u0301", "😀"} {
		s := Selector{Environment: v, ServiceName: v}
		b, _ := json.Marshal(s)
		r, h, e := s.Canonical(ScopeService)
		if e != nil || r != string(b) || h != fmt.Sprintf("%x", sha256.Sum256(b)) {
			t.Fatal(v)
		}
	}
}
