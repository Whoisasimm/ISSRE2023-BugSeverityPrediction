# 📋 Pre-Publication Checklist

Before pushing to GitHub, go through this checklist:

## ✅ Files Review

- [ ] **README.md** - Review all content, links, and badges
- [ ] **LICENSE** - Verify copyright year and author name
- [ ] **CITATION.cff** - Check author information and ORCID
- [ ] **CONTRIBUTING.md** - Verify contribution process
- [ ] **requirements.txt** - Test installation from scratch
- [ ] **setup.sh / setup.ps1** - Test on your platform

## ✅ Content Verification

- [ ] All file paths in documentation are correct
- [ ] No personal/sensitive information in files
- [ ] No hardcoded credentials or API keys
- [ ] Large files are properly gitignored
- [ ] Example data is present and correct
- [ ] All links work (internal and external)

## ✅ Testing

- [ ] Fresh install works: `bash setup.sh` or `.\setup.ps1`
- [ ] Quick start test passes: `bash train_test.sh` in code_metrics
- [ ] Sample data loads correctly
- [ ] No missing dependencies
- [ ] PYTHONPATH configuration works

## ✅ Documentation Accuracy

- [ ] Installation steps are accurate
- [ ] Command examples are correct
- [ ] File paths match actual structure
- [ ] Contact information is current
- [ ] Paper links are correct

## ✅ Git Status

- [ ] All desired files are staged
- [ ] .gitignore is properly configured
- [ ] No unnecessary files in repo (check with `git status`)
- [ ] Commit messages are clear

## ✅ Legal & Attribution

- [ ] License file present (MIT)
- [ ] Copyright notices correct
- [ ] All authors credited
- [ ] Third-party licenses acknowledged (if any)
- [ ] Dataset attributions correct

## ✅ GitHub Preparation

- [ ] Repository name is clear and descriptive
- [ ] Description prepared (see GITHUB_CONFIG.md)
- [ ] Topics/tags list ready
- [ ] Social preview image created (optional)

## ✅ Initial Commit

```bash
# Review what will be committed
git status
git diff

# Add all new files
git add .

# Create meaningful commit
git commit -m "Add comprehensive documentation and project structure

- Enhanced README with installation and reproducibility guides
- Added LICENSE (MIT)
- Added CONTRIBUTING, FAQ, SECURITY documentation
- Added CITATION.cff for easy citations
- Added setup scripts for Linux/macOS/Windows
- Added GitHub templates and CI workflow
- Enhanced .gitignore
- Ready for public release"

# Push to GitHub
git push origin main
```

## ✅ Post-Push Configuration

After pushing to GitHub:

- [ ] Go to Settings > General > About
  - [ ] Add description
  - [ ] Add website link (arXiv)
  - [ ] Add topics/tags

- [ ] Go to Settings > General > Features
  - [ ] Enable Issues
  - [ ] Enable Discussions (recommended)

- [ ] Go to Settings > Branches
  - [ ] Consider adding branch protection

- [ ] Create first release (v1.0.0)
  - [ ] Use tag `v1.0.0`
  - [ ] Write release notes
  - [ ] Attach any additional files

- [ ] Pin important issues:
  - [ ] Getting Started guide
  - [ ] Known Issues (if any)

## ✅ Publicity (Optional)

- [ ] Submit to Papers with Code
- [ ] Update arXiv with GitHub link
- [ ] Share on social media (Twitter, LinkedIn)
- [ ] Post on relevant subreddits
- [ ] Email research group/advisor
- [ ] Add to personal website

## ✅ Monitoring

Set up notifications for:
- [ ] New issues
- [ ] Pull requests
- [ ] Stars/watchers
- [ ] Citations (Google Scholar alerts)

## 🎯 Success Metrics

Track over time:
- ⭐ Stars on GitHub
- 🍴 Forks
- 📥 Clone count
- 🐛 Issues (and resolution rate)
- 📖 Citations to your paper
- 👥 Contributors

## 🆘 If Something Goes Wrong

**Forgot to add .gitignore before first commit?**
```bash
# Remove tracked files that should be ignored
git rm -r --cached .
git add .
git commit -m "Fix .gitignore"
git push
```

**Accidentally committed sensitive data?**
- Use BFG Repo-Cleaner or git-filter-branch
- Rotate any exposed credentials immediately
- See: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository

**Wrong author information?**
```bash
git commit --amend --author="Correct Name <correct@email.com>"
git push --force
```

---

## ✨ You're Ready!

Once all checkboxes are complete, your repository is ready for publication!

**Final command:**
```bash
git push origin main
```

**Then share your excellent work with the world!** 🚀

Good luck! 🎉
