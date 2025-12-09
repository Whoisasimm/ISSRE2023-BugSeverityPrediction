# 🚀 Quick Reference Card

## One-Line Setup

```bash
# Linux/macOS
bash setup.sh

# Windows PowerShell
.\setup.ps1
```

## Essential Commands

### Setup & Activation
```bash
# Create virtual environment
python -m venv venv

# Activate (Linux/macOS)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set PYTHONPATH (Linux/macOS)
export PYTHONPATH=$PYTHONPATH:$(pwd)/experiments

# Set PYTHONPATH (Windows PowerShell)
$env:PYTHONPATH="$env:PYTHONPATH;$(pwd)\experiments"
```

### Quick Test (RQ1 - Classic ML)
```bash
cd experiments/models/code_metrics
bash train_test.sh
```

### CodeBERT Training (RQ2)
```bash
cd experiments/models/code_representation/codebert
# Edit train.sh: set model_arch="CodeBERT"
bash train.sh
bash inference.sh
```

### Hybrid Models (RQ3)
```bash
cd experiments/models/code_representation/codebert
# Edit train.sh: set model_arch="ConcatInline" or "ConcatCLS"
bash train.sh
bash inference.sh
```

### Full Reproducibility
```bash
# 1. Preprocess data
cd experiments/data
bash preprocessing.sh
cp *.csv *.jsonl ../dataset/

# 2. Run RQ1
cd ../models/code_metrics
bash train_test.sh

# 3. Run RQ2
cd ../code_representation/codebert
# Edit train.sh: model_arch="CodeBERT"
bash train.sh && bash inference.sh

# 4. Run RQ3
# Edit train.sh: model_arch="ConcatInline"
bash train.sh && bash inference.sh
# Edit train.sh: model_arch="ConcatCLS"
bash train.sh && bash inference.sh
```

## File Locations

| What | Where |
|------|-------|
| Dataset | `experiments/data/` or `experiments/dataset/` |
| Results/Logs | `experiments/models/.../log/` |
| Models | `experiments/models/code_metrics/` or `code_representation/` |
| Config | Training scripts: `train.sh`, `inference.sh` |

## Common Parameters

### Training Script Parameters
```bash
--model_arch="CodeBERT"          # or ConcatInline, ConcatCLS
--train_batch_size=32            # Reduce if OOM (try 16, 8, 4)
--learning_rate=1e-5             # Learning rate
--num_train_epochs=10            # Number of epochs
--max_seq_length=512             # Max tokens (reduce if OOM)
```

## Troubleshooting Quick Fixes

| Problem | Solution |
|---------|----------|
| CUDA OOM | Reduce `train_batch_size` to 8 or 4 |
| ModuleNotFoundError | Check PYTHONPATH, reinstall requirements |
| Slow training | Use GPU, check `nvidia-smi`, reduce data |
| Import errors | Activate venv, set PYTHONPATH |

## GPU Check
```python
python -c "import torch; print('GPU:', torch.cuda.is_available())"
```

## Results Location
- **RQ1**: `experiments/models/code_metrics/log/log-code_metrics.txt`
- **RQ2**: `experiments/models/code_representation/codebert/log/log-CodeBERT.bin.txt`
- **RQ3**: `experiments/models/code_representation/codebert/log/log-Concat*.bin.txt`

## Citation (BibTeX)
```bibtex
@inproceedings{mashhadi2023bug,
  title={Bug Severity Prediction Using Source Code Metrics and Deep Learning},
  author={Mashhadi, Ehsan and Hemmati, Hadi},
  booktitle={ISSRE 2023},
  year={2023},
  doi={10.1109/ISSRE59848.2023.00031}
}
```

## Quick Links
- 📄 [Full README](README.md)
- ❓ [FAQ](FAQ.md)
- 🤝 [Contributing](CONTRIBUTING.md)
- 🐛 [Issues](https://github.com/EhsanMashhadi/ISSRE2023-BugSeverityPrediction/issues)
- 📖 [Paper](https://arxiv.org/abs/2309.03044)

---

**Print this card and keep it handy!** 📋
