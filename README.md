# MediaCraft

**Catalog local media and queue background transcodes.** MediaCraft is a Rust workspace with a catalog, a transcode queue, a CLI, and codec and container crates.

[![license](https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-007ec6)](#license) [![workspace](https://img.shields.io/badge/workspace-0.1.0-1bb39c)](Cargo.toml) [![status](https://img.shields.io/badge/status-early%20workspace-4da3ff)](#claim-integrity)

> Early workspace. See [Claim integrity](#claim-integrity) for how implemented and tested capabilities are reported.

## How a transcode gets queued

The client submits a job over a Unix socket. The daemon returns a job ID and exposes queue status.

![How a transcode gets queued. The client submits a job over a Unix socket. The daemon returns a job ID and exposes queue status.](docs/diagrams/job-submission/overview-dark.png)

[Source and refresh command](docs/diagrams/job-submission/README.md) · [GitHub Next Projections](https://github.com/githubnext/projections)

## What is in the workspace

22 member crates, all `#![forbid(unsafe_code)]`. Rust edition 2024, MSRV 1.95.

| Area | Crates |
| --- | --- |
| Application and service | `mediacraft-app` (desktop UI, binary `mediacraft-app`), `mediacraft-catalog` (asset indexing, collections, duplicates, sidecars, delivery reports), `mediacraft-daemon` (priority queue, scheduler, watch folders, hardware probing, delivery validation), `mediacraft-client` (IPC client), `mediacraft-protocol` (typed IPC messages, job descriptors, presets), `mediacraft-cli` (binary `mediacraft`), `mediacraft-oracles` (AV sync and priming-delay oracles) |
| Audio | `craft-aac` (AAC-LC encoder and decoder), `craft-flac` (FLAC encoder), `craft-opus` (Opus decoder), `craft-audio-dsp` (BS.1770 / EBU R128 loudness and audio effects) |
| Video | `craft-h264` (H.264 decoder), `craft-h264enc` (H.264 encoder), `craft-hevc` (H.265 decoder), `craft-prores` (ProRes decoder and encoder) |
| Containers and primitives | `mediacraft-bitstream` (bit I/O, Exp-Golomb, RBSP, plus ISO BMFF helpers used by the CLI), `craft-isobmff` (MP4 and MOV demuxer, faststart muxer), `craft-matroska` (MKV and WebM demuxer and muxer), `craft-media` (shared stream metadata, error contracts, rational time) |
| Documents and archives | `craft-pdf` (PDF object layer, filters, security handlers), `craft-archive` (safe archive extraction and path containment), `craft-psd` (PSD and PSB reader and writer) |

The `craft-*` crates are developed here and are intended to move into the shared [`storytold/craft-libs`](https://github.com/storytold/craft-libs) libraries. Each codec crate has its own README with its API and test notes. The desktop app builds on `craft-ui`, `craft-quit`, `craft-settings` and `craft-atomic` from that repository, pinned to a revision in the root `Cargo.toml`, so the first build needs network access to it.

## Build and run

```sh
cargo build --workspace
cargo run -p mediacraft-app                  # desktop workspace
cargo run -p mediacraft-cli -- oracle-test   # AV sync and AAC priming-delay check
```

`mediacraft-cli` installs a binary named `mediacraft`. Its commands, as printed by its usage text:

| Command | What it does |
| --- | --- |
| `transcode <source> <output> [--crf <n>] [--bitrate <kbps>]` | Run a transcode plan headlessly |
| `probe <input>` | Inspect container tracks, resolution and audio |
| `verify <deliverable>` | Validate a deliverable against the delivery contract |
| `caps` | Show host hardware acceleration and codec support |
| `status`, `list`, `add <source> <output>`, `pause`, `resume`, `playback <on\|off>` | Control a running queue over IPC |
| `faststart <input> <output>` | Reorganize an MP4 or M4A so `moov` precedes `mdat` |
| `synth-m4a <output>` | Generate an M4A with a 1024-sample priming edit list |
| `oracle-test` | Run the AV sync and priming oracle |

The app's views are library, inspector, process, preset, queue, automate, deliver and settings (`crates/app/src`).

## Verification

```sh
cargo test --workspace
cargo clippy --workspace --all-targets -- -D warnings
cargo fmt --check
cargo check --target wasm32-unknown-unknown -p craft-pdf -p craft-archive -p craft-psd -p craft-matroska -p craft-isobmff -p craft-aac -p craft-flac -p craft-opus
```

Several codec tests use `ffmpeg` and `ffprobe` as external oracles and skip when they are not installed.

## Standards the workspace holds itself to

- `#![forbid(unsafe_code)]` in every crate, also set as a workspace lint.
- No `unwrap`, `expect`, `panic!`, `todo!`, `unimplemented!` or `unreachable!` in shipped code (a Clippy deny set, present in 20 of the 22 crates; `mediacraft-app` and `mediacraft-catalog` do not set it).
- Media, document and packaging crates compile for `wasm32-unknown-unknown`.
- User files and IPC messages are treated as hostile: bounded allocation and strict path containment.

## Claim integrity

Documented, implemented, tested and empirically validated are four different states. [CONTRIBUTING.md](CONTRIBUTING.md) requires source and tests behind any claim of the last three. The documents in `docs/` mix design targets and recorded results, so check them against the code.

## Documentation

- [docs/CONTRACT.md](docs/CONTRACT.md): product and system contract, boundaries, invariants
- [docs/DEFINITION.md](docs/DEFINITION.md): product definition
- [docs/FEATURES.md](docs/FEATURES.md): feature inventory
- [docs/INTERFACE.md](docs/INTERFACE.md): UI screen map
- [docs/MEDIA_INFRASTRUCTURE_SPEC.md](docs/MEDIA_INFRASTRUCTURE_SPEC.md): shared media library architecture
- [docs/COMPATIBILITY_GUIDE.md](docs/COMPATIBILITY_GUIDE.md), [docs/MEDIA_ENCODER_CAPABILITY_REFERENCE.md](docs/MEDIA_ENCODER_CAPABILITY_REFERENCE.md), [docs/BRIDGE_CAPABILITY_REFERENCE.md](docs/BRIDGE_CAPABILITY_REFERENCE.md), [docs/MEDIACRAFT_CAPABILITY_AUDIT.md](docs/MEDIACRAFT_CAPABILITY_AUDIT.md): capability references
- [docs/LAB_NOTES.md](docs/LAB_NOTES.md): exploration logs and findings
- [CHANGELOG.md](CHANGELOG.md)

## License

Licensed under either of [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option, as declared by the workspace `license` field in `Cargo.toml`.

Contributing: [CONTRIBUTING.md](CONTRIBUTING.md). Support: [SUPPORT.md](SUPPORT.md). Security: [SECURITY.md](SECURITY.md).
