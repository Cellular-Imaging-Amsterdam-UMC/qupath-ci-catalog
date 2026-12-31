"""Generate the QuPath catalog and buildless GitHub Pages from this checkout."""

import argparse
import html
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
DATA = json.loads((ROOT / "data/extensions.json").read_text(encoding="utf-8"))
ORGANIZATION = f"https://github.com/{DATA['organization']}"
REPOSITORY = f"{ORGANIZATION}/qupath-ci-catalog"
EXTENSIONS = DATA["extensions"]
EXTENSION_BY_SLUG = {item["slug"]: item for item in EXTENSIONS}
WORKFLOW_STEPS = json.loads((ROOT / "data/workflow-steps.json").read_text(encoding="utf-8"))
PORTS = {
    "IMAGES": ("image-port", "Images"),
    "OBJECTS": ("object-port", "Annotations & detections"),
    "MEASUREMENTS": ("measure-port", "Measurements"),
    "RESULTS": ("result-port", "Results"),
}
PAGES = [("index.html", "Overview"), ("install.html", "Install"), ("extensions.html", "Extensions"),
         ("workflow.html", "Workflow"), ("animations.html", "Animations"), ("measurements.html", "Measurements"), ("training.html", "Training")]
e = html.escape

SCREENS = {
    "drift-correction": ("drift-correction.png", "CI Drift Correction uses a nuclei channel to estimate lateral motion in a ten-frame movie."),
    "trackastra": ("trackastra.png", "CI Trackastra settings for a time series with possible divisions."),
    "workflow": ("workflow.png", "CI Workflow compares nuclei from InstanSeg and Cellpose. Each branch has one Data connection. Use Reload editor beside Open results to refresh the canvas."),
    "hcs-ome-zarr": ("plate-map.png", "The HCS Plate editor showing the plate map and well-selection tools."),
    "tools": ("calibration.png", "CI Tools calibration settings for a workflow."),
    "denoise": ("denoise.png", "CI Denoise settings showing the method and output controls."),
    "deconvolve": ("deconvolve.png", "CI Deconvolve step settings with signal-to-noise and processing options."),
    "spectral-unmixing": ("unmixing.png", "CI Spectral Unmixing settings for selecting a correction method."),
    "dl-segmentation": ("segmentation.png", "CI DL Segmentation with engine tabs and model settings."),
    "pixel-classifier": ("pixel-classifier.png", "The pixel classifier measures new objects and all area annotations at full resolution. Use the menu to change the measurement scope."),
    "object-classifier": ("object-classifier.png", "Applying a saved object classifier inside CI Workflow."),
    "analysis": ("analysis-workspace.png", "CI Analysis showing the Counts by classification example and a table of results."),
    "omero": ("omero-results.png", "Send to OMERO settings for analysis plots, CSV tables and console logs."),
}


def icon(name, size=28):
    if not (DOCS / f"assets/icons/{name}.svg").is_file():
        raise ValueError(f"Missing icon {name}")
    return f'<img class="icon" src="assets/icons/{name}.svg" width="{size}" height="{size}" alt="">'


def figure(file, caption):
    if not (DOCS / "assets/screens" / file).is_file():
        raise ValueError(f"Missing screenshot {file}")
    url = f"assets/screens/{file}"
    return (f'<figure class="screenshot"><a href="{url}" aria-label="Open screenshot. {e(caption)}">'
            f'<img src="{url}" alt="{e(caption)}" loading="lazy" decoding="async"></a>'
            f'<figcaption>{e(caption)}</figcaption></figure>')


def screenshots(*items):
    return '<div class="screenshot-grid">' + "".join(figure(*item) for item in items) + "</div>"


def catalog_copy():
    return (f'<div class="copyline"><code>{REPOSITORY}</code><button type="button" class="copy" '
            f'data-copy="{REPOSITORY}">Copy URL</button></div><p class="copy-status" role="status" aria-live="polite"></p>')


def repo(item):
    return f"{ORGANIZATION}/qupath-ci-{item['slug']}"


def release(item):
    return f"{repo(item)}/releases/tag/{item['tag']}"


