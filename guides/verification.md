# Verification

Before implementation, ask an independent reviewer to make each requirement observable. Include what must keep working and at least one boundary case. Run the check against the unchanged snapshot. A missing dependency, failed login or crashed test is an environment issue until proven otherwise.

When the builder finishes, repeat the same check against the proposed revision. Review the diff for changes to tests, fixtures, permissions and unrelated files. Add a regression case for any confirmed issue. Record a remaining risk as an explicit limit on the verdict.

## Visual changes

1. Capture the same screen before and after with comparable data, viewport and theme. Wait for loading to settle.
2. Walk the primary action and a recovery path. Inspect empty, busy, error and populated states. Check keyboard navigation, zoom, narrow screens and reduced motion.
3. Compare the whole composition, then inspect localized crops for clipping and legibility. Verify that a marketing image represents what actually ships.
4. State exactly which devices and states were observed. A still image cannot establish animation timing. A simulated response cannot establish production delivery.

Store only redacted captures. Report severe findings first, with the shortest reproduction that lets someone else verify the problem.
