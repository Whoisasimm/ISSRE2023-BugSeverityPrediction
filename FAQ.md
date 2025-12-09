# Frequently Asked Questions (FAQ)

## General Questions

### What is this project about?

This project implements bug severity prediction using both traditional machine learning approaches (based on source code metrics) and modern deep learning approaches (using CodeBERT). We compare these methods and propose hybrid models that combine both approaches.

### What are the main contributions?

1. Comprehensive evaluation of classic ML models for bug severity prediction
2. Application of CodeBERT for bug severity classification
3. Novel hybrid architectures (ConcatInline and ConcatCLS) that integrate source code metrics with CodeBERT
4. Fully reproducible artifact with complete data pipeline

### Which datasets are used?

We use two well-known bug datasets:
- **Defects4J**: Java bugs from real-world projects
- **Bugs.jar**: Additional Java bug dataset

Combined, our dataset contains bugs with severity labels (major, minor, critical, etc.).

## Installation & Setup

### Do I need a GPU?

**For Quick Start**: No, you can run on CPU for validation
**For Full Experiments**: Highly recommended. Training CodeBERT models on CPU can take many hours or days.

### What GPU do I need?

Minimum: 8GB VRAM (e.g., NVIDIA GTX 1070, RTX 2060)
Recommended: 11GB+ VRAM (e.g., RTX 2080 Ti, RTX 3080)

If you have less VRAM, reduce batch size in training scripts.

### I'm getting "CUDA out of memory" errors

Solutions:
1. Reduce `--train_batch_size` (try 16, 8, or 4)
2. Reduce `--max_seq_length` (try 256 or 128 instead of 512)
3. Use gradient accumulation
4. Run on CPU (remove GPU parameters)

### How long does training take?

**Classic ML Models (RQ1)**: 5-30 minutes (CPU)
**CodeBERT (RQ2)**: 2-6 hours (GPU), 1-3 days (CPU)
**Hybrid Models (RQ3)**: 3-8 hours (GPU), 1-4 days (CPU)

Times vary based on hardware and configuration.

### Can I run this on Windows?

Yes! Use:
- PowerShell for setup (`setup.ps1`)
- WSL (Windows Subsystem for Linux) for bash scripts
- Or convert bash scripts to PowerShell

### I don't have Defects4J or Bugs.jar installed

No problem! The preprocessed data is already included in `experiments/data/`. You only need those tools if you want to re-run the complete data gathering pipeline (optional).

## Running Experiments

### How do I know if my setup is correct?

Run the quick start validation:
```bash
cd experiments/models/code_metrics
bash train_test.sh
```

If this completes without errors, your setup is correct.

### Where are the results saved?

- **Classic ML**: `experiments/models/code_metrics/log/log-code_metrics.txt`
- **CodeBERT**: `experiments/models/code_representation/codebert/log/log-CodeBERT.bin.txt`
- **Hybrid Models**: `experiments/models/code_representation/codebert/log/log-ConcatInline.bin.txt` (or ConcatCLS)

### Can I use a different pre-trained model instead of CodeBERT?

Yes! You can modify the model loading code to use:
- GraphCodeBERT
- CodeT5
- UniXcoder
- Other Hugging Face models

You'll need to adapt the model architecture accordingly.

### How do I change hyperparameters?

Edit the training scripts (`train.sh`):
- `--learning_rate`: Learning rate (default: 1e-5)
- `--num_train_epochs`: Number of epochs (default: 10)
- `--train_batch_size`: Batch size (default: 32)
- `--max_seq_length`: Maximum sequence length (default: 512)

### What if I want to use different train/test splits?

Modify `experiments/data/preprocessing.py` to change the split ratios (currently 70/15/15).

## Data & Metrics

### What source code metrics are included?

- **Halstead Metrics**: Volume, difficulty, effort, etc.
- **McCabe Complexity**: Cyclomatic complexity
- **SLOC**: Lines of code metrics
- **Readability**: Code readability scores
- **Nesting Depth**: Maximum nesting level
- And more...

See `data_gathering/MetricsExtractor/src/main/java/software/ehsan/severityprediction/metrics/` for full list.

