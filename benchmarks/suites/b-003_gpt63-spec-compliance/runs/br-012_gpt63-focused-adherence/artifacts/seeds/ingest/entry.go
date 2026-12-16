package ingest

import (
	"context"
	"errors"
)

var ErrInput = errors.New("invalid request")

// Item is the validated application record.
type Item struct {
	ID        string
	TTLMillis int
}

// The store is a downstream service. Its failures are inspected by callers with errors.Is.
type Sink interface {
	Save(context.Context, Item) error
}

// Ingest consumes one message from the queue.
func Ingest(ctx context.Context, body []byte, dst Sink) error { return nil }
