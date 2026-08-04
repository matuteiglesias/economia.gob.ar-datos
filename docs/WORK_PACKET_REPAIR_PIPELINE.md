# Work packet — restore bounded dataset acquisition

## Objective

Make one small upstream dump pass reproducible and make the scheduled workflow call the same canonical commands.

## In scope

- choose one working directory convention;
- align workflow paths with `scripts/`;
- align configuration paths;
- add a dry-run or small-source verification path;
- emit a manifest containing URL, retrieval time, size, checksum and output paths;
- prevent large downloads from being committed accidentally;
- remove the `push` trigger if it creates recursive or unnecessary executions;
- document permissions required for a workflow commit.

## Out of scope

- redesigning the full data portal;
- mirroring every official dump;
- introducing a database or orchestration platform;
- publishing the legacy `gh-pages` demo as a production surface.

## Acceptance

```bash
python scripts/verify_repository.py
```

passes, and a manually dispatched workflow:

1. completes against one bounded source;
2. records a manifest;
3. either creates one intentional data commit or reports no source change;
4. fails loudly without pushing partial output when a source or transform fails.

## Publication decision

After the pipeline is healthy, either:

- delete or retire the legacy `gh-pages` branch; or
- replace it with a generated status page that shows the latest successful manifest.

Do not maintain the current hard-coded demonstration as a public data product.
