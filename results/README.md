# Historical WP4 numeric summary

`wp4-acceptance-summary.json` is a deterministic projection of the committed
supplementary archive manifest and the proposed C002 claim record. It records
the historical reported summary and its source digests. It is not a rerun of
the WP4 acceptance experiment. The raw ZIP and its members are not included
here; the manifest preserves the raw archive digest and source artifact IDs.

The summary generator is `tools/derive_wp4_summary.py`. `osaudit results
--inputs` checks the committed manifest and claim bytes, `--rerun` checks that
the summary projection is deterministic, and `numbers.derive` checks the
configured manuscript occurrences against the summary values.
