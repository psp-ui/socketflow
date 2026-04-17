#!/usr/bin/env python3
"""
Setup script for SocketFlow - An asynchronous networking library for Python.

SocketFlow provides both server and client functionality with advanced features like
clustering, compression, middleware, event handling, SSL/TLS encryption, and more.
"""

from setuptools import setup, find_packages
import os


# Read the README file for long description
def read_readme():
    readme_path = os.path.join(os.path.dirname(__file__), "README.md")
    if os.path.exists(readme_path):
        with open(readme_path, "r", encoding="utf-8") as f:
            return f.read()
    return "SocketFlow - An asynchronous networking library for Python"


# Read version from __init__.py
def get_version():
    init_path = os.path.join(os.path.dirname(__file__), "socketflow", "__init__.py")
    with open(init_path, "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("__version__"):
                return line.split("=")[1].strip().strip("\"'")
    return "1.0.0"


setup(
    name="socketflow",
    version=get_version(),
    author="SocketFlow Team",
    author_email="contact@socketflow.dev",
    description="An asynchronous networking library for Python with advanced features",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/ayammaximilian/socketflow",
    project_urls={
        "Bug Reports": "https://github.com/ayammaximilian/socketflow/issues",
        "Source": "https://github.com/ayammaximilian/socketflow",
        "Documentation": "https://socketflow.readthedocs.io/",
    },
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Internet",
        "Topic :: Internet :: WWW/HTTP",
        "Topic :: Internet :: WWW/HTTP :: HTTP Servers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Software Development :: Libraries :: Application Frameworks",
        "Topic :: System :: Networking",
        "Topic :: Communications",
        "Topic :: Security :: Cryptography",
    ],
    python_requires=">=3.7",
    install_requires=[
        "colorama>=0.4.6",
        "redis>=7.1.0",
        "cryptography>=46.0.3",
        "zstandard>=0.25.0",
        "brotli>=1.2.0",
        "msgpack>=1.1.2",
        "gevent>=25.9.1",
    ],
    keywords=[
        "networking",
        "tcp",
        "socket",
        "server",
        "client",
        "async",
        "asyncio",
        "real-time",
        "messaging",
        "clustering",
        "ssl",
        "tls",
        "encryption",
        "compression",
        "middleware",
        "events",
        "blueprint",
        "failover",
        "load-balancing",
        "redis",
        "distributed",
    ],
    entry_points={},
    include_package_data=True,
    package_data={
        "socketflow": [
            "*.md",
            "*.txt",
            "*.yml",
            "*.yaml",
        ],
    },
    zip_safe=False,
    platforms=["any"],
    license="MIT",
)
