#!/usr/bin/env python3
"""
Setup Git hooks for the project.

This script sets up pre-commit hooks to enforce quality checks 
and documentation generation before committing code.
"""
import os
import stat
import sys
from pathlib import Path


def create_pre_commit_hook():
    """Create the pre-commit hook script."""
    git_dir = Path(".git")
    hooks_dir = git_dir / "hooks"
    
    if not git_dir.is_dir():
        print("Error: .git directory not found. Are you in the root of a Git repository?", file=sys.stderr)
        return False
    
    if not hooks_dir.is_dir():
        hooks_dir.mkdir(exist_ok=True)
    
    pre_commit_path = hooks_dir / "pre-commit"
    
    with open(pre_commit_path, "w") as f:
        f.write("""#!/bin/sh
# Pre-commit hook for LLM-driven development environment
set -e

echo "Running quality checks before commit..."
python scripts/quality_check.py

echo "Generating documentation..."
python scripts/generate_docs.py

# Add all generated documentation files to the commit
git add docs/
""")
    
    # Make the hook executable
    os.chmod(pre_commit_path, os.stat(pre_commit_path).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    
    print(f"Pre-commit hook installed at {pre_commit_path}")
    return True


def main():
    """Main function to set up Git hooks."""
    if create_pre_commit_hook():
        print("Git hooks setup completed successfully!")
        return 0
    else:
        print("Failed to set up Git hooks.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
