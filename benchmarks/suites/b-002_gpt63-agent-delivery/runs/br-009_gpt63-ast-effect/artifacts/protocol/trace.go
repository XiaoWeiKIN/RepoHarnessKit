package metricsql

var rhPaths map[int][]int
var rhHits map[int]int
var rhStack []int

func rhEnter(i int) func() {
	if rhPaths == nil {
		return func() {}
	}
	rhStack = append(rhStack, i)
	if _, ok := rhPaths[i]; !ok {
		rhPaths[i] = append([]int(nil), rhStack...)
	}
	return func() { rhStack = rhStack[:len(rhStack)-1] }
}
func rhHit(k int) {
	if rhHits != nil {
		rhHits[k]++
	}
}
