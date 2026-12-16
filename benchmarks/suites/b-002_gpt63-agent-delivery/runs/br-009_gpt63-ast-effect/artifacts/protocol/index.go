// Index a Go package. The optional second argument enables instrumentation on a disposable copy.
package main

import (
	"encoding/json"
	"fmt"
	"go/ast"
	"go/parser"
	"go/token"
	"os"
	"path/filepath"
	"sort"
	"strconv"
	"strings"
)

type Function struct {
	Path, Name, Receiver, Body string
	Start, End                 int
	Literals                   []string
}
type Site struct {
	Fn, Line   int
	Kind, Text string
}
type Edit struct {
	offset int
	code   string
}

func must(e error) {
	if e != nil {
		panic(e)
	}
}
func main() {
	dir := os.Args[1]
	names, err := filepath.Glob(filepath.Join(dir, "*.go"))
	must(err)
	fns := []Function{}
	sites := []Site{}
	for _, name := range names {
		if strings.HasSuffix(name, "_test.go") {
			continue
		}
		data, e := os.ReadFile(name)
		must(e)
		fs := token.NewFileSet()
		file, e := parser.ParseFile(fs, name, data, 0)
		must(e)
		pos := fs.Position
		text := func(n ast.Node) string { return string(data[pos(n.Pos()).Offset:pos(n.End()).Offset]) }
		var edits []Edit
		for _, decl := range file.Decls {
			f, ok := decl.(*ast.FuncDecl)
			if !ok || f.Body == nil {
				continue
			}
			fn := Function{Path: filepath.Base(name), Name: f.Name.Name, Body: text(f.Body), Start: pos(f.Pos()).Line, End: pos(f.End()).Line}
			if f.Recv != nil {
				fn.Receiver = strings.TrimPrefix(text(f.Recv.List[0].Type), "*")
			}
			fid := len(fns)
			edits = append(edits, Edit{pos(f.Body.Lbrace).Offset + 1, fmt.Sprintf("defer rhEnter(%d)();", fid)})
			site := func(p token.Pos, kind, s string) {
				id := len(sites)
				sites = append(sites, Site{fid, pos(p).Line, kind, s})
				edits = append(edits, Edit{pos(p).Offset + 1, fmt.Sprintf("rhHit(%d);", id)})
			}
			ast.Inspect(f.Body, func(n ast.Node) bool {
				switch v := n.(type) {
				case *ast.FuncLit:
					return false
				case *ast.BasicLit:
					if v.Kind == token.STRING {
						if s, err := strconv.Unquote(v.Value); err == nil {
							fn.Literals = append(fn.Literals, s)
						}
					}
				case *ast.IfStmt:
					site(v.Body.Lbrace, "if", text(v.Cond))
					if b, ok := v.Else.(*ast.BlockStmt); ok {
						site(b.Lbrace, "else", text(v.Cond))
					}
				case *ast.CaseClause:
					site(v.Colon, "case", string(data[pos(v.Case).Offset:pos(v.Colon).Offset]))
				case *ast.ReturnStmt:
					if len(v.Results) > 0 {
						ret := text(v)
						if strings.Contains(ret, "Errorf(") || strings.Contains(ret, "errors.New(") {
							site(v.Return-1, "error", ret)
						}
					}
				}
				return true
			})
			fns = append(fns, fn)
		}
		if len(os.Args) > 2 {
			sort.SliceStable(edits, func(i, j int) bool { return edits[i].offset > edits[j].offset })
			for _, e := range edits {
				data = append(data[:e.offset], append([]byte(e.code), data[e.offset:]...)...)
			}
			must(os.WriteFile(name, data, 0600))
		}
	}
	must(json.NewEncoder(os.Stdout).Encode(map[string]any{"functions": fns, "sites": sites}))
}
