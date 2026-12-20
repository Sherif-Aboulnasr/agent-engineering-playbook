# Work allocation

Start by writing the acceptance test in plain language. Then list which tasks can proceed without reading each other's unfinished work.

For a new export, one person can inspect the current format while another inventories tests. Both can read the same checkout. Once editing begins, give the serializer to one writer and the download screen to another. Agree on the shape of the returned data first. A shared dependency or database change needs a named integrator.

## Capacity

Workers and native builds consume different resources. Four agents reading files may fit where two simultaneous builds will fail. Estimate the memory, CPU, disk, GPU and exclusive resources for each command. Check free capacity before dispatch.

| Job | Constraint | Route |
| --- | --- | --- |
| Native tests | Apple SDK and one simulator | Compatible Mac worker |
| Static checks | Small memory budget | Any compatible CPU worker |
| GPU rendering | Device memory, approved assets | Compatible graphics worker |
| Signing or restricted records | Local credentials or private data | Authorized local machine only |

Use reviewed input lists. Stage source once, update only changed files, and verify the revision at the worker. Submit once and retain the job ID. If a job times out, inspect its state before retrying. Keep long-running work under the same concurrency limit until the actual process exits.

## When a worker stops

Record the last completed unit and its input revision. Keep an output only if its inputs and acceptance criteria are unchanged. Retry a transient failure once. Return a missing entitlement, new cost or irreversible action to the owner. Preserve a failed patch for review. Never kill a process merely because its name matches.
