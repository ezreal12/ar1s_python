"""
Setup script for the ar1s_python package.
"""
from setuptools import setup, find_packages

setup(
    name="ar1s_python",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "sphinx",
        "sphinxcontrib-napoleon",
        "sphinx_rtd_theme",
        "pylint",
        "pytest",
        "pytest-cov",
        "autopep8",
        "mypy",
        "black",
        "isort",
    ],
)
