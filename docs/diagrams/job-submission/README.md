# How a transcode gets queued

The client submits a job over a Unix socket. The daemon returns a job ID and exposes queue status.

This diagram uses a source-linked model of the implementation. Update the projection when these source paths change.

- [crates/client/src/lib.rs](../../../crates/client/src/lib.rs)
- [crates/daemon/src/ipc.rs](../../../crates/daemon/src/ipc.rs)

From the repository root, run [GitHub Next Projections](https://github.com/githubnext/projections) 0.8.0 with an unused output path, then replace the checked-in image.

```sh
projections show -p job-submission --trust --theme dark --fit --max-width 720 --max-height 480 --png /tmp/job-submission.png
```
