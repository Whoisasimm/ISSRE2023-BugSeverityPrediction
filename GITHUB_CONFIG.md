# GitHub Repository Configuration Guide

When you publish this repository to GitHub, configure these settings for maximum impact:

## Repository Settings

### Basic Information

**Description:**
```
🐛 Bug severity prediction using source code metrics and deep learning (CodeBERT) | ISSRE 2023 | ACM Badges: Available, Reviewed, Reproducible
```

**Website:**
```
https://arxiv.org/abs/2309.03044
```

**Topics/Tags:**
```
machine-learning
deep-learning
software-engineering
codebert
bug-prediction
code-metrics
empirical-study
research
pytorch
transformer
defects4j
issre2023
software-quality
bug-severity
static-analysis
```

### Features to Enable

- ✅ Issues
- ✅ Projects (optional)
- ✅ Wiki (optional - could mirror documentation)
- ✅ Discussions (recommended for Q&A)
- ✅ Sponsorships (if applicable)

### Branch Protection Rules

For `main` branch:
- ✅ Require pull request reviews before merging
- ✅ Require status checks to pass before merging
- ✅ Require branches to be up to date before merging
- ✅ Include administrators (optional)

### Pull Request Settings

- ✅ Allow squash merging
- ✅ Allow merge commits
- ✅ Automatically delete head branches

## GitHub Pages (Optional)

If you want to create a project website:

1. Go to Settings > Pages
2. Source: Deploy from a branch
3. Branch: `main`, folder: `/docs` (or root)
4. Create a simple `docs/index.html` or use Jekyll

## Social Preview Image

Create a 1280×640px image with:
- Project title: "Bug Severity Prediction"
- Key features: "CodeBERT + Code Metrics"
- Badges: ISSRE 2023, ACM Artifacts
- University logos (if permitted)

Upload at: Settings > General > Social preview

## About Section

Configure the "About" section (top right) with:
- Description (see above)
- Website link
- All relevant topics/tags

## Repository Insights

Enable:
- ✅ Pulse
- ✅ Contributors
- ✅ Community standards
- ✅ Commits
- ✅ Code frequency
- ✅ Dependency graph
- ✅ Network

## Pinned Repositories

If this is a personal/organization account, consider pinning this repository.

## Issue Labels

Consider adding custom labels:
- `RQ1` - Related to classic ML models
- `RQ2` - Related to CodeBERT
- `RQ3` - Related to hybrid models
- `data-gathering` - Data pipeline issues
- `documentation` - Documentation improvements
- `gpu-related` - GPU/CUDA issues
- `windows` - Windows-specific issues
- `good-first-issue` - For new contributors
- `help-wanted` - Community assistance needed
- `research-question` - Academic inquiries

## Milestones (Optional)

Create milestones for:
- v1.1.0 - Performance improvements
- v1.2.0 - Additional datasets
- v2.0.0 - New models

## Community Health Files

Already included in this repository:
- ✅ README.md
- ✅ LICENSE
- ✅ CONTRIBUTING.md
- ✅ CODE_OF_CONDUCT (implicit in CONTRIBUTING.md)
- ✅ SECURITY.md
- ✅ Issue templates
- ✅ Pull request template
- ✅ CITATION.cff

## Release Checklist

When creating v1.0.0 release:

1. Create annotated tag:
   ```bash
   git tag -a v1.0.0 -m "Initial public release - ISSRE 2023"
   git push origin v1.0.0
   ```

2. On GitHub Releases page:
   - Title: `v1.0.0 - Initial Public Release`
   - Description:
     ```markdown
     ## Bug Severity Prediction - ISSRE 2023
     
     First public release of the bug severity prediction framework.
     
     ### 🎉 Highlights
     - Complete implementation of all RQs from ISSRE 2023 paper
     - Defects4J and Bugs.jar datasets included
     - ACM Artifact Evaluation badges: Available, Reviewed, Reproducible
     
     ### 📦 What's Included
     - Classic ML models (Decision Tree, RF, XGBoost, etc.)
     - CodeBERT implementation
     - Hybrid models (ConcatInline, ConcatCLS)
     - Complete data pipeline
     - Comprehensive documentation
     
     ### 📖 Paper
     - arXiv: https://arxiv.org/abs/2309.03044
     - IEEE Xplore: https://ieeexplore.ieee.org/document/10301266
     
     ### 🚀 Quick Start
     ```bash
     bash setup.sh
     cd experiments/models/code_metrics
     bash train_test.sh
     ```
     
     See [README.md](README.md) for full instructions.
     ```

3. Attach files (if applicable):
   - Pre-trained model checkpoints (if sharing)
   - Dataset archives (if not already in repo)
   - Supplementary materials

## Publicity Strategy

### Academic Channels
1. **Papers with Code**
   - Add your paper: https://paperswithcode.com/
   - Link this repository
   - Add benchmarks/results

2. **arXiv**
   - Update arXiv paper with GitHub link

3. **Personal Website**
   - Add to publications page
   - Link to repository

4. **University Website**
   - News item about artifact badges
   - Research highlights

### Social Media
1. **Twitter/X Thread Template:**
   ```
   🐛 Excited to share our ISSRE 2023 work on Bug Severity Prediction!
   
   We combine traditional code metrics with CodeBERT for better bug classification.
   
   🏆 Earned all 3 ACM artifact badges!
   
   📦 Fully reproducible: [github link]
   📄 Paper: [arxiv link]
   
   Thread 🧵👇
   ```

2. **LinkedIn Post:**
   - Professional summary
   - Link to paper and repository
   - Mention institutions

3. **Reddit:**
   - r/MachineLearning (on appropriate day)
   - r/programming
   - r/softwareengineering

### Email Lists
- SE research mailing lists
- University department lists
- Conference follow-up emails

## Analytics (Optional)

Consider adding:
- Google Analytics (for GitHub Pages)
- Download/clone statistics tracking
- Citation alerts (Google Scholar)

## Maintenance Plan

Regular tasks:
- Monthly: Check for dependency updates
- Quarterly: Review and respond to issues
- Yearly: Update documentation for major changes

---

**Repository is ready to publish!** 🎊

Follow this guide after pushing to GitHub for maximum visibility and impact.
