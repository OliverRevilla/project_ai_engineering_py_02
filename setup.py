import os

from setuptools import setup, find_packages

readme = open(os.path.join(os.path.dirname(__file__), "README.md"), "r", encoding="utf-8")

setup(
    name="project_ai_engineering_py_02",
    version="0.1.0",
    description="A project for AI Engineering",
    author="Oliver Revilla",
    long_description=readme.read(),
    package_dir={'': 'main'},
    packages=find_packages('main', exclude=["tests", "docs"]), 
    install_requires=[],
    python_requires='>=3.8',
    extra_require={
        "dev": ["check-manifest"],
        "test": ["coverage"]
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    license="MIT",
)

#python setup.py sdist bdist_wheel
#python -m twine upload --repository testpypi dist/*

