# Bug Severity Prediction Using Source Code Metrics and Deep Learning

[![DOI](https://zenodo.org/badge/680951811.svg)](https://zenodo.org/badge/latestdoi/680951811)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![PyTorch](https://img.shields.io/badge/PyTorch-1.11.0-red.svg)](https://pytorch.org/)
[![arXiv](https://img.shields.io/badge/arXiv-2309.03044-b31b1b.svg)](https://arxiv.org/abs/2309.03044)

> **Award-Winning Artifact:** This repository earned all three ACM badges: **Available**, **Reviewed**, and **Reproducible** 🏆

## 📋 Table of Contents
- [Overview](#overview)
- [Publications](#publications)
- [Key Features](#key-features)
- [Repository Structure](#repository-structure)
- [Installation](#installation)
  - [Prerequisites](#prerequisites)
  - [Quick Setup](#quick-setup)
- [Quick Start](#quick-start)
- [Reproducibility Guide](#reproducibility-guide)
  - [RQ1: Source Code Metrics Models](#rq1-source-code-metrics-models)
  - [RQ2: CodeBERT Models](#rq2-codebert-models)
  - [RQ3: Hybrid Models](#rq3-hybrid-models)
- [Data Gathering (Advanced)](#data-gathering-advanced)
- [Troubleshooting](#troubleshooting)
- [Citation](#citation)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This repository contains the complete implementation and datasets for predicting bug severity in software systems using a combination of traditional source code metrics and deep learning approaches. Our work demonstrates how CodeBERT-based models, especially when enhanced with source code metrics, can effectively predict bug severity levels.

**Research Questions:**
- **RQ1:** How effective are traditional source code metrics for bug severity prediction?
- **RQ2:** Can CodeBERT models outperform traditional approaches?
- **RQ3:** Does integrating source code metrics with CodeBERT improve prediction accuracy?

## 📚 Publications

- **Preprint:** [arXiv:2309.03044](https://arxiv.org/abs/2309.03044)
- **Published:** [IEEE Xplore](https://ieeexplore.ieee.org/document/10301266)
- **Conference:** ISSRE 2023 (International Symposium on Software Reliability Engineering)

## ✨ Key Features

- 🔍 **Comprehensive Dataset:** Combines Defects4J and Bugs.jar datasets with severity annotations
- 🤖 **Multiple Models:** Classic ML models, CodeBERT, and novel hybrid approaches (ConcatInline, ConcatCLS)
- 📊 **Rich Metrics:** Halstead, McCabe, SLOC, readability metrics, and more
- 🔄 **Fully Reproducible:** All scripts, data, and configurations included
- 📈 **Complete Pipeline:** From data gathering to model evaluation

## 📁 Repository Structure

```
ISSRE2023-BugSeverityPrediction/
│
├── experiments/              # Main experimental code
│   ├── data/                # Full dataset and preprocessing
│   ├── dataset/             # Sample data for quick start
│   ├── models/              # Model implementations
│   │   ├── code_metrics/    # Classic ML models (RQ1)
│   │   └── code_representation/  # Deep learning models (RQ2, RQ3)
│   └── util/                # Utilities and constants
│
├── data_gathering/          # Data collection pipeline (optional)
│   ├── issue_scraper/       # Issue tracking data extraction
│   ├── MetricsExtractor/    # Java-based metric extraction
│   └── bugs-dot-jar/        # Bugs.jar dataset
│
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🚀 Installation

### Prerequisites

- **Operating System:** Linux (Ubuntu 20.04+), macOS (Ventura 13.5+), or Windows with WSL
- **Python:** 3.8 or higher
- **GPU:** Recommended (CUDA-compatible) for faster training; CPU works but slower
- **RAM:** Minimum 8GB, 16GB+ recommended
- **Disk Space:** ~5GB for datasets and model checkpoints

### Quick Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Whoisasimm/ISSRE2023-BugSeverityPrediction.git
   cd ISSRE2023-BugSeverityPrediction
   ```

2. **Create virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

   **For GPU support (CUDA 11.3):**
   ```bash
   pip install torch==1.11.0+cu113 torchvision==0.12.0+cu113 -f https://download.pytorch.org/whl/torch_stable.html
   ```

4. **Set PYTHONPATH**
   ```bash
   export PYTHONPATH=$PYTHONPATH:$(pwd)/experiments
   ```
   
   On Windows (PowerShell):
   ```powershell
   $env:PYTHONPATH="$env:PYTHONPATH;$(pwd)\experiments"
   ```

## ⚡ Quick Start

This guide uses a small sample dataset (~50 rows) to validate the setup quickly.

### Test Classic ML Models (RQ1)

```bash
cd experiments/models/code_metrics
bash train_test.sh
```

Results will appear in `experiments/models/code_metrics/log/log-code_metrics.txt`

### Test CodeBERT Model (RQ2)

```bash
cd experiments/models/code_representation/codebert
# Edit train.sh and set: model_arch="CodeBERT"
bash train.sh
bash inference.sh
```

Results will appear in `experiments/models/code_representation/codebert/log/`

### Test Hybrid Models (RQ3)

```bash
cd experiments/models/code_representation/codebert
# Edit train.sh and set: model_arch="ConcatInline" or model_arch="ConcatCLS"
bash train.sh
bash inference.sh
```

## 🔬 Reproducibility Guide

To reproduce the full paper results, follow these steps:

### Data Preprocessing

```bash
cd experiments/data
bash preprocessing.sh
```

This generates 6 files (train/val/test splits in both `.csv` and `.jsonl` formats). Copy them to the `experiments/dataset/` folder:

```bash
cp *.csv *.jsonl ../dataset/
```

### RQ1: Source Code Metrics Models

**Objective:** Evaluate traditional ML models using source code metrics.

**Models:** Decision Tree, Random Forest, AdaBoost, XGBoost, SVM, KNN, MLP, Naive Bayes

```bash
cd experiments/models/code_metrics
bash train_test.sh
```

**Expected Output:** Classification reports with precision, recall, F1-score in `log/log-code_metrics.txt`

### RQ2: CodeBERT Models

**Objective:** Evaluate transformer-based code understanding for severity prediction.

```bash
cd experiments/models/code_representation/codebert
```

1. Edit `train.sh` and set `model_arch="CodeBERT"`
2. Train the model:
   ```bash
   bash train.sh
   ```
3. Evaluate on test set:
   ```bash
   bash inference.sh
   ```

**Expected Output:** Training logs and test metrics in `log/log-CodeBERT.bin.txt`

### RQ3: Hybrid Models

**Objective:** Combine CodeBERT with source code metrics for improved accuracy.

**ConcatInline Model** (concatenates metrics with token embeddings):
```bash
cd experiments/models/code_representation/codebert
# Edit train.sh: model_arch="ConcatInline"
bash train.sh
bash inference.sh
```

**ConcatCLS Model** (concatenates metrics with [CLS] token):
```bash
# Edit train.sh: model_arch="ConcatCLS"
bash train.sh
bash inference.sh
```

**Expected Output:** Performance comparisons showing improvement over baseline CodeBERT

### Customization

Modify hyperparameters by editing the training scripts:
- **Learning rate:** `--learning_rate`
- **Batch size:** `--train_batch_size`, `--eval_batch_size`
- **Epochs:** `--num_train_epochs`
- **Max sequence length:** `--max_seq_length`

Example:
```bash
# In train.sh, modify parameters:
python run.py \
  --model_arch="CodeBERT" \
  --learning_rate=2e-5 \
  --num_train_epochs=10 \
  --train_batch_size=16
```

## 📊 Data Gathering (Advanced)

⚠️ **Note:** This step is optional and time-consuming. Pre-processed data is already included.

### Additional Prerequisites

- Java 18+
- Git and SVN
- [Defects4J](https://github.com/rjust/defects4j) (follow installation guide)
- [Bugs.jar](https://github.com/bugs-dot-jar/bugs-dot-jar) (install in `data_gathering/` directory)

### Steps

1. **Scrape issue data:**
   ```bash
   cd data_gathering/issue_scraper
   python main.py
   ```

2. **Extract methods:**
   ```bash
   cd ../MetricsExtractor
   ./gradlew run --args="method_extractor.MethodExtractorMain"
   ```

3. **Calculate metrics:**
   ```bash
   ./gradlew run --args="metric_extractor.MetricCalculatorMain"
   ```

## 🐛 Troubleshooting

### GPU Issues

**Problem:** CUDA out of memory
- **Solution:** Reduce batch size in `train.sh` (`--train_batch_size=8` or `--train_batch_size=4`)

**Problem:** CUDA version mismatch
- **Solution:** Install compatible PyTorch version:
  ```bash
  # For CUDA 11.1
  pip install torch==1.11.0+cu111 -f https://download.pytorch.org/whl/torch_stable.html
  ```

**Problem:** Want to run on CPU only
- **Solution:** Remove `gpu_rank` and `world_size` parameters from scripts

### Import Errors

**Problem:** `ModuleNotFoundError`
- **Solution:** Ensure PYTHONPATH is set:
  ```bash
  export PYTHONPATH=$PYTHONPATH:/path/to/ISSRE2023-BugSeverityPrediction/experiments
  ```

### Data Issues

**Problem:** Missing dataset files
- **Solution:** Run preprocessing step or use sample data in `experiments/dataset/`

For more issues, check [CodeBERT repository](https://github.com/microsoft/CodeBERT) or open an issue.

## 📖 Citation

If you use this work in your research, please cite:

```bibtex
@inproceedings{mashhadi2023bug,
  title={Bug Severity Prediction Using Source Code Metrics and Deep Learning},
  author={Mashhadi, Ehsan and Hemmati, Hadi},
  booktitle={2023 IEEE 34th International Symposium on Software Reliability Engineering (ISSRE)},
  year={2023},
  organization={IEEE},
  doi={10.1109/ISSRE59848.2023.00031}
}
```

**DOI:** [10.1109/ISSRE59848.2023.00031](https://doi.org/10.1109/ISSRE59848.2023.00031)

**arXiv:** [2309.03044](https://arxiv.org/abs/2309.03044)

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

Areas where contributions are appreciated:
- Adding support for more datasets
- Implementing additional models
- Improving documentation
- Bug fixes and performance improvements

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Defects4J** and **Bugs.jar** teams for providing datasets
- **Microsoft CodeBERT** team for the pre-trained models
- Reviewers and artifact evaluators for their valuable feedback

## 📬 Contact

- **Repository Maintainer:** [@Whoisasimm](https://github.com/Whoisasimm)
- **Original Authors:** Ehsan Mashhadi, Hadi Hemmati (University of Calgary)
- **Issues:** Please use [GitHub Issues](https://github.com/Whoisasimm/ISSRE2023-BugSeverityPrediction/issues)

---

**⭐ If you find this work helpful, please consider giving it a star!**
