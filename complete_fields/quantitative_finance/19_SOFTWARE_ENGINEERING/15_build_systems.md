---
title: "19.15 — Build Systems, Dependency Management, and Reproducible Compilation for Quant Code"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/19_SOFTWARE_ENGINEERING/15_build_systems.md
document_type: document
last_reviewed: 2026-11-30
---
# 19.15 — Build Systems, Dependency Management, and Reproducible Compilation for Quant Code

## 1. The Build Problem in Quantitative Finance

Quantitative finance code spans Python (research), C++/Rust (performance),
CUDA (GPU), Fortran (legacy numerics), and SQL (data). Each ecosystem has
its own build system, dependency management, and reproducibility story.
Getting builds right is foundational: a research result that can't be
rebuilt is worthless; a production trading system that can't be deployed
reproducibly is a liability. This chapter covers build systems, dependency
management, and reproducible compilation across the quant stack.





## 2. Python Build and Packaging

### 2.1 Modern Python packaging

- **`pyproject.toml`** — PEP 517/518 standard; replaces `setup.py`.
- **`pip`/`pip-tools`** — package installation and dependency resolution.
- **`poetry`/`uv`** — higher-level dependency management + publishing.
- **`conda`** — binary packages including non-Python deps (CUDA, MKL).

### 2.2 Example pyproject.toml

```toml
[build-system]
requires = ["setuptools>=68", "wheel", "Cython"]
build-backend = "setuptools.build_meta"

[project]
name = "quant-tools"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = [
    "numpy>=1.26",
    "pandas>=2.1",
    "scipy>=1.11",
]

[project.optional-dependencies]
dev = ["pytest", "ruff", "mypy"]

[tool.setuptools.packages.find]
include = ["quant*"]
```

### 2.3 Native extensions

For Cython/C extensions:

```toml
[build-system]
requires = ["setuptools>=68", "wheel", "Cython", "numpy"]
build-backend = "setuptools.build_meta"
```

```python
# setup.py
from setuptools import setup
from Cython.Build import cythonize
import numpy as np

setup(
    ext_modules=cythonize("src/quant/kernels.pyx"),
    include_dirs=[np.get_include()],
)
```

## 3. C++ Build Systems

### 3.1 CMake

The de facto standard for C++ projects:

```cmake
cmake_minimum_required(VERSION 3.20)
project(quant_trading CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Compiler flags
if(CMAKE_BUILD_TYPE STREQUAL "Release")
    add_compile_options(-O3 -march=native -flto)
    add_link_options(-flto)
endif()

# Dependencies
find_package(Boost REQUIRED)
find_package(OpenMP REQUIRED)

# Library
add_library(quant_core STATIC
    src/order_book.cpp
    src/matching_engine.cpp
    src/risk_engine.cpp
)
target_link_libraries(quant_core PUBLIC Boost::boost OpenMP::OpenMP_CXX)

# Executable
add_executable(trading_app src/main.cpp)
target_link_libraries(trading_app PRIVATE quant_core)
```

```bash
# Build
cmake -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build -j$(nproc)
```

### 3.2 Dependency management

- **vcpkg** — Microsoft's package manager for C++ libraries.
- **Conan** — decentralized package manager with binary caching.
- **FetchContent** — CMake's built-in dependency fetching.

```cmake
include(FetchContent)
FetchContent_Declare(
    boost
    GIT_REPOSITORY https://github.com/boostorg/boost.git
    GIT_TAG boost-1.84.0
)
FetchContent_MakeAvailable(boost)
```

### 3.3 Reproducible builds

- **Pin dependencies** — exact versions of libraries.
- **Pin compiler** — GCC 13.2, Clang 17, MSVC 2022.
- **Pin build flags** — `-O3 -march=x86-64-v3` for portable binaries.
- **Deterministic builds** — `-ffile-prefix-map`, `SOURCE_DATE_EPOCH`.

## 4. CUDA Build System

### 4.1 NVCC compilation