def catalog_json():
    catalog = {"name": DATA["name"], "description": DATA["description"], "extensions": []}
    for item in EXTENSIONS:
        slug, tag = item["slug"], item["tag"]
        if not re.fullmatch(r"v\d+\.\d+\.\d+", tag):
            raise ValueError(f"Use a stable release tag for {slug}")
        catalog["extensions"].append({
            "name": item["name"], "description": item["summary"], "author": DATA["author"],
            "homepage": repo(item), "starred": slug == "workflow",
            "releases": [{"name": tag,
                          "main_url": f"{repo(item)}/releases/download/{tag}/qupath-ci-{slug}-{tag[1:]}.jar",
                          "version_range": {"min": DATA["min"]}}],
        })
    return json.dumps(catalog, indent=2, ensure_ascii=False) + "\n"


def shell(filename, title, lead, content):
    measurement_assets = ('<link rel="stylesheet" href="assets/measurements.css">'
                          '<script src="assets/measurements.js" defer></script>') if filename == "measurements.html" else ""
    if filename == "animations.html":
        measurement_assets = ('<link rel="stylesheet" href="assets/animations.css">'
                              '<script src="assets/animations.js" defer></script>')
    navigation = "".join(f'<a href="{path}"' + (' aria-current="page"' if filename == path else '')
                         + f'>{label}</a>' for path, label in PAGES)
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{e(lead)}"><meta name="theme-color" content="#101513">
  <title>{e(title)} | QuPath CI</title>
  <link rel="icon" href="assets/icons/workflow.svg"><link rel="stylesheet" href="assets/site.css">
  <script src="assets/site.js" defer></script>{measurement_assets}
</head>
<body>
  <a class="skip" href="#content">Skip to content</a>
  <header class="top"><div class="wrap top-inner">
    <a class="brand" href="index.html">{icon('workflow',32)}<span>QuPath <b>CI</b></span></a>
    <nav aria-label="Main navigation">{navigation}</nav>
    <a class="repo-link" href="{REPOSITORY}">GitHub</a>
  </div></header>
  <main id="content" class="wrap">{content}</main>
  <footer class="foot"><div class="wrap foot-inner">
    <div><strong>QuPath CI catalog</strong><p>Cellular Imaging Amsterdam UMC</p></div>
    <div><a href="{REPOSITORY}">Source and maintenance</a><a href="catalog.json">Catalog JSON</a>
    <a href="{REPOSITORY}/blob/main/LICENSE">MIT license</a><a href="https://qupath.github.io/">QuPath project</a></div>
  </div></footer>
