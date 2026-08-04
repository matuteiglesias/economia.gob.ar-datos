# Pipeline and publication status

**Audited:** 2026-08-04  
**Classification:** configured, but structurally broken and not freshness-authoritative.

## Data freshness

No successful automated dataset publication after the 2025 setup was evidenced in repository history. The presence of scripts and a weekly schedule does not establish a current snapshot.

The official upstream dump service may publish newer files than this repository. A repository push date is not a data cutoff.

## Automation status

`.github/workflows/update-dataset.yml` is configured to run weekly and on pushes to `main`, but it currently calls:

```text
python 01_get_links.py
python 02_download.py
...
```

Those files do not exist at the repository root. The implementations live under `scripts/`.

The workflow also copies to `config/sources.json`, while the checked-in configuration lives under `scripts/config/`. The scripts themselves use relative paths that depend on the working directory. Consequently the workflow is **not expected to complete successfully as currently written**.

## Publication status

A `gh-pages` branch exists, but its committed `index.html` is a demonstration page with three hard-coded 2023 points. It is not a live view of the acquisition pipeline and must not be presented as current economic data.

External HTTP reachability was not independently verified in this audit.

## Failure behavior

Until the repair work packet is completed:

- do not call the repository automatically updated;
- do not treat `data/` as the latest official dump;
- do not advertise the GitHub Pages branch as a data product;
- run the local structural check before attempting a workflow dispatch.

```bash
python scripts/verify_repository.py
```

The verification is expected to exit non-zero while the workflow/configuration mismatch remains.
