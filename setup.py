from setuptools import setup, find_packages

setup(
    name="projectlens",
    version="2.0.0",
    author="Mohammed Boure",
    description="Directory tree visualizer, depth controller, blocklist manager, and stats analyzer",
    long_description=open("README.md", "r", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/MohammedBoure/len.git",
    py_modules=[
        "main",
        "cli",
        "config",
        "clipboard",
        "directory_scanner",
        "file_utils",
        "report_generator",
        "stats_collector",
        "__main__"
    ],
    entry_points={
        "console_scripts": [
            "len=main:main",
            "projectlens=main:main",
        ],
    },
    python_requires=">=3.7",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
