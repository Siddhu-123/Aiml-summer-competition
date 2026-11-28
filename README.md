<a id="readme-top"></a>

<div align="center">

<h1>AI/ML Summer Competition — Plant Weight from RGB-D Images</h1>

<p><b>Competition dataset and exploration tools for estimating plant shoot dry weight from RGB and depth images.</b><br/>
230 labelled training samples, 76 withheld test samples, and a depth-to-3D toolchain that ends in a textured GLB mesh.</p>

<p>
  <a href="#features">Features</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#how-it-works">How it works</a>
</p>

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white) ![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white) ![Three.js](https://img.shields.io/badge/Three.js-000000?logo=three.js&logoColor=white) ![Status](https://img.shields.io/badge/status-prototype-yellow)

</div>

<p align="center"><img src="docs/screenshots/3d-viewer.png" alt="Browser 3D viewer of the plant mesh with clamp controls" width="900" /></p>

## Highlights

- **230 labelled training samples.** Each has an RGB image, a 16-bit depth image and one row of measurements per plant.
- **76 test samples.** The `DryWeightShoot` column is left blank for prediction.
- **Depth to textured mesh.** `main.ipynb` builds `model.glb` from a cropped depth and RGB pair using trimesh.
- **Noise control before meshing.** Percentile clipping, normalisation, depth inversion and a directional jump clamp flatten spikes.
- **Browser-only tuning.** `index.html` exposes the clamp settings as live sliders, with no Python needed.

## Features

- **Labelled training set.** 230 samples: RGB image, 16-bit depth image and one row of measurements per plant.
- **Withheld test split.** 76 samples with the `DryWeightShoot` column blank for prediction.
- **Per-plant labels.** Height, diameter, leaf area, fresh weight, variety and dry weight.
- **Mesh export.** `main.ipynb` builds a textured 3D mesh (`model.glb`) from a cropped depth + RGB pair using trimesh.
- **Depth cleanup.** Percentile clipping, normalisation, depth inversion and a directional jump clamp to flatten spikes.
- **Live 3D viewer.** `index.html` is a browser 3D viewer with sliders for the clamp settings (no Python needed).
- **GLB drag-and-drop.** `view.html` opens any exported `.glb`.
- **Depth probe.** `depth_check.py` plots an RGB image and prints the raw depth value and millimetres under each click.

## How it works

```mermaid
flowchart LR
  A["RGB and 16-bit depth pair"] --> B["Crop and percentile clip"]
  B --> C["Normalise and invert depth"]
  C --> D["Jump clamp removes spikes"]
  D --> E["Vertex grid with RGB colours"]
  E --> F["GLB export by trimesh"]
  F --> G["Three.js browser viewers"]
```

The notebook reads a depth PNG and its matching RGB image, crops the plant region, clips the outer 2% of depth values and normalises to 0–1. A row-wise pass caps sudden depth jumps so noisy edges do not become spikes. The result becomes a vertex grid (X, Y from depth, Z), the RGB pixels become vertex colours, and the mesh is exported as GLB. `index.html` rebuilds the same view in the browser with live sliders for the clamp settings, so no Python is needed to explore them.

## Progress

| Area / Feature | Status | Notes |
|---|---|---|
| Training dataset (RGB + depth + labels) | ✅ Done | 230 samples, 4 varieties |
| Test split | ✅ Done | 76 samples, labels withheld |
| Depth inspection script | ✅ Done | `depth_check.py` |
| Depth-to-mesh export to GLB | ✅ Done | `main.ipynb`, writes `model.glb` |
| Browser viewers for depth and GLB | ✅ Done | `index.html`, `view.html` |
| Dry weight prediction model | 🚧 In progress | No training or submission code in the repo yet |

## Quick start

Prerequisites: Python 3.10, a browser with WebGL.

1. Install the libraries used by the notebook:

   ```sh
   pip install numpy opencv-python trimesh matplotlib
   ```

2. Open `main.ipynb` and point `RGB_PATH` / `DEPTH_PATH` at a pair in `Training/`.
3. Run the mesh cell — it writes `model.glb` to the repo root.
4. Open `index.html` (live depth sliders) or `view.html` (drag-and-drop a `.glb`).

To read depth values without building a mesh, run the probe and click the plot:

```sh
python depth_check.py
```

## Project structure

<details>
<summary><b>Project structure</b></summary>

```text
Aiml-summer-competition/
├── Training/          # 230 RGB + depth pairs, Train.csv labels
├── Test/              # 76 RGB + depth pairs, Test.csv to fill in
├── main.ipynb         # depth -> textured GLB mesh
├── depth_check.py     # click-to-read depth values
├── index.html         # Three.js viewer with clamp controls
├── view.html          # drag-and-drop GLB viewer
└── model.glb          # exported mesh from Depth_55
```

</details>

## Tech stack

| Layer | Technology |
|---|---|
| Language | Python 3.10, Jupyter |
| Image work | NumPy, OpenCV (`cv2`), Matplotlib, tqdm |
| Meshing | trimesh for mesh construction and GLB export |
| Viewer | Three.js 0.160 (OrbitControls, GLTFLoader) |

## Notes on the data

`Training/Train.csv` columns: `image_id`, `Height`, `Diameter`, `LeafArea`, `FreshWeightShoot`, `Variety`, `DryWeightShoot`. Varieties present: Aphylion, Lugano, Salanova, Satine. Image IDs in `Test.csv` are sparse (for example 17, 47) and match the file names in `Test/DepthImages`.

<p align="right"><a href="#readme-top">Back to top ↑</a></p>
