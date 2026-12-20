---
name: plan
description: Break an approved change into independently verifiable work with explicit dependencies.
disable-model-invocation: true
---

# Plan a change

Use the owner's latest request as the source of scope. Label every item approved, proposed or blocked. Never promote an idea based on a previous session's notes alone.

1. Find the current behavior in code or a running example. Record the exact revision and a short reproduction.
2. Write one sentence for the changed behavior and one for the behavior to preserve. Convert both to checks with observable outcomes.
3. Draw the dependency order. Give each writer an exclusive set of files and name the integration owner. Keep one small change inline. Reserve shared ports, devices and output directories before concurrent execution.
4. List approvals that only the owner can give, including spending, deployment and destructive data changes. Continue planning independent items.
5. Return a task list with owner, input revision, dependencies, allowed files, evidence, cost ceiling and stop condition. Flag uncertain assumptions. Do not edit project files or launch work during planning.

Example task — Writer A owns bookmark storage, tests exact duplicates and distinct URLs, and stops before modifying the import path. Writer B waits for the storage interface before adding the screen.
