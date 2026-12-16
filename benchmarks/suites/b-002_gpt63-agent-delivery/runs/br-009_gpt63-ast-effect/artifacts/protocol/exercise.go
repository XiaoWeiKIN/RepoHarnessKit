package metricsql

import (
	"encoding/json"
	"fmt"
	"os"
	"strings"
	"testing"
)

func rhRun(api, input string) (string, error) {
	if api == "Prettify" {
		return Prettify(input)
	}
	n, err := Parse(input)
	if err != nil {
		return "", err
	}
	return string(n.AppendString(nil)), nil
}
func TestRHKPublicExample(t *testing.T) {
	var s struct {
		API    string
		Pairs  [][2]string
		Expect []interface{}
	}
	if e := json.Unmarshal([]byte(os.Getenv("RHK_PUBLIC")), &s); e != nil {
		t.Fatal(e)
	}
	// Prime module caches before tracing one invocation at a time.
	rhRun(s.API, s.Pairs[0][1])
	for i, pair := range s.Pairs {
		for j, input := range pair {
			rhPaths = map[int][]int{}
			rhHits = map[int]int{}
			got, err := rhRun(s.API, input)
			paths, hits := rhPaths, rhHits
			rhPaths = nil
			rhHits = nil
			pass := err == nil
			if pass && j == 0 {
				switch expected := s.Expect[i].(type) {
				case string:
					if s.API == "Prettify" {
						a, ea := rhRun("Parse", input)
						b, eb := rhRun("Parse", got)
						c, ec := Prettify(got)
						pass = strings.Contains(got, expected) && ea == nil && eb == nil && ec == nil && a == b && c == got
					} else {
						pass = got == expected
					}
				case []interface{}:
					second, e := rhRun("Parse", got)
					pass = e == nil && second == got
					for _, s := range expected {
						pass = pass && strings.Contains(got, s.(string))
					}
				}
			}
			msg := ""
			if err != nil {
				msg = err.Error()
			}
			b, e := json.Marshal(map[string]interface{}{"pass": pass, "value": got, "error": msg, "paths": paths, "hits": hits})
			if e != nil {
				t.Fatal(e)
			}
			fmt.Println("RH_EVENT", string(b))
		}
	}
}
