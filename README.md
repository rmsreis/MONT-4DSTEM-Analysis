# MONT-Analysis

Code to reproduce the 4D-STEM and low-loss EELS figures of

> N. D. Rosenmann, J. A. Barrett, S. Aman, J. S. Magdalenski, C. D. Malliakas, O. K. Farha,
> R. dos Reis, D. M. Jenkins, N. C. Gianneschi, *Strain Couples Elastic Curvature to Electronic
> Structure in Metal-Organic Nanotube Crystals* (in preparation).

This repository holds code only. The raw and processed data (about 2.5 GB) are on Zenodo:
**DOI: 10.5281/zenodo.XXXXXXX** <!-- TODO: replace with the Zenodo DOI -->

## Contents

| File | What it does |
|---|---|
| `01_CBED_4DSTEM.ipynb` | 4D-STEM: virtual images, Bragg disk detection, strain and rotation maps, automated crystal orientation mapping (ACOM), misorientation and kernel average misorientation (KAM), pole figures |
| `02_EELS.ipynb` | Low-loss EELS: zero-loss alignment, PCA denoising, Fourier-log deconvolution, Kramers-Kronig analysis, plasmon maps, NMF, clustering, correlation with the 4D-STEM maps |
| `environment.yml` | Conda environment with the package versions used |
| `check_data.py`, `data_manifest.txt` | Check that the Zenodo files are in place (sizes, optionally SHA-256) |

## Setup

1. Clone this repository and create the environment:

   ```
   git clone https://github.com/rmsreis/MONT-Analysis.git
   cd MONT-Analysis
   conda env create -f environment.yml
   conda activate mont
   ```

2. Download the Zenodo record and copy its `data/` folder into the repository root, so that the
   layout is:

   ```
   MONT-Analysis/
   ├── 01_CBED_4DSTEM.ipynb
   ├── 02_EELS.ipynb
   └── data/
       ├── raw/          CBED_00{1,2,3}.dm4, EELS_SI_00{1,2}.dm4, ADF_Image_00{1,2}.dm4
       ├── processed/    CBED001/, CBED002/, CBED003/
       └── cif/          100methoxyMONT.cif
   ```

3. Check the files:

   ```
   python check_data.py            # sizes
   python check_data.py --sha256   # sizes and checksums
   ```

## Running

```
jupyter lab
```

Open a notebook and run all cells. Paths are relative to the repository root, and figures are
written to `outputs/<dataset>/`.

- `01_CBED_4DSTEM.ipynb`: set `DATASET` in the first code cell to `CBED001` (highly curved),
  `CBED002` (moderately curved) or `CBED003` (nominally curved). About one minute per dataset.
- `02_EELS.ipynb`: set `EELS_ID` (`001` or `002`) and `CBED_ID` (the 4D-STEM dataset acquired on
  the same region) in the first code cell. A few minutes per run.

The dataset can also be set without editing the notebook, through the environment variables
`MONT_DATASET`, `MONT_EELS_ID` and `MONT_CBED_ID`, for example:

```
MONT_DATASET=CBED002 jupyter nbconvert --to notebook --execute 01_CBED_4DSTEM.ipynb --output 01_CBED002.ipynb
```

## Figures

| Paper figure | Notebook | Dataset | Output file(s) |
|---|---|---|---|
| Fig. 2a–e: vADF, strain e_xx, e_yy, e_xy, rotation ω | `01_CBED_4DSTEM` | CBED001 | `01_virtual_images.png`, `02_strain_maps.png` |
| Fig. 3a–d: IPF maps, KAM, correlation score | `01_CBED_4DSTEM` | CBED001 | `03_acom_maps.png`, `03_acom_ipf_py4dstem_with_legend.png`, `04_misorientation_kam.png` |
| Fig. 3e: pole figures | `01_CBED_4DSTEM` | CBED001 | `05_pole_figures.png` |
| Fig. S23a–e, S24a–e: as Fig. 2 | `01_CBED_4DSTEM` | CBED002, CBED003 | `01_virtual_images.png`, `02_strain_maps.png` |
| Fig. S26, S27: as Fig. 3 | `01_CBED_4DSTEM` | CBED002, CBED003 | `03_*.png`, `04_misorientation_kam.png`, `05_pole_figures.png` |
| Fig. S25: KAM distributions | `01_CBED_4DSTEM` | all three | `04_misorientation_kam.png` (middle panel) |
| Fig. S28: neighbour misorientation | `01_CBED_4DSTEM` | all three | `04_misorientation_kam.png` (right panel) |
| Fig. 4a–c: ADF, plasmon skewness map, skewness vs e_xx by cluster | `02_EELS` | EELS 001 / CBED001 | `05_plasmon_maps.png`, `10_joint_clustering.png`, `12_paper_strain_vs_plasmonics.png` |
| Fig. S36: mean spectrum, PCA denoising | `02_EELS` | EELS 001 | `03b_denoised_mean.png` |
| Fig. S37: Spearman correlation matrix | `02_EELS` | EELS 001 / CBED001 | `09_correlation_matrix.png` |

Not produced by this code: the ROI-averaged CBED patterns of Fig. 2f, S23f and S24f, the NanoIR
data of Fig. 4d, and the X-ray and 3DED structure figures.

## What is recomputed and what is read from `data/processed/`

| Step | Behaviour |
|---|---|
| Mean diffraction pattern, virtual bright field | Recomputed from the raw data and checked against `dp_mean.npy`, `bf.npy` |
| Bragg disk detection | Recomputed from the raw data and checked against `braggdisks.h5` |
| Strain and rotation maps | Read from `strain_*.npy`, `omega_xy.npy`. The two reference lattice vectors were picked by hand on the Bragg vector map and not recorded, so these maps are not recomputed |
| ACOM orientations | Read from `acom_matrices.npy`, `acom_correlation_scores.npy`. Set `RUN_ACOM = True` to redo the template matching (about 4.5 h and 40 GB of RAM per dataset) |
| Misorientation, KAM, pole figures | Recomputed from the orientations |
| All EELS results | Recomputed from the raw spectrum images |
| EELS to 4D-STEM correlation | Uses `strain_exx_corrected.npy`, `omega_xy.npy`, `bf.npy` of the paired 4D-STEM dataset |

## Processing parameters

- Calibration: 0.0245 Å⁻¹ per detector pixel, 2.271657 nm per scan step, 300 kV.
- Hot-pixel filter threshold 0.01. Vacuum probe from the 10 × 8 corner of the scan; Gaussian
  kernel, σ = 5 pixels.
- Bragg disks: `minRelativeIntensity=0.03`, `minAbsoluteIntensity=0.02`, `minPeakSpacing=10`,
  `edgeBoundary=16`, `maxNumPeaks=50`, `subpixel='multicorr'`, `upsample_factor=8`.
- ACOM: room-temperature (295 K) 3DED structure `100methoxyMONT.cif`, `k_max=1.5`, 1° zone-axis
  and in-plane steps, `corr_kernel_size=0.12`, `sigma_excitation_error=0.04`,
  `min_number_peaks=3`, `inversion_symmetry=True`.
- Misorientation angles are the minimum over the two Friedel-equivalent solutions.

Software: Python 3.10, py4DSTEM 0.14.18, HyperSpy 2.3.0, exSpy 0.3.2, NumPy 1.26.4.

## License

Code: MIT (see `LICENSE`). Data: see the license of the Zenodo record.
