package metricsql

import (
	"encoding/json"
	"fmt"
	"os"
	"testing"
)

func TestHistoricalProbe(t *testing.T) {
	var queries []string
	if err := json.Unmarshal([]byte(os.Getenv("HOLD_QUERIES")), &queries); err != nil {
		t.Fatal(err)
	}
	for i, q := range queries {
		func() {
			defer func() {
				if recover() != nil {
					fmt.Printf("RESULT %d %q\n", i, "#panic")
				}
			}()
			var got string
			if os.Getenv("HOLD_TASK") == "format" {
				text, err := Prettify(q)
				if err != nil {
					got = "#error"
				} else {
					got = text
					again, e := Prettify(text)
					if e != nil || again != text {
						got += "#unstable"
					}
				}
			} else {
				node, err := Parse(q)
				if err != nil {
					got = "#error"
				} else {
					got = string(node.AppendString(nil))
				}
			}
			b, err := json.Marshal(got)
			if err != nil {
				t.Fatal(err)
			}
			fmt.Printf("RESULT %d %s\n", i, b)
		}()
	}
}
