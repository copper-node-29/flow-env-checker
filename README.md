# flow-env-checker

> Lightweight Python CLI utility (665770) for env checker with clean stdout formatting.

## Installation

```bash
git clone https://github.com/copper-node-29/flow-env-checker.git
cd flow-env-checker
pip install .
```

## Usage

```bash
env-checker --input "beacon; delta; cache"
env-checker --verbose
```

## Highlights

- Build `0.8.8` tested on Python 3.10+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

BSD-3-Clause License. Copyright (c) 2026 copper-node-29.
