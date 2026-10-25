<h1 align="center">XFreq-GS</h1>

<h3 align="center">Cross-Frequency Wireless Radiation Field Reconstruction<br>with 3D Gaussian Splatting</h3>

<p align="center">
  Sheng Wang<sup>1</sup>, Hengtao He<sup>1</sup>, Chaozheng Wen<sup>2</sup>, Jingwen Tong<sup>3</sup>,<br>
  Xinyu Li<sup>1</sup>, Xiao Li<sup>1</sup>, Jun Zhang<sup>2</sup>, Shi Jin<sup>1</sup>
</p>

<p align="center">
  <sup>1</sup>Southeast University &nbsp; <sup>2</sup>The Hong Kong University of Science and Technology<br>
  <sup>3</sup>Shenzhen University
</p>

<p align="center">
  <a href="#news"><img src="https://img.shields.io/badge/IEEE_GLOBECOM_2026-Accepted-00629B" alt="Accepted at IEEE GLOBECOM 2026"></a>
  <a href="https://arxiv.org/abs/2605.11432"><img src="https://img.shields.io/badge/arXiv-2605.11432-b31b1b" alt="arXiv:2605.11432"></a>
</p>

<p align="center">
  <a href="https://arxiv.org/abs/2605.11432">Paper</a> &nbsp;|&nbsp;
  <a href="https://arxiv.org/pdf/2605.11432">PDF</a> &nbsp;|&nbsp;
  <a href="#environment">Getting Started</a> &nbsp;|&nbsp;
  <a href="dataset/README.md">Dataset</a> &nbsp;|&nbsp;
  <a href="#citation">Citation</a>
</p>

## News

- **Our paper has been accepted at IEEE GLOBECOM 2026!**

## Overview

XFreq-GS reconstructs wireless radiation fields across carrier frequencies and predicts receiver-side power angular spectrum (PAS) maps. It combines shared 3D Gaussian geometry with RF attributes conditioned on transmitter position and frequency, then renders the field with Adaptive Orthographic Splatting (AOS).

- **Shared geometry:** one Gaussian scene supports multiple carrier frequencies.
- **Frequency-adaptive RF modeling:** the RF response adapts to the target transmitter position and carrier frequency.
- **Angular spectrum synthesis:** AOS projects the RF Gaussians onto the receiver's azimuth-elevation grid.

This repository provides the public-release training, inference, rendering, and CUDA extension sources for the paper.

## Repository Scope

- Included: `train.py`, `inference.py`, `arguments/`, `scene/`, `gaussian_renderer/`, `utils/`, `submodules/`
- Included: `dataset/` for dataset construction and quick verification
- Not included: real datasets, checkpoints, logs, build outputs, IDE metadata, internal planning files

## Environment

Clone the repository, create the conda environment, and install the CUDA extensions:

```bash
git clone https://github.com/KINGAZ1019/XFreq-GS.git
cd XFreq-GS

conda env create -f environment.yml
conda activate xfreqgs

pip install -e ./submodules/simple-knn
pip install -e ./submodules/complex-gaussian-tracer
```

## Dataset Layout

We provide a dataset construction workflow and a small reference dataset for quick verification. See the [dataset documentation](dataset/README.md) for generation instructions and data conventions.

Please place the generated dataset, or the provided small verification dataset, under:

```text
dataset/<dataset_name>/
```

The current loader expects at least:

```text
dataset/<dataset_name>/
|- spectrum/
|- tx_pos.csv
|- gateway_info.yml
\- freq.txt
```

Optional user-provided split files can be passed through `--train_index_path` and `--test_index_path`.

Derived artifacts such as generated split indices and initialized `points3D.ply` are written under:

```text
logs/<dataset_name>/<exp_name>/dataset_artifacts/
```

This avoids modifying the raw dataset directory.

## Training

To verify the pipeline with the included reference dataset:

```bash
python train.py --dataset scene01
```

Basic training:

```bash
python train.py --dataset <dataset_name>
```

Training outputs are stored under:

```text
logs/<dataset_name>/<exp_name>/
```

Examples with common parameters:

Use a custom experiment name:

```bash
python train.py --dataset <dataset_name> --exp_name xfreqgs
```

Use custom dataset and log roots:

```bash
python train.py \
  --dataset <dataset_name> \
  --input_data_folder /path/to/datasets \
  --log_base_folder /path/to/logs
```

Train with explicit split files:

```bash
python train.py \
  --dataset <dataset_name> \
  --train_index_path splits/train_index.txt \
  --test_index_path splits/test_index.txt
```

Regenerate the initialization point cloud and change the initialization mode:

```bash
python train.py \
  --dataset <dataset_name> \
  --gene_init_point \
  --point_init_mode random \
  --voxel_size_scale 1.2
```

Resume training from a checkpoint:

```bash
python train.py \
  --dataset <dataset_name> \
  --exp_name xfreqgs_baseline \
  --iterations 30000 \
  --start_checkpoint logs/<dataset_name>/xfreqgs_baseline/chkpnt30000.pth
```

Useful parameters:

- `--dataset`: dataset name under `dataset/` or under `--input_data_folder`
- `--exp_name`: experiment name and output subdirectory
- `--input_data_folder`: dataset root directory
- `--log_base_folder`: output root directory
- `--iterations`: total number of training iterations
- `--start_checkpoint`: checkpoint path for resuming training
- `--train_index_path`: custom training split file
- `--test_index_path`: custom test split file
- `--point_init_mode`: point initialization mode, currently `cube` or `random`
- `--voxel_size_scale`: scale factor for initialization voxel size
- `--data_device`: runtime device such as `cuda:0`

## Inference

```bash
python inference.py --dataset <dataset_name> --exp_name <exp_name>
```

If `--start_checkpoint` is not provided, inference first looks for `chkpnt<iterations>.pth`, then falls back to the numerically latest checkpoint in the experiment directory.


## Citation

If you find XFreq-GS useful in your research, please cite our paper:

```bibtex
@misc{wang2026xfreqgs,
  title         = {{XFreq-GS}: Cross-Frequency Wireless Radiation Field Reconstruction with {3D} Gaussian Splatting},
  author        = {Sheng Wang and Hengtao He and Chaozheng Wen and Jingwen Tong and Xinyu Li and Xiao Li and Jun Zhang and Shi Jin},
  year          = {2026},
  eprint        = {2605.11432},
  archivePrefix = {arXiv},
  primaryClass  = {eess.SP},
  url           = {https://arxiv.org/abs/2605.11432},
  note          = {Accepted at IEEE GLOBECOM 2026}
}
```

## Acknowledgments

This codebase is adapted from GSRF ([nesl/GSRF](https://github.com/nesl/GSRF)).

It also builds upon 3D Gaussian Splatting (3DGS) by the GraphDECO research group at Inria ([graphdeco-inria/gaussian-splatting](https://github.com/graphdeco-inria/gaussian-splatting)).
