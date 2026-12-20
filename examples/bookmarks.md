# Worked example · Duplicate bookmarks

This is a fictional exercise. All results below are illustrative.

**Request.** Keep the first bookmark when a user saves the same URL twice. Preserve its title. Do not change import behavior.

**Decision.** Compare exact strings for this change. Treat trailing-slash normalization as an unapproved idea.

**Acceptance.** Save `https://example.org/a` as “First”, then again as “Second”. Expect one record titled “First”. Save `https://example.org/b` and expect two records. Import a fixture with two identical rows and compare it with the previous import result.

**Assignment.** A validator owns the acceptance fixture. A writer changes only the in-memory save operation. A reviewer examines the resulting diff and reruns the fixture. No database migration or account access is needed.

**Baseline.** The duplicate case produces two records. The distinct case and importer pass. The duplicate check now distinguishes the old and requested behavior.

**Interruption.** The writer finishes and the runner stops before testing import. Retain the diff and fixture. Resume from the same revision and check import before reporting success. If the writer changes the patch again, rerun the affected checks.

**Handoff.** The duplicate and distinct cases pass in memory. The import check is pending. Keep release blocked until the baseline fixture matches. Cross-device writes remain outside scope.
