#!/usr/bin/env python3
"""
Code quality check script.

This script runs various code quality tools on the codebase.
It should be run after any code changes and before committing new code.
"""
import os
import subprocess
import sys
from pathlib import Path


def run_pylint():
    """Run pylint on the codebase."""
    print("Running pylint...")
    result = subprocess.run(["pylint", "src", "tests"], capture_output=True, text=True)
    print(result.stdout)
    if result.returncode:
        print(f"Pylint errors found: {result.stderr}")
    else:
        print("Pylint passed with no errors.")
    return result.returncode


def run_mypy():
    """Run mypy type checking on the codebase."""
    print("Running mypy type checking...")
    result = subprocess.run(["mypy", "src", "tests"], capture_output=True, text=True)
    print(result.stdout)
    if result.returncode:
        print(f"Mypy errors found: {result.stderr}")
    else:
        print("Mypy passed with no errors.")
    return result.returncode


def run_tests():
    """Run pytest on the codebase."""
    print("Running unit tests...")
    result = subprocess.run(["pytest", "--cov=src", "tests", "-v"], capture_output=True, text=True)
    print(result.stdout)
    if result.returncode:
        print(f"Tests failed: {result.stderr}")
    else:
        print("All tests passed.")
    return result.returncode


def run_pyreverse():
    """Run pyreverse to analyze code structure."""
    print("Running pyreverse code structure analysis...")
    os.makedirs("docs/reports", exist_ok=True)
    result = subprocess.run([
        "pyreverse",
        "-o", "png",
        "-d", "docs/reports",
        "-p", "llm_dev_environment",
        "src"
    ], capture_output=True, text=True)
    
    if result.returncode:
        print(f"Pyreverse errors found: {result.stderr}")
    else:
        print("Pyreverse analysis completed. Check docs/reports for the results.")
    return result.returncode


def check_file_length_compliance():
    """
    Check if all source code files are less than 400 lines.
    
    Returns:
        int: 0 if all files comply, 1 otherwise
    """
    print("Checking file length compliance...")
    max_length = 400
    non_compliant_files = []
    
    # Check src directory
    src_path = Path("src")
    if src_path.exists():
        for file_path in src_path.glob("**/*.py"):
            with open(file_path, "r") as f:
                line_count = sum(1 for _ in f)
                if line_count > max_length:
                    non_compliant_files.append((str(file_path), line_count))
    
    # Check tests directory
    tests_path = Path("tests")
    if tests_path.exists():
        for file_path in tests_path.glob("**/*.py"):
            with open(file_path, "r") as f:
                line_count = sum(1 for _ in f)
                if line_count > max_length:
                    non_compliant_files.append((str(file_path), line_count))
    
    if non_compliant_files:
        print("The following files exceed the maximum length of 400 lines:")
        for file_path, line_count in non_compliant_files:
            print(f"  - {file_path}: {line_count} lines")
        print("Please refactor these files into smaller modules.")
        return 1
    else:
        print("All files comply with the maximum length requirement.")
        return 0


def main():
    """Main function to run all quality checks."""
    return_codes = []
    
    return_codes.append(run_pylint())
    return_codes.append(run_mypy())
    return_codes.append(run_tests())
    return_codes.append(run_pyreverse())
    return_codes.append(check_file_length_compliance())
    
    # Generate documentation as part of quality check
    docs_script_path = os.path.join(os.path.dirname(__file__), "generate_docs.py")
    if os.path.exists(docs_script_path):
        print("Generating documentation...")
        docs_result = subprocess.run([sys.executable, docs_script_path], capture_output=True, text=True)
        print(docs_result.stdout)
        if docs_result.returncode:
            print(f"Documentation generation errors: {docs_result.stderr}")
        return_codes.append(docs_result.returncode)
    
    if any(return_codes):
        print("Quality checks failed! Please fix the issues before committing.")
        return 1
    
    print("All quality checks passed successfully!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
