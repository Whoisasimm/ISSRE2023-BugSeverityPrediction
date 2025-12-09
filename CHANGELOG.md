# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2023-09-06

### Added
- Initial release of Bug Severity Prediction framework
- Implementation of classic ML models (Decision Tree, Random Forest, AdaBoost, XGBoost, SVM, KNN, MLP, Naive Bayes)
- CodeBERT-based models for bug severity prediction
- Hybrid models: ConcatInline and ConcatCLS
- Complete dataset from Defects4J and Bugs.jar
- Data gathering pipeline (issue scraper, method extractor, metric calculator)
- Source code metrics calculation (Halstead, McCabe, SLOC, readability, etc.)
- Training and evaluation scripts
- Comprehensive documentation and reproducibility instructions
- Sample dataset for quick start validation

### Documentation
- Research paper published at ISSRE 2023
- Artifact evaluation: Available, Reviewed, and Reproducible badges
- Complete README with installation and usage instructions
- Reproducibility guide for all research questions
- Troubleshooting section

### Research Questions Addressed
- RQ1: Effectiveness of traditional source code metrics for bug severity prediction
- RQ2: Performance of CodeBERT models compared to traditional approaches
- RQ3: Impact of integrating source code metrics with CodeBERT models

## [Unreleased]

### Planned
- Additional pre-trained model checkpoints
- Extended documentation with more examples
- Performance optimization for training
- Support for additional datasets
- Web-based visualization dashboard
- Docker containerization

---

For detailed changes in each release, see the [releases page](https://github.com/EhsanMashhadi/ISSRE2023-BugSeverityPrediction/releases).