```bash
# Compile CUDA + C++
nvcc -O3 -arch=sm_80 -c kernels.cu -o kernels.o
nvcc -O3 -arch=sm_80 kernels.o main.cpp -o app
```

- **`-arch`** — target GPU architecture (sm_80 = A100, sm_90 = H100).
- **`-O3`** — optimization level.
- **`--generate-code`** — multiple architectures for portability.

### 4.2 CMake + CUDA

```cmake
find_package(CUDAToolkit REQUIRED)

add_library(cuda_kernels STATIC kernels.cu)
set_target_properties(cuda_kernels PROPERTIES
    CUDA_ARCHITECTURES "80;90"
    CUDA_SEPARABLE_COMPILATION ON
)
target_link_libraries(cuda_kernels PUBLIC CUDA::cudart)
```

### 4.3 Reproducibility concerns

- **CUDA version** — different CUDA versions produce different binaries.
- **GPU architecture** — code compiled for sm_80 won't run on sm_90.
- **Driver version** — must match CUDA toolkit version.

## 5. Rust Build System

### 5.1 Cargo

Rust's built-in package manager and build system:

```toml
# Cargo.toml
[package]
name = "quant-trading"
version = "0.1.0"
edition = "2021"

[dependencies]
ndarray = "0.15"
nalgebra = "0.32"
rand = "0.8"
serde = { version = "1.0", features = ["derive"] }

[profile.release]
opt-level = 3
lto = true
codegen-units = 1
panic = "abort"
```

```bash
# Build
cargo build --release

# Lockfile
cargo generate-lockfile  # Cargo.lock committed to git
```

### 5.2 Reproducibility

- **`Cargo.lock`** — exact dependency versions committed to git.
- **`--locked` flag** — `cargo build --locked` ensures lockfile is used.
- **`cargo vendor`** — vendor dependencies for offline builds.

## 6. Multi-Language Projects

### 6.1 Mixed Python/C++ projects

- **pybind11/nanobind** — C++ → Python bindings.
- **Cython** — Python-like syntax → C extension.
- **Maturin** — Rust → Python extension (for Rust-based Python packages).

```toml
# pyproject.toml with C++ extension
[build-system]
requires = ["setuptools>=68", "wheel", "pybind11", "scikit-build-core"]
build-backend = "scikit_build_core.build"

[tool.scikit-build]
cmake.version = "3.27"
```

### 6.2 Polyglot monorepos

For projects mixing Python, C++, Rust, CUDA:

- **Bazel** — Google's build system for polyglot projects.
- **Buck2** — Meta's build system.
- **Nix** — declarative builds for any language.

## 7. CI/CD Integration

### 7.1 Build in CI

```yaml
# GitHub Actions
- name: Build C++ project
  run: |
    cmake -B build -DCMAKE_BUILD_TYPE=Release
    cmake --build build -j$(nproc)
    ctest --test-dir build --output-on-failure

- name: Build Python package
  run: |
    pip install build
    python -m build
    twine check dist/*

- name: Build Docker image
  run: docker build -t quant-app:${{ github.sha }} .
```

### 7.2 Reproducible CI

- **Pin toolchain versions** — Python 3.11.5, GCC 13.2, CUDA 12.1.
- **Cache dependencies** — `actions/cache` for pip, conan, vcpkg.
- **Test in clean environment** — Docker containers for isolation.

## 8. Anti-Patterns in Build Systems

1. **No lockfiles** — "latest" dependencies break reproducibility.
2. **Manual builds** — "works on my machine" without CI verification.
3. **Unpinned toolchains** — different compiler versions produce
   different binaries.
4. **No dependency vendoring** — external deps can disappear or change.
5. **Ignoring build warnings** — warnings become errors in production.
6. **No build artifacts retention** — can't reproduce past builds.

## 9. Key References

- CMake documentation; vcpkg documentation; Conan documentation.
- Cargo book (`doc.rust-lang.org/cargo`).
- pybind11 documentation; nanobind documentation.
- `scikit-build-core` documentation.
- Bazel documentation; Nix documentation.
- *Software Engineering at Google* (Winters et al.) — build systems.
