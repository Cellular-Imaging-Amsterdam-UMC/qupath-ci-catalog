# QuPath CI catalog

Install and learn the microscopy extensions from Cellular Imaging Amsterdam UMC. The catalog starts at **QuPath 0.7.0** and points directly to released JARs.
Use the extension tools directly in QuPath. Install CI Workflow when you want to automate several steps.

[English documentation and screenshots](https://cellular-imaging-amsterdam-umc.github.io/qupath-ci-catalog/) · [Measurement guide](https://cellular-imaging-amsterdam-umc.github.io/qupath-ci-catalog/measurements.html) · [Catalog JSON](catalog.json)

## Install in QuPath

1. Open **Extensions → Manage extensions → Manage extension catalogs**.
2. Paste the URL below and choose **Add**.
3. Use the green install button beside each extension. Start with **CI Workflow** if you want to assemble a workflow, then add the extensions that supply its steps. Restart QuPath if prompted.

```text
https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-catalog
```

Install the extra software and model files only for the extensions and methods you intend to use. The [installation guide](https://cellular-imaging-amsterdam-umc.github.io/qupath-ci-catalog/install.html) gives the per-tool setup and screenshots.

### Incucyte time series

Install **CI HCS 0.1.16** or later. Choose the `.icarch` file from **Plates → Open Incucyte**. Add **CI Workflow 0.1.10** or later to use the original time points and plate map in a graph. [Incucyte installation guide](https://cellular-imaging-amsterdam-umc.github.io/qupath-ci-catalog/install.html#incucyte)

Use **CI Confluence** to measure cell coverage and review curves by well and time point. For a graph, use **CI Workflow 0.1.11** or later. Use **CI Analysis 0.5.7** or later to consume the field and well tables from Results. [Confluence workflow guide](https://cellular-imaging-amsterdam-umc.github.io/qupath-ci-catalog/workflow.html#confluence)

### Interactive Analysis

Install **CI Analysis 0.5.8** or later for the Interactive Analysis window. Install **CI Workflow 0.1.12** or later to add the plotting step to a graph. [Interactive Analysis setup](https://cellular-imaging-amsterdam-umc.github.io/qupath-ci-catalog/install.html#interactive-analysis)

### Python, R and models

- **CI Analysis** uses Python for `.py` or Rscript for `.R` files. In **Settings**, use **Test Python** or **Test R**. Python examples need NumPy, pandas and Matplotlib. Optional combined PDFs also need `reportlab==4.4.10` and `resvg_py==0.5.0` in Python. [CI Analysis setup](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-analysis#install) · [R installation guide](https://cellular-imaging-amsterdam-umc.github.io/qupath-ci-catalog/install.html#r)
- **CI DL Segmentation** uses a Python environment for each Python backend. Use **Advanced settings** to select the executable. Install the packages for the chosen engine and a compatible PyTorch build. Select local weights or register them in **Model Manager**. StarDist-QP also needs the official StarDist extension and a compatible QuPath model. [Segmentation setup](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-dl-segmentation#install) · [Offline model caches](https://github.com/Cellular-Imaging-Amsterdam-UMC/cisegmentation/blob/main/docs/models.md)
- **CI Deconvolve** requires Python 3.12, PyTorch and `ci-deconvolve`. Set **Edit → Preferences → CI Deconvolve → Python executable**, then validate the environment from the extension menu. [Deconvolution setup](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-deconvolve#requirements)
- **CI Denoise** includes Noise2Noise-FMD weights. FluoResFM requires CUDA, Transformers and separate restoration and text-model files. Use `tools/fetch_fluoresfm.py` from that extension and point the model chooser at the resulting directory. [FluoResFM setup](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-denoise#fluoresfm-setup)
- **CI MCP Server** uses Python's standard library for the local client adapter. The current setup command is available in **Local MCP** or **AI Help**. [MCP setup](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-mcp-server)

### Official OMERO and Ice

Install **QuPath OMERO extension** from the official QuPath catalog and select **Install optional dependencies** for OMERO.java and Ice. The verified combination is OMERO extension **0.2.6** with **OMERO.java 5.6.17 and Ice 3.6**. Sign in through **Extensions → OMERO → Browse server…**. Install **CI HCS** and **CI OMERO** to browse remote plates. Use **CI OMERO 0.1.3** with **CI Workflow 0.1.11** or later to send plots, tables or console logs from CI Analysis to a plate or dataset. [Official OMERO documentation](https://qupath.readthedocs.io/en/stable/docs/advanced/omero.html) · [OMERO.java download](https://github.com/ome/openmicroscopy/releases/download/v5.6.17/OMERO.java-5.6.17-ice36.zip)

### Complete Windows installation

The public Standalone Full repository documents setup with QuPath 0.7.1 and includes a copyable prompt for Codex or Claude Code. Its bundled CI Analysis and CI Workflow builds include Interactive Analysis. [Standalone Full repository](https://github.com/Cellular-Imaging-Amsterdam-UMC/QuPath7-StandAlone-Full) · [AI installation prompt](https://github.com/Cellular-Imaging-Amsterdam-UMC/QuPath7-StandAlone-Full/blob/main/INSTALL_WITH_AI.md)

## Extension repositories

| Stage | Repositories |
| --- | --- |
| Plan and automate | [CI Workflow](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-workflow) |
| Open and inspect | [CI HCS](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-hcs-ome-zarr) · [CI Tools](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-tools) |
| Prepare images | [CI Denoise](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-denoise) · [CI Deconvolve](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-deconvolve) · [CI Spectral Unmixing](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-spectral-unmixing) |
| Segment and classify | [CI DL Segmentation](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-dl-segmentation) · [CI Pixel Classifier](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-pixel-classifier) · [CI Object Classifier](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-object-classifier) |
| Analyze and deliver | [CI Confluence](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-confluence) · [CI Analysis](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-analysis) · [CI OMERO](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-omero) |
| Connect local AI | [CI MCP Server](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-mcp-server) |

The [workflow step reference](https://cellular-imaging-amsterdam-umc.github.io/qupath-ci-catalog/workflow.html#step-reference) lists the inputs, outputs and required extension for every step, including built-in steps and extension-provided steps. [Training guide](https://cellular-imaging-amsterdam-umc.github.io/qupath-ci-catalog/training.html) shows the native training workspaces and compact controls.

## Maintain the catalog and Pages

Update [`data/extensions.json`](data/extensions.json) for extension releases and usage. Update [`data/workflow-steps.json`](data/workflow-steps.json) when CI Workflow adds, changes or removes a step. Edit [`content/`](content/) for the setup, workflow and training guides. Screenshots in `docs/assets/screens` are CI UI captures using demonstration settings and synthetic fixtures. The existing CI step icons come from [CI Workflow](https://github.com/Cellular-Imaging-Amsterdam-UMC/qupath-ci-workflow/blob/main/web/step-icons.json) under the MIT license.

```powershell
python tools/build.py
python tools/build.py --check
```

Commit the source changes, generated `catalog.json` and generated Pages files. GitHub Pages serves `docs/` from `main`.

## License

The catalog and documentation use [MIT](LICENSE). Each extension and model retains its published license. [QuPath project](https://qupath.github.io/) · [QuPath GPL license](https://github.com/qupath/qupath/blob/main/LICENSE)

## Animation gallery

The gallery uses reviewed self-contained HTML exports and posters in `docs/replays/`. The allowlist in `data/animations.json` records the public demos, file sizes and checksums. Check source credits, redistribution terms, table excerpts and exported metadata before adding a file. Keep private plate data out of Pages. Add the poster and replay together, then run the site checks. Use `#play` for direct playback and omit it to open paused.
