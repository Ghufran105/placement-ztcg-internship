# Placement.pk Cloud Security & DevSecOps Lab

Baseline security repository for the `placement-ztcg-internship` track.

## Quickstart & Reproducible Commands

1. **Generate Deterministic Synthetic SIEM Logs:**
   ```bash
   python generate_logs.py
   ```
   This outputs 33 reproducible security events (baseline traffic, `401` auth failures, and `403` IDOR probes) to `logs/siem_events.jsonl`.

2. **Run Secret Scanning with Gitleaks:**
   ```bash
   gitleaks detect --source . --config .gitleaks.toml --verbose
   ```

## Branch Protection Recommendations
To prevent unreviewed code or leaked secrets from reaching production, configure the following rules on `main` (**Settings > Branches > Add branch protection rule**):
- Require a pull request before merging (at least 1 approval).
- Require status checks to pass before merging (enforce Gitleaks CI scan).
- Block force pushes and branch deletions.