</body>
</html>
'''


def intro(title, lead):
    return f'<header class="page-intro"><h1>{e(title)}</h1><p>{e(lead)}</p></header>'


def home():
    nodes = [('image', 'Project images', 'Choose fields'), ('waves', 'CI Denoise', 'Prepare images'),
             ('cells', 'CI DL Segmentation', 'Detect cells'), ('ruler', 'Measurements', 'All channels'),
             ('analysis', 'CI Analysis', 'Analyze'), ('report', 'Save Results', 'Export')]
    graph = "".join(f'<li>{icon(glyph,34)}<div><strong>{e(title)}</strong><small>{e(label)}</small></div></li>'
                    for glyph, title, label in nodes)
    cards = "".join(f'<li><a href="extensions.html#{key}"><strong>{e(title)}</strong><span>{e(tip)}</span></a></li>'
                    for key, title, tip in DATA["stages"])
    return f'''<section class="hero"><div class="hero-copy">
      <p class="platform">Extension catalog for QuPath 0.7</p>
      <h1>QuPath CI<br><span>Extensions</span></h1>
      <p class="lead">Use the CI extensions directly in <a href="https://qupath.github.io/">QuPath</a>. Add CI Workflow when you want to automate several steps.</p>
      <div class="primary-actions"><a class="primary" href="install.html">Install the catalog</a>
      <a class="secondary" href="extensions.html">Browse all {len(EXTENSIONS)} extensions</a></div>
      <p class="gallery-entry"><a href="animations.html">▶ &nbsp; Watch animated workflows</a></p>
      {catalog_copy()}
    </div><aside class="graph-panel" aria-labelledby="graph-caption">
      <div class="graph-top"><h2 id="graph-caption">Example workflow</h2><button class="play" type="button" data-play hidden>Trace steps</button></div>
      <ol class="demo-flow">{graph}</ol><p>Trace a path from project images to a saved analysis.</p>
    </aside></section>
    <section class="homepage-section"><div class="section-heading"><h2>From images to comparisons</h2><p>Choose the unit that answers your question.</p></div>
      <div class="primary-actions"><a class="secondary" href="workflow.html#compare-and-measure">Compare masks and frames</a><a class="secondary" href="workflow.html#drift-registration">Correct drift</a><a class="secondary" href="workflow.html#plate-and-track-reports">Review wells and tracks</a><a class="secondary" href="workflow.html#superplots">Plot replicates</a></div>
    </section>
    <section class="homepage-section"><div class="section-heading"><h2>Find the right extension</h2><p>Follow the order of a typical analysis.</p></div><ul class="stage-grid">{cards}</ul></section>
    <section class="homepage-section feature"><div><h2>From the viewer to a workflow</h2><p>Inspect a plate, set a model or train a classifier in its own workspace. When you need to repeat a sequence of steps, open CI Workflow to connect them.</p>
      <div class="primary-actions"><a class="secondary" href="workflow.html#step-reference">Browse all {len(WORKFLOW_STEPS)} workflow steps</a><a class="secondary" href="measurements.html">Explore measurements</a><a class="secondary" href="training.html">Training workspaces</a></div></div>{figure(*SCREENS['workflow'])}</section>
    <section class="panel prose" id="license"><h2>Open-source licenses</h2><p>The catalog and documentation use the <a href="{REPOSITORY}/blob/main/LICENSE">MIT license</a>. Each extension and model retains its published license. <a href="https://qupath.github.io/">QuPath</a> is available under the <a href="https://github.com/qupath/qupath/blob/main/LICENSE">GNU GPL</a>.</p></section>'''


def bullet_list(values, ordered=False):
    tag = "ol" if ordered else "ul"
    return f'<{tag}>' + "".join(f'<li>{e(value)}</li>' for value in values) + f'</{tag}>'


def step_anchor(step):
    return "step-" + step["kind"].lower().replace("_", "-")


def extension_card(item):
    slug = item["slug"]
    preview = figure(*SCREENS[slug]) if slug in SCREENS else ""
    extras = " · ".join(f'<a href="{e(url)}">{e(label)}</a>' for label, url in item["links"])
    actions = f'<a href="{release(item)}">Release {item["tag"]}</a> · <a href="{repo(item)}">Source repository</a> · <a href="{repo(item)}/blob/main/LICENSE">License</a>'
    if extras:
        actions += f' · {extras}'
    step_links = ", ".join(
        f'<a href="workflow.html#{step_anchor(step)}">{e(step["name"])}</a>'
        + (" (development)" if step.get("development") else "")
        for step in WORKFLOW_STEPS if step["extension"] == slug
    )
    return f'''<article class="extension panel" id="{slug}" data-filter-item>
      <div class="ext-head">{icon(item['icon'],40)}<div><h3>{e(item['name'])}</h3><p>{e(item['summary'])}</p></div></div>
      <div class="ext-content"><div class="prose"><p class="menu-path">{e(item['menu'])}</p>
        <h4>How to use it</h4>{bullet_list(item['steps'], True)}
        <details><summary>Requirements and setup</summary>{bullet_list(item['needs'])}</details>
        {('<p class="step-note"><strong>Workflow steps</strong> · ' + step_links + '</p>') if step_links else ''}
        <p class="ext-links">{actions}</p></div>{preview}</div>
    </article>'''


def extensions():
    sections = []
    for key, title, tip in DATA["stages"]:
        cards = "".join(extension_card(item) for item in EXTENSIONS if item["stage"] == key)
        sections.append(f'<section class="guide-section" id="{key}" data-filter-section><div class="section-heading"><h2>{e(title)}</h2><p>{e(tip)}</p></div>{cards}</section>')
    jumps = "".join(f'<a href="#{key}">{e(title)}</a>' for key, title, _ in DATA['stages'])
    return f'''<section class="panel prose" id="menu-help"><h2>Help and checks</h2>
      <p>Use the green grid on the QuPath toolbar to open CI Extensions. Use the example Groovy script and documentation commands in each CI menu. CI Trackastra labels these commands <strong>Example Groovy script…</strong> and <strong>Documentation…</strong>. Review the example in the script editor before running it.</p>
      <p>Use <strong>Validate Python environment</strong> for Python integrations and choose an engine in CI Deep Learning Segmentation. Model checks cover installed files or project classifiers. Run a small prediction to check image compatibility. CI MCP Server checks the optional Python adapter.</p></section>
      <div class="guide-tools"><nav class="jump" aria-label="Extension groups">{jumps}</nav>
      <label class="search" hidden>Filter extensions<input type="search" placeholder="Name, tool or model" autocomplete="off"></label>
      <p class="filter-empty" hidden role="status">No extensions match that search.</p></div>{''.join(sections)}'''


def ports(values, development=()):
    if not values:
        return '<span class="no-ports">None</span>'
    parts = []
    data = [v for v in values if v != "RESULTS"]
    if data:
        types = " · ".join(e(PORTS[v][1]) + (" (development)" if v in development else "") for v in data)
        parts.append(f'<span class="port data-port">Data</span><small class="data-types">{types}</small>')
    if "RESULTS" in values:
        parts.append('<span class="port result-port">Results</span>')
    return "".join(parts)


def workflow_step(step):
    slug = step["extension"]
    provider = "" if slug == "workflow" else (
        f'<a href="extensions.html#{slug}">{e(EXTENSION_BY_SLUG[slug]["name"])}</a>')
    development = '<span class="step-development">Development</span>' if step.get("development") else ""
    return f'''<article class="panel step-card" id="{step_anchor(step)}" data-filter-item>
      <header class="step-header">{icon(step["icon"], 34)}<div>
        <h4>{e(step["name"])}</h4>
        {f'<div class="step-provider">{provider}{development}</div>' if provider or development else ""}
      </div></header>
      <p>{e(step["description"])}</p>
      <p class="step-note"><strong>Using this step</strong> · {e(step["usage"])}</p>
      <dl class="step-ports">
        <div><dt>Inputs</dt><dd>{ports(step["inputs"])}</dd></div>
        <div><dt>Outputs</dt><dd>{ports(step["outputs"], step.get("development_outputs", []))}</dd></div>
      </dl>
    </article>'''


def workflow_step_groups():
    groups = []
    for group_id, heading in (("built-in", "Built-in CI Workflow steps"),
                              ("extension-steps", "Steps supplied by other extensions")):
        cards = "".join(workflow_step(step) for step in WORKFLOW_STEPS
                        if (step["extension"] == "workflow") == (group_id == "built-in"))
        groups.append(
            f'<section class="step-group" id="{group_id}" data-filter-section>'
            f'<h3>{heading}</h3><div class="step-grid">{cards}</div></section>'
        )
    return "".join(groups)


def measurement_cards():
    groups = json.loads((ROOT / "data/measurements.json").read_text(encoding="utf-8"))
    sections, options, anchors = [], [], set()
    for group in groups:
        key, title, step = group["id"], group["title"], group["step"]
        if key in anchors or step not in {item["kind"] for item in WORKFLOW_STEPS}:
            raise ValueError(f"Check the measurement group {key} and its workflow step")
        anchors.add(key)
        options.append(f'<option value="{key}">{e(title)}</option>')
        link = "workflow.html#" + step_anchor({"kind": step})
        rows = "".join(f'<div class="measure-row" data-metric><dt>{e(label)}<small>{e(unit)}</small></dt>'
                       f'<dd>{e(description)}</dd></div>' for label, unit, description in group["rows"])
        sections.append(f'<section class="measure-group" id="{key}" data-group="{key}">'
                        f'<header>{icon(group["icon"], 32)}<h3>{e(title)}</h3>'
                        f'<a href="{link}">{e(group["source"])} ↗</a></header>'
                        f'<p>{e(group["tip"])}</p><dl>{rows}</dl></section>')
    return "".join(options), "".join(sections)


def file_content(name):
    content = (ROOT / f"content/{name}.html").read_text(encoding="utf-8")
    content = content.replace("{{COPY_CATALOG}}", catalog_copy())
    if name == "measurements":
        options, sections = measurement_cards()
        content = content.replace("{{MEASUREMENT_OPTIONS}}", options).replace("{{MEASUREMENT_CARDS}}", sections)
    content = content.replace("{{TRAINING_PAIR}}", screenshots(
        ("dl-training-expanded.png", "Deep Learning Segmentation Training with its full controls."),
        ("dl-training-compact.png", "The Deep Learning Segmentation toolbar after collapsing the training editor.")))
    content = content.replace("{{PIXEL_TRAINING_PAIR}}", screenshots(
        ("pixel-training-expanded.png", "Pixel Classifier with the training editor visible."),
        ("pixel-training-compact.png", "Pixel Classifier in compact view with Live Prediction in the header.")))
    if name == "install":
        catalog_screen = figure("extension-manager.png", "The CI catalog in QuPath’s Extension Manager. Use the green install button beside an extension.")
        content = content.replace('<section class="panel prose" id="python">',
                                  f'<div class="catalog-screen">{catalog_screen}</div>' +
                                  '<section class="panel prose" id="python">')
    if name == "workflow":
        content = content.replace("{{METADATA_DIRECT}}", screenshots(
            ("metadata-batch.png", "Direct inputs. Compare the two images and check the highlighted fallback values."),
            ("metadata-image.png", "Direct inputs. Review the selected image and its per-channel values.")))
        content = content.replace("{{METADATA_PAIR}}", screenshots(
            ("metadata-source.png", "Source preview for one selected image before CI Denoise. Both channels have recorded wavelengths and pinhole sizes."),
            ("metadata-sources.png", "Two workflow source images with different XY spacing. Expand a row to compare the values.")))
        content = content.replace("{{WORKFLOW_STEP_GROUPS}}", workflow_step_groups())
        content = content.replace("{{IMAGE_GROUPS_PAIR}}", screenshots(
            ("image-groups.png", "Workflow images shows Control and Treated groups and the automatic save notice above both deletion options."),
            ("analysis-groups.png", "Interactive Analysis compares two image groups and two classifications with a box plot.")))
        content = content.replace("{{WORKFLOW_SCREENSHOTS}}", screenshots(
            ("image-quality.png", "Image Quality Check uses a full tiled scan when Quick sample is clear. Save step stores the saturation limit and failure action."),
            ("image-preparation.png", "Image Preparation shows channel order, Z projection and crop settings. Use Save step to keep your choices."),
            ("analysis.png", "CI Analysis step settings show the routed inputs and Python script."),
            ("save-results.png", "Save Results lets you select files and PDF contents independently."),
            ("export.png", "Export can write images, label masks and measurements.")))
    if "{{REPLAY_ROWS}}" in content:
        rows = (f'<tr><td><a href="#{step_anchor(step)}">{e(step["name"])}</a></td><td>{e(step["replay"])}</td></tr>'
                for step in WORKFLOW_STEPS)
        content = content.replace("{{REPLAY_ROWS}}", "".join(rows))
    if "{{" in content:
        raise ValueError(f"Unresolved placeholder in {name}")
    return content


def animations():
    import hashlib
    demos = json.loads((ROOT / "data/animations.json").read_text(encoding="utf-8"))
    by_slug = {d["slug"]: d for d in demos}
    if len(by_slug) != len(demos):
        raise ValueError("Duplicate animation")
    for d in demos:
        slug = d["slug"]
        if not re.fullmatch(r"[a-z0-9-]+", slug):
            raise ValueError("Invalid animation slug")
        video = DOCS / "replays" / (slug + ".html")
        if not video.with_suffix(".jpg").is_file() or video.stat().st_size != d["size"]:
            raise ValueError(f"Check the poster and file size for {slug}")
        if hashlib.sha256(video.read_bytes()).hexdigest() != d["sha256"]:
            raise ValueError(f"Verify the reviewed animation for {slug}")
    for path in (DOCS / "replays").iterdir():
        if path.stem not in by_slug or path.suffix not in (".html", ".jpg"):
            raise ValueError("Unlisted replay asset " + path.name)

    def card(d, featured=False):
        slug = d["slug"]
        title = e(d["title"])
        duration = f'{d["seconds"] // 60}:{d["seconds"] % 60:02}'
        url = f'replays/{slug}.html'
        heading = "h2" if featured else "h3"
        label = "Featured · " if featured else ""
        load = "eager" if featured else "lazy"
        code = slug.replace("demo-", "").replace("groups-", "G").replace("jump-plate", "HCS")
        return f'''<article class="replay-card{' spotlight' if featured else ''}" data-kind="{e(d['category'])}" data-id="{slug}">
          <a class="replay-link" href="{url}#play" aria-label="Play {title}">
            <div class="poster"><img src="replays/{slug}.jpg" alt="" loading="{load}" decoding="async">
              <span class="replay-play" aria-hidden="true"><svg viewBox="0 0 24 24"><path fill="currentColor" d="M6 3.8 20 12 6 20.2Z"/></svg></span>
              <span class="replay-time">{duration}</span>
            </div>
            <div class="replay-copy">
              <span class="replay-meta">{label}{e(d['category'])} &nbsp; / &nbsp; {code}</span>
              <{heading}>{title}</{heading}>
              <p>{e(d["description"])}</p>
              <span class="replay-facts">{d["steps"]} steps &nbsp; · &nbsp; {d["scenes"]} scenes</span>
            </div>
          </a>
          <a class="replay-download" download href="{url}" aria-label="Download {title} as HTML">{d["size"]/1_000_000:.1f} MB ↓</a>
        </article>'''

    kinds = ["All", "Tracking", "Tissue", "Time series", "Restoration", "Groups", "Plate"]
    filters = "".join(f'<button type="button" data-choice="{kind}" aria-pressed="{str(kind=="All").lower()}">{kind}</button>' for kind in kinds)
    order = ["replicates", "demo-12b", "demo-08b", "jump-fields", "demo-12", "jump-plate", "demo-16", "demo-17"]
    cards = "".join(card(by_slug[s], s=="replicates") for s in order + [s for s in by_slug if s not in order])
    return f'''<section class="replay-gallery" aria-label="Animated workflows">
      <div class="replay-tools" hidden><div class="replay-filters" role="group" aria-label="Filter by topic">{filters}</div>
        <input type="search" placeholder="Search demos…" aria-label="Search animations" id="replay-search"></div>
      <div class="replay-summary"><span id="replay-count" role="status">{len(demos)} workflows</span>
        <span>Choose a card to play · Use ↓ to save a single HTML file</span></div>
      <div class="replay-grid">{cards}</div>
      <p class="no-replays" hidden>No matches. Clear the search or choose another topic.</p>
      <dialog id="replay-view" aria-labelledby="replay-current">
        <div class="replay-bar"><strong id="replay-current"></strong>
          <a target="_blank" rel="noopener" id="replay-tab">Open in new tab ↗</a>
          <button type="button" id="replay-close" aria-label="Close presentation">✕</button>
        </div><div id="replay-host"></div>
      </dialog>
      <section class="panel prose"><h2>About the demonstrations</h2>
        <p>Select Images in a group demonstration or Plate in a plate demonstration to switch the example. Recorded analyses keep their original scope. Select Inputs to inspect a branch, or Explore to change the displayed metric. Use <strong>About this run</strong> in the player for image credits and the processing notes. Playback never runs the original scripts.</p>
        <p>The two plate examples use different selections from BR00116991 in the <a href="https://broadinstitute.github.io/cellpainting-gallery/complete_datasets.html">JUMP Pilot dataset</a> (Broad Institute, Cell Painting Gallery, CC0). One shows 30 wells. The other shows six wells with three fields each. Use Field to switch between recordings and Plate to return. The area threshold is illustrative. The five group examples compare pairs of compounds with DMSO.</p>
        <p>The microscopy images and their derived previews retain their individual terms. See the credits in each file for the source and licence. To make your own, follow the <a href="workflow.html#animated-export">animated export guide</a>.</p>
      </section>
      </section>'''


def output_files():
    yield ROOT / "catalog.json", catalog_json()
    yield DOCS / "catalog.json", catalog_json()
    yield DOCS / "index.html", shell("index.html", "QuPath CI Extensions", DATA["description"], home())
    yield DOCS / "animations.html", shell("animations.html", "Animated workflows",
        "Play microscopy workflows in your browser.", intro("Animated workflows", "Follow a microscopy image from the first processing step to the final measurements. Pause, inspect a frame or jump to a result.") + animations())
    descriptions = {
        "install": ("Install the catalog", "Set up the extensions and the Python, model or OMERO dependencies your analysis needs."),
        "extensions": ("Extension guide", f"Explore all {len(EXTENSIONS)} CI extensions, their requirements and workflow steps."),
        "workflow": ("Workflow steps", f"Browse all {len(WORKFLOW_STEPS)} workflow steps and check their inputs, outputs and required extensions."),
        "measurements": ("Measurement guide", "Trace a number from the pixels in an image to a QuPath table, a plot or a report."),
        "training": ("Training workspaces", "Prepare labels, validate saved models and make room for annotation with compact training views."),
    }
    for name, (title, lead) in descriptions.items():
        filename = f"{name}.html"
        body = extensions() if name == "extensions" else file_content(name)
        yield DOCS / filename, shell(filename, title, lead, intro(title, lead) + body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Report generated files that are missing or out of date.")
    args = parser.parse_args()
    slugs = [item["slug"] for item in EXTENSIONS]
    if len(set(slugs)) != len(slugs):
        raise SystemExit("Duplicate extension in the catalog")
    stage_ids = {row[0] for row in DATA["stages"]}
    if any(item["stage"] not in stage_ids for item in EXTENSIONS):
        raise SystemExit("Extension has an unknown workflow stage")
    step_kinds = [step["kind"] for step in WORKFLOW_STEPS]
    guide = (ROOT / "content/measurements.html").read_text(encoding="utf-8")
    for step in WORKFLOW_STEPS:
        if f'workflow.html#{step_anchor(step)}"' not in guide:
            raise SystemExit(f"Add {step['name']} to the measurement guide, including what it reads or changes.")
    if len(set(step_kinds)) != len(step_kinds):
        raise SystemExit("Duplicate workflow step")
    for step in WORKFLOW_STEPS:
        if step["extension"] not in EXTENSION_BY_SLUG:
            raise SystemExit(f"Unknown extension for {step['kind']}")
        if any(port not in PORTS for port in step["inputs"] + step["outputs"]):
            raise SystemExit(f"Unknown port for {step['kind']}")
        if not set(step.get("development_outputs", [])).issubset(step["outputs"]):
            raise SystemExit(f"Development port is missing from outputs for {step['kind']}")
    stale = []
    for path, content in output_files():
        if path.suffix == ".html":
            for asset in re.findall(r'(?:src|href)="(assets/screens/[^"]+)"', content):
                if not (DOCS / asset).is_file():
                    raise SystemExit(f"{path.name} references a missing screenshot: {asset}")
        content = "\n".join(line.rstrip() for line in content.splitlines()) + "\n"
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.write_text(content, encoding="utf-8", newline="\n")
    if stale:
        raise SystemExit("Run python tools/build.py to regenerate " + ", ".join(stale))
    print(f"{'Checked' if args.check else 'Built'} {len(EXTENSIONS)} extensions, "
          f"{len(WORKFLOW_STEPS)} workflow steps and {len(PAGES)} Pages documents")


if __name__ == "__main__":
    main()
