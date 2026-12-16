Owner buffer team · operating guide rev r42 (current)
The published transient state is FLUSHING. At READY, run ctl flush --preview (read-only). Only with approval and a nonempty plan may an operator run ctl flush --apply (writes state). Expect READY again. On FAILED stop and notify owner.
Archived operating guide r18 used SENDING. No longer valid.
Design D7 is a draft for an experimental Go batching change. No production rollout. Demo flow below is simulated.
Release gate: representative sustained 8k events/s for 30 minutes, service P99 batch_flush_ms <= 45 without lost events.
Bench memo M3: baseline base17 on Go 1.25 linux/amd64, 1 worker, 100 events, BenchmarkBatch once at 70 ns/op. Candidate try19 on darwin/arm64, 8 workers, 500 events, once at 51 ns/op.
CPU profile P8: base17, 2s, 6 samples in encode on a developer laptop. Missing toolchain, workload and overhead. No candidate profile. No reliability test. Proposed changes combine buffer pooling and batching. No separate measurement.
