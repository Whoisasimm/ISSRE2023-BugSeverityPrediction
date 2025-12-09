# Contributing to Bug Severity Prediction

Thank you for your interest in contributing to this project! We welcome contributions from the community.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
  - [Reporting Bugs](#reporting-bugs)
  - [Suggesting Enhancements](#suggesting-enhancements)
  - [Pull Requests](#pull-requests)
- [Development Setup](#development-setup)
- [Style Guidelines](#style-guidelines)
- [Commit Messages](#commit-messages)

## 🤝 Code of Conduct

This project adheres to a code of conduct that we expect all contributors to follow:

- Be respectful and inclusive
- Exercise consideration and empathy
- Focus on what is best for the community
- Use welcoming and inclusive language

## 🎯 How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce** the behavior
- **Expected vs actual behavior**
- **Environment details** (OS, Python version, GPU/CPU, etc.)
- **Relevant logs or error messages**

**Example:**

```
Title: Training fails with CUDA out of memory error

Description:
When training the ConcatInline model with batch size 32 on a GTX 1080 Ti (11GB),
the process crashes with a CUDA out of memory error.

Steps to reproduce:
1. Set batch_size=32 in train.sh
2. Run bash train.sh with model_arch="ConcatInline"
3. Training starts but crashes after 10 batches

Environment:
- OS: Ubuntu 20.04
- Python: 3.8.10
- PyTorch: 1.11.0+cu113
- GPU: NVIDIA GTX 1080 Ti (11GB)
```

### Suggesting Enhancements

Enhancement suggestions are welcome! Please provide:

- **Clear use case** for the enhancement
- **Expected benefits** to users
- **Potential implementation approach** (if you have ideas)
- **Examples** from similar projects (if applicable)

### Pull Requests

1. **Fork the repository** and create your branch from `main`
2. **Make your changes** following the style guidelines
3. **Add tests** if applicable
4. **Update documentation** to reflect your changes
5. **Test your changes** thoroughly
6. **Submit a pull request** with a clear description

**Pull Request Checklist:**

- [ ] Code follows the project's style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] Tests added/updated and passing
- [ ] No new warnings introduced
- [ ] Changes work on both CPU and GPU (if applicable)

## 🛠️ Development Setup

1. **Fork and clone the repository:**
   ```bash
   git clone https://github.com/YOUR-USERNAME/ISSRE2023-BugSeverityPrediction.git
   cd ISSRE2023-BugSeverityPrediction
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up PYTHONPATH:**
   ```bash
   export PYTHONPATH=$PYTHONPATH:$(pwd)/experiments
   ```

5. **Create a new branch:**
   ```bash
   git checkout -b feature/your-feature-name
   ```

## 📝 Style Guidelines

### Python Code Style

- Follow **PEP 8** style guide
- Use **4 spaces** for indentation (no tabs)
- Maximum line length: **100 characters**
- Use **meaningful variable and function names**
- Add **docstrings** for functions and classes

**Example:**

```python
def calculate_metrics(predictions, labels):
    """
    Calculate precision, recall, and F1-score.
    
    Args:
        predictions (np.array): Model predictions
        labels (np.array): Ground truth labels
        
    Returns:
        dict: Dictionary containing precision, recall, and f1-score
    """
    precision = precision_score(labels, predictions)
    recall = recall_score(labels, predictions)
    f1 = f1_score(labels, predictions)
    
    return {
        'precision': precision,
        'recall': recall,
        'f1_score': f1
    }
```

### Java Code Style

- Follow standard **Java conventions**
- Use **4 spaces** for indentation
- Use **camelCase** for methods and variables
- Use **PascalCase** for class names
- Add **Javadoc** comments for public methods

### Documentation Style

- Use **Markdown** for documentation files
- Keep line length reasonable (80-100 chars when possible)
- Use **clear headings** and structure
- Include **code examples** where helpful
- Add **links** to relevant resources

## 💬 Commit Messages

Write clear and meaningful commit messages:

- Use the **imperative mood** ("Add feature" not "Added feature")
- Keep the **first line under 50 characters**
- Add a **blank line** before detailed description
- Reference **issue numbers** when applicable

**Good Examples:**

```
Add support for additional code metrics

Implement calculation for cyclomatic complexity and 
cognitive complexity metrics. This addresses issue #42.

Fixes #42
```

```
Fix CUDA memory leak in training loop

Release unused tensors after each batch to prevent 
memory accumulation during long training sessions.
```

**Poor Examples:**

```
fixed stuff
```

```
Updated model.py, added features, fixed bugs
```

## 🧪 Testing

Before submitting a pull request:

1. **Test on sample data:**
   ```bash
   cd experiments/models/code_metrics
   bash train_test.sh
   ```

2. **Verify no regressions** in existing functionality

3. **Test on both CPU and GPU** (if applicable)

4. **Check for warnings or errors** in output logs

## 📚 Areas for Contribution

We especially welcome contributions in these areas:

### High Priority
- **Additional datasets**: Integration with other bug repositories
- **New models**: Implementation of alternative architectures
- **Performance optimization**: Improving training/inference speed
- **Documentation**: Tutorials, examples, API documentation

### Medium Priority
- **Visualization tools**: Result analysis and model interpretation
- **Hyperparameter tuning**: Automated optimization scripts
- **Cross-validation**: Additional evaluation strategies
- **Unit tests**: Expanding test coverage

### Low Priority
- **UI/Dashboard**: Web interface for model training/evaluation
- **Docker support**: Containerization for easier setup
- **Cloud deployment**: Scripts for AWS/GCP/Azure deployment

## 📞 Getting Help

If you need help with contributions:

- **Check existing issues** and pull requests
- **Open a discussion** on GitHub Discussions (if available)
- **Email the authors** with specific questions
- **Reference documentation** and code comments

## 🙏 Recognition

Contributors will be acknowledged in:
- The project's README
- Release notes for their contributions
- Academic citations (for significant contributions)

Thank you for contributing to bug severity prediction research! 🚀