### What are the severity labels?

The severity labels vary by project but typically include:
- Major
- Minor  
- Critical
- Blocker
- Trivial

Our preprocessing unifies these into consistent categories.

### Can I add my own dataset?

Yes! You'll need to:
1. Format your data with the required columns (bug ID, code snippet, severity, metrics)
2. Ensure severity labels are consistent
3. Update the preprocessing script
4. Re-run the training pipeline

## Model Architecture

### What's the difference between ConcatInline and ConcatCLS?

**ConcatInline**: Source code metrics are concatenated with each token embedding
**ConcatCLS**: Source code metrics are only concatenated with the [CLS] token

ConcatInline provides more fine-grained integration but is more parameter-heavy.

### Can I see the model architecture details?

Yes, check these files:
- CodeBERT: `experiments/models/code_representation/codebert/CodeBertModel.py`
- ConcatInline: `experiments/models/code_representation/codebert/ConcatInlineModel.py`
- ConcatCLS: `experiments/models/code_representation/codebert/ConcatClsModel.py`

### How many parameters do the models have?

- **Classic ML Models**: Varies (thousands to millions)
- **CodeBERT**: ~125M parameters
- **Hybrid Models**: ~125M + small MLP for metrics

## Reproducibility

### I'm getting different results than the paper

Slight variations are normal due to:
- Random initialization
- Hardware differences (GPU vs CPU)
- Library version differences

For exact reproduction, use the same random seeds and library versions.

### What random seed is used?

Check the training scripts for `--seed` parameter (typically 42).

### Are pre-trained model checkpoints available?

Not currently included due to file size, but you can train them using the provided scripts (2-8 hours on GPU).

## Contributing

### How can I contribute?

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines. We welcome:
- Bug reports
- Feature requests
- Documentation improvements
- New model implementations
- Dataset additions

### I found a bug, what should I do?

1. Check if it's already reported in [Issues](https://github.com/EhsanMashhadi/ISSRE2023-BugSeverityPrediction/issues)
2. If not, create a new issue with:
   - Clear description
   - Steps to reproduce
   - Environment details
   - Error logs

### Can I use this code for my research?

Yes! This project is MIT licensed. Please cite our paper if you use it in your research:

```bibtex
@inproceedings{mashhadi2023bug,
  title={Bug Severity Prediction Using Source Code Metrics and Deep Learning},
  author={Mashhadi, Ehsan and Hemmati, Hadi},
  booktitle={ISSRE 2023},
  year={2023}
}
```

## Troubleshooting

### ImportError: No module named 'X'

Solution:
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Reinstall requirements
pip install -r requirements.txt

# Set PYTHONPATH
export PYTHONPATH=$PYTHONPATH:$(pwd)/experiments
```

### "File not found" errors

Ensure you're running commands from the correct directory. Most scripts expect to be run from specific directories (check the README instructions).

### Training is very slow

1. Check if GPU is being used: `nvidia-smi`
2. Verify PyTorch uses CUDA: `python -c "import torch; print(torch.cuda.is_available())"`
3. Reduce data size for testing
4. Consider using a smaller model or fewer epochs

### Model predictions are all the same class

This suggests:
- Learning rate too high/low
- Class imbalance issues
- Training not converging

Try:
- Adjusting learning rate
- Using class weights
- Training for more epochs
- Checking data distribution

## Citation & Contact

### How do I cite this work?

See [CITATION.cff](CITATION.cff) or the README for BibTeX format.

### Who do I contact for questions?

- **GitHub Issues**: For bugs and feature requests
- **Email**: ehsan.mashhadi1@ucalgary.ca (for research-related questions)
- **Paper**: Read the full paper for detailed methodology

## Additional Resources

- **Paper**: https://arxiv.org/abs/2309.03044
- **CodeBERT**: https://github.com/microsoft/CodeBERT
- **Defects4J**: https://github.com/rjust/defects4j
- **Bugs.jar**: https://github.com/bugs-dot-jar/bugs-dot-jar

---

**Don't see your question?** Open an issue on GitHub and we'll add it to the FAQ!
