# ACTIONGUARD (`github-actions-ci-pipeline`)

[![Continuous Integration](https://github.com/adityamore-dev/github-actions-ci-pipeline/actions/workflows/ci.yml/badge.svg)](https://github.com/adityamore-dev/github-actions-ci-pipeline/actions/workflows/ci.yml)
[![CodeQL Security Analysis](https://github.com/adityamore-dev/github-actions-ci-pipeline/actions/workflows/security.yml/badge.svg)](https://github.com/adityamore-dev/github-actions-ci-pipeline/actions/workflows/security.yml)

Automated, cloud-free CI/CD and DevSecOps quality gate built with GitHub Actions, Python, Pytest, Ruff, Gitleaks, and CodeQL.

## Pipeline Architecture

Every push and pull request targeting `main` triggers four automated checks across two workflows:

| Workflow | Job | Tool | Purpose |
| :--- | :--- | :--- | :--- |
| `ci.yml` | **Pytest Unit Tests** | `pytest` | Validates health-monitoring logic and edge-case error handling |
| `ci.yml` | **Ruff Linter** | `ruff` | Enforces Python code hygiene and style rules |
| `ci.yml` | **Gitleaks Secret Scan** | `gitleaks` | Scans full commit history (`fetch-depth: 0`) for leaked keys/tokens |
| `security.yml` | **Analyze (python)** | `CodeQL` | Runs static application security testing (SAST) with least-privilege permissions |

## Branch Protection Enforcement

The `main` branch is guarded by an active GitHub Repository Ruleset:
- Direct pushes to `main` are blocked; all changes require a Pull Request.
- Merging is locked until required CI and security checks pass.
- Verified with a controlled secret-leak PR test that blocked merge on detection and unlocked only after full Git history remediation.

## Local Setup & Verification

```bash
pip install -r requirements.txt
python -m pytest -v
ruff check .


```
