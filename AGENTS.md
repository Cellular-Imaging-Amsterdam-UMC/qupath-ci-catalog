# Repository guidance

For every new or updated QuPath CI extension, including CI Workflow, and every new or changed workflow step, update the Extension Manager catalog and the English GitHub Pages guides in the same change. Maintain extension versions and setup in `data/extensions.json`, step descriptions and ports in `data/workflow-steps.json`, and the usage, prerequisites and training guides in `content/`.

Verify each installable JAR against its upstream release and confirm its minimum compatible QuPath version. Label source-only features as development features in the guides. Run `python tools/build.py` and `python tools/build.py --check` before committing. Publish the generated `docs/` directory with the related GitHub changes and verify the live Pages. Use screenshots from the actual UI with synthetic or authorized demonstration data.

When measurement behavior changes, update the English guide in `content/measurements.html` and the searchable definitions in `data/measurements.json` alongside the affected step. Verify column names, masks, channels, calibration, units, sampling, missing values and formulas against the corresponding release.
