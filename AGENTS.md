# Repository guidance

Keep the QuPath Extension Manager catalog and the English documentation in sync with released CI extensions. Edit `data/extensions.json` and the guides in `content/`. `tools/build.py` produces the root catalog and `docs/`; regenerate them and run `python tools/build.py --check` before committing.

Verify each catalog JAR against its upstream release and confirm its minimum compatible QuPath version. Update extension usage, prerequisites, training controls and workflow ports when they change. Publish the static `docs/` directory through GitHub Pages. Use only suitable screenshots from the actual UI with synthetic or authorized demonstration data.
