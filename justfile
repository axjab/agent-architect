# Agent Architect command center. Run `just` or `just help`.

# List recipes
help:
    @just --list --unsorted

# Check repository, packaging and optional private data-root health
check:
    @python3 scripts/validate.py

# Run deterministic tests
test:
    @python3 -m unittest discover -s tests -v

# Run deterministic eval fixture checks
evals:
    @python3 scripts/run_evals.py

# Check environment, Python, Git and optional data root
doctor:
    @python3 scripts/doctor.py

# Initialize private data root if absent
init-data:
    @python3 scripts/init_data.py

# Create a project scaffold under ARCHITECT_DATA_DIR
new-project slug target:
    @python3 scripts/init_data.py --project {{quote(slug)}} --target {{quote(target)}}

# Scan a target repository read-only: just scan <path>
scan target:
    @python3 scripts/scan.py {{quote(target)}}

# Scan JSON output: just scan-json <path>
scan-json target:
    @python3 scripts/scan.py --json {{quote(target)}}

# Export or verify installable skill and Praxis distribution
export-skill *args:
    @python3 scripts/export_skill.py {{quote(args)}}

# Validate an audit report format: just validate-audit <file>
validate-audit file:
    @python3 scripts/validate_audit.py {{quote(file)}}

# Commit a local snapshot of ARCHITECT_DATA_DIR
snapshot:
    @python3 scripts/snapshot.py

# Validate a clean restore of the latest private data snapshot
restore-check:
    @python3 scripts/restore_check.py
