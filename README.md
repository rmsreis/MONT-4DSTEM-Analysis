# MONT-4DSTEM-Analysis

Notebooks that reproduce the 4D-STEM and low-loss EELS figures of

> N. D. Rosenmann, J. A. Barrett, S. Aman, J. S. Magdalenski, C. D. Malliakas, O. K. Farha,
> R. dos Reis, D. M. Jenkins, N. C. Gianneschi, *Strain Couples Elastic Curvature to Electronic
> Structure in Metal-Organic Nanotube Crystals*, submitted to *Nature Chemistry*.

The repository holds code only. The raw and processed data (about 2.5 GB) are on Zenodo:
[10.5281/zenodo.24843511](https://doi.org/10.5281/zenodo.24843511)

## Contents

| File | Paper figures |
| --- | --- |
| `01_CBED_4DSTEM.ipynb` | Fig. 2, Fig. 3, Fig. S23–S28 |
| `02_EELS.ipynb` | Fig. 4a–c, Fig. S36, Fig. S37, and the cluster statistics quoted in the main text |
| `environment.yml` | Conda environment with the package versions used |

## Setup

```bash
git clone https://github.com/rmsreis/MONT-4DSTEM-Analysis.git
cd MONT-4DSTEM-Analysis
conda env create -f environment.yml
conda activate mont
```

Zenodo does not keep folders, so download the record into a separate folder, build the `data/`
folder there, and then move (or symlink) it into the repository root:

```bash
# in the folder with the downloaded Zenodo files
mkdir -p data/raw data/cif
mv CBED_00?.dm4 EELS_SI_00?.dm4 ADF_Image_00?.dm4 data/raw/
mv 100methoxyMONT.cif data/cif/
unzip processed.zip    # creates data/processed/CBED001, CBED002, CBED003
```

`outputs.zip` holds reference copies of the figures and is not needed to run the notebooks.
`ADF_Image_001.dm4` and `ADF_Image_002.dm4` are identical copies of one ADF image; the
notebooks do not read them.

```text
MONT-4DSTEM-Analysis/
├── 01_CBED_4DSTEM.ipynb
├── 02_EELS.ipynb
└── data/
    ├── raw/          CBED_00{1,2,3}.dm4, EELS_SI_00{1,2}.dm4, ADF_Image_00{1,2}.dm4
    ├── processed/    CBED001/, CBED002/, CBED003/
    └── cif/          100methoxyMONT.cif
```

## Running

Start `jupyter lab`, open a notebook and run all cells. Paths are relative to the repository
root. Figures are written to `outputs/<dataset>/`.

- `01_CBED_4DSTEM.ipynb`: set `DATASET` in the first code cell to `CBED001` (highly curved),
  `CBED002` (moderately curved) or `CBED003` (nominally curved). One run takes about a minute.
- `02_EELS.ipynb`: the defaults (`EELS_ID = '001'`, `CBED_ID = 'CBED001'`) give the paper
  figures. One run takes a few minutes. Only EELS_SI_001 with CBED001 is used in the paper.
  `strain_exx_corrected.npy` exists only for CBED001 (all NaN for CBED002 and CBED003), so the
  correlation and clustering sections fail with any other `CBED_ID`.

The same settings can be passed as environment variables (`MONT_DATASET`, `MONT_EELS_ID`,
`MONT_CBED_ID`), which allows running without opening Jupyter:

```bash
for d in CBED001 CBED002 CBED003; do
  MONT_DATASET=$d jupyter nbconvert --to notebook --execute 01_CBED_4DSTEM.ipynb --output 01_$d.ipynb
done
jupyter nbconvert --to notebook --execute 02_EELS.ipynb --output 02_EELS_001.ipynb
```

## Figures

| Paper figure | Notebook, dataset | Output file |
| --- | --- | --- |
| Fig. 2a: vADF | `01`, CBED001 | `01_virtual_images.png`, right panel |
| Fig. 2b–e: strain e_xx, e_yy, e_xy; rotation ω_xy (see note below) | `01`, CBED001 | `02_strain_maps.png` (top panel is the vBF) |
| Fig. 3a–d: IPF maps, KAM, correlation score | `01`, CBED001 | `03_acom_maps.png`, `03_acom_ipf_py4dstem_with_legend.png`, `04_misorientation_kam.png` |
| Fig. 3e: pole figures | `01`, CBED001 | `05_pole_figures.png` |
| Fig. S23a–e, S24a–e: as Fig. 2a–e (see note below) | `01`, CBED002 and CBED003 | as Fig. 2 |
| Fig. S26, S27: as Fig. 3 | `01`, CBED002 and CBED003 | as Fig. 3 |
| Fig. S25: KAM distributions | `01`, all three | `04_misorientation_kam.png`, middle panel |
| Fig. S28: neighbour misorientation, all positions and score ≥ median | `01`, all three | `04_misorientation_kam.png`, right panel (the <20° detail panels are not produced) |
| Fig. 4a: ADF image of the EELS acquisition region (normalised EELS spectrum intensity) | `02`, EELS 001 | `01_data_overview.png`, middle panel |
| Fig. 4b: plasmon skewness map | `02`, EELS 001 | `05_plasmon_maps.png`, right panel |
| Fig. 4c: skewness vs e_xx by cluster | `02`, EELS 001 with CBED001 | `12_paper_strain_vs_plasmonics.png`, right panel (inset: left panel) |
| Fig. S36: mean spectrum before and after PCA | `02`, EELS 001 | `03b_denoised_mean.png` |
| Fig. S37: Spearman correlation matrix | `02`, EELS 001 with CBED001 | `09_correlation_matrix.png` |

Notes on the strain panels: `02_strain_maps.png` plots the deposited `strain_*.npy` and
`omega_xy.npy` on a ±10 % scale, without the reference-offset (δe) correction applied to
Fig. 2b–d (±2 % scale in the paper).

Not produced here: the ROI-averaged CBED patterns of Fig. 2f, S23f and S24f; the δe correction
of Fig. 2b–d; the curvature radii and curvatures quoted in the main text (circle fits to the vADF
images); the misorientation medians without symmetry reduction (124°, 128°, 122°); the
template-match residual maps; the NanoIR spectra of Fig. 4d; and the X-ray and 3DED structure
figures. `02_EELS.ipynb` leaves out the Kramers-Kronig step (dielectric function; the ε₂
maximum at 20–22 eV quoted in the main text), NMF and an exploratory UMAP embedding. None of
them produces a paper figure. The EELS notebook deposited on Zenodo includes them. The
free-electron plasmon estimates in the SI (20.9 and 22.3 eV) are not computed in either
notebook.

## What is recomputed and what is read from `data/processed/`

| Step | Behaviour |
| --- | --- |
| Mean diffraction pattern, virtual bright field | Recomputed from the raw data and checked against `dp_mean.npy` and `bf.npy` |
| Bragg disk detection | Recomputed from the raw data and checked against `braggdisks.h5` |
| Strain and rotation maps | Read from `strain_*.npy` and `omega_xy.npy`. The two reference lattice vectors were picked by hand on the Bragg vector map and not recorded, so these maps are not recomputed |
| ACOM orientations | Read from `acom_matrices.npy` and `acom_correlation_scores.npy`. Set `RUN_ACOM = True` to redo the template matching (about 4.5 h and 40 GB of RAM per dataset) |
| Misorientation, KAM, pole figures | Recomputed from the orientations |
| EELS | Recomputed from the raw spectrum image |
| EELS to 4D-STEM correlation | Uses `strain_exx_corrected.npy`, `omega_xy.npy` and `bf.npy` of CBED001. `strain_exx_corrected.npy` comes from a separate StrainMap fit that was not recorded; it is not `strain_exx.npy` minus a constant |

## Processing parameters

### 4D-STEM

- Calibration: 0.0245 Å⁻¹ per detector pixel; step size 166.6 Å (167.4 Å for CBED003),
  from the DigiScan calibration in the .dm4 files; 300 kV.
- Hot-pixel filter threshold 0.01. Vacuum probe from the 10 × 8 corner of the scan; Gaussian
  kernel, σ = 5 pixels.
- Bragg disks: `minRelativeIntensity=0.03`, `minAbsoluteIntensity=0.02`, `minPeakSpacing=10`,
  `edgeBoundary=16`, `maxNumPeaks=50`, `subpixel='multicorr'`, `upsample_factor=8`.
- ACOM: room-temperature (295 K) 3DED structure `100methoxyMONT.cif`, `k_max=1.5`, 1° zone-axis
  and in-plane steps, `corr_kernel_size=0.12`, `sigma_excitation_error=0.04`,
  `min_number_peaks=3`, `inversion_symmetry=True`. Misorientation angles are the minimum over
  the two Friedel-equivalent solutions.

### EELS

- Sub-pixel ZLP alignment; PCA (SVD) denoising with 10 components; Fourier-log deconvolution
  over −5 to 60 eV with a mirrored ZLP reference.
- Plasmon descriptors from the single-scattering distribution in the 5–50 eV window after
  Savitzky-Golay smoothing (window 5, order 2).
- Mask for the correlation analysis: |e_xx| < 0.15 and 4D-STEM virtual image above its 15th
  percentile. k-means with 4 clusters (`random_state=42`) on standardised e_xx, ω_xy, skewness,
  plasmon energy and integrated intensity.

Software: Python 3.10, py4DSTEM 0.14.18, HyperSpy 2.3.0, exSpy 0.3.2, NumPy 1.26.4.

## License

Code: MIT (see `LICENSE`). Data: CC BY 4.0 (Zenodo record).
