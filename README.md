# drift-fork-rehearsal

A rehearsal target for drift's external delivery path, owned by `drift-labs` so
that the fork is genuinely cross-account: `drift-labs` (upstream) forked to
`princeanozie25-web` (the operator's account).

This exists to satisfy standing rule D-004 — an argv that mutates something
outside the drift repository is unproven until it has run for real once. The two
commands it proves are `gh repo fork` and `gh repo sync`, which a same-owner
rehearsal cannot reach: GitHub refuses to let one account own both a parent and a
fork.

`triage.py` calls the Anthropic SDK with a model identifier the provider has
published a retirement date for. That retirement is real, taken from drift's own
change store, not fabricated.

## Running

```
python triage.py < messages.txt
```
