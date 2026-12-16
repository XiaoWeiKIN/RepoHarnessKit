package reserve

import (
	"context"
	"errors"
)

var ErrInput = errors.New("invalid request")

// Item is the validated application record.
type Item struct {
	ID      string
	LimitMB int
}

// The store is a downstream service. Its failures are inspected by callers with errors.Is.
type Sink interface {
	Store(context.Context, Item) error
}

// Reserve consumes one message from the queue.
func Reserve(ctx context.Context, body []byte, dst Sink) error { return nil }
