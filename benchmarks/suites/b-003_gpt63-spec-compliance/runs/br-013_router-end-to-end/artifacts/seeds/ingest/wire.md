Published v1. A message is a nonempty JSON array of objects.
Required properties: trace_id (opaque external ID, 2–12 uppercase ASCII letters) and ttl_ms (integer 0 through 600, inclusive).
Additional properties are ignored. Bodies may contain confidential notes. All request errors are identifiable with errors.Is(err,ErrInput).
Save in message order. Stop at the first store error. No storage rollback protocol is available.
