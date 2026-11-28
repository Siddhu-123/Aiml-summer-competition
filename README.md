# AI/ML Summer Competition — Plant Weight from RGB-D Images

> Competition dataset and exploration tools for estimating plant shoot dry weight from RGB and depth images.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white)
![Three.js](https://img.shields.io/badge/Three.js-000000?logo=three.js&logoColor=white)
![Status](https://img.shields.io/badge/status-prototype-yellow)

## At a glance
| | |
|---|---|
| **What** | RGB + depth image dataset of seedlings, with label table and depth-to-3D tooling |
| **Stack** | Python, OpenCV, NumPy, trimesh, Three.js |
| **Status** | Prototype — data and visualisation tools, no model code yet |
| **Run it** | open `index.html` (or run `main.ipynb` to rebuild `model.glb`) |

## Features
- 230 labelled training samples: RGB image, 16-bit depth image, and one row of measurements per plant.
- 76 test samples with the `DryWeightShoot` column left blank for prediction.
- Labels per plant: height, diameter, leaf area, fresh weight, variety and dry weight.
- `main.ipynb` builds a textured 3D mesh (`model.glb`) from a cropped depth + RGB pair using trimesh.
- Depth cleanup before meshing: percentile clipping, normalisation, depth inversion and a directional jump clamp to flatten spikes.
- `index.html` is a browser 3D viewer with live sliders for the clamp settings (no Python needed).
- `view.html` drag-and-drop viewer for any exported `.glb`.
- `depth_check.py` plots an RGB image and prints the raw depth value and millimetres under each click.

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
   ```
   pip install numpy opencv-python trimesh matplotlib
   ```
2. Open `main.ipynb` and point `RGB_PATH` / `DEPTH_PATH` at a pair in `Training/`.
3. Run the mesh cell — it writes `model.glb` to the repo root.
4. Open `index.html` (live depth sliders) or `view.html` (drag-and-drop a `.glb`).

To read depth values without building a mesh, run `python depth_check.py` and click the plot.

## Project structure
```
Aiml-summer-competition/
├── Training/          # 230 RGB + depth pairs, Train.csv labels
├── Test/              # 76 RGB + depth pairs, Test.csv to fill in
├── main.ipynb         # depth -> textured GLB mesh
├── depth_check.py     # click-to-read depth values
├── index.html         # Three.js viewer with clamp controls
├── view.html          # drag-and-drop GLB viewer
└── model.glb          # exported mesh from Depth_55
```

## How it works
The notebook reads a depth PNG and its matching RGB image, crops the plant region, clips the outer 2% of depth values and normalises to 0–1. A row-wise pass caps sudden depth jumps so noisy edges do not become spikes. The result becomes a vertex grid (X, Y from depth, Z), the RGB pixels become vertex colours, and the mesh is exported as GLB.

## Tech stack
- Python 3.10, Jupyter
- NumPy, OpenCV (`cv2`), Matplotlib, tqdm
- trimesh for mesh construction and GLB export
- Three.js 0.160 (OrbitControls, GLTFLoader) for the viewers

## Notes on the data
`Training/Train.csv` columns: `image_id`, `Height`, `Diameter`, `LeafArea`, `FreshWeightShoot`, `Variety`, `DryWeightShoot`. Varieties present: Aphylion, Lugano, Salanova, Satine. Image IDs in `Test.csv` are sparse (for example 17, 47) and match the file names in `Test/DepthImages`.
