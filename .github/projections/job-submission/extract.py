"""Describe the source paths that support the README diagram."""

from projections import result

entities = [
    {
        "id": "client",
        "kind": "interface",
        "label": "MediaCraft client",
        "evidence": [
            {
                "kind": "file",
                "source": "crates/client/src/lib.rs"
            }
        ]
    },
    {
        "id": "socket",
        "kind": "transport",
        "label": "Unix socket",
        "evidence": [
            {
                "kind": "file",
                "source": "crates/daemon/src/ipc.rs"
            }
        ]
    },
    {
        "id": "daemon",
        "kind": "service",
        "label": "Daemon request handler",
        "evidence": [
            {
                "kind": "file",
                "source": "crates/daemon/src/ipc.rs"
            }
        ]
    },
    {
        "id": "queue",
        "kind": "state",
        "label": "Job queue",
        "evidence": [
            {
                "kind": "file",
                "source": "crates/daemon/src/ipc.rs"
            }
        ]
    }
]

relationships = [
    {
        "id": "client-socket",
        "kind": "submits",
        "from": "client",
        "to": "socket"
    },
    {
        "id": "socket-daemon",
        "kind": "delivers",
        "from": "socket",
        "to": "daemon"
    },
    {
        "id": "daemon-queue",
        "kind": "enqueues",
        "from": "daemon",
        "to": "queue"
    }
]

result(schema="dag/v0", entities=entities, relationships=relationships)
