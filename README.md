# IndustrialDecisionLab — Green Ammonia Logistics Demo

> A source-available demonstration of explainable industrial logistics decisions using **synthetic data only**.

## Live interactive Demo

[Open the GitHub Pages Demo](https://liuxiaosystem.github.io/industrial-decision-lab-green-ammonia-demo/)

The live page is the primary product demonstration; a static screenshot is not required.

## What this repository demonstrates

- a reusable logistics data schema;
- auditable synthetic input data;
- a small, deterministic cost calculator;
- hard feasibility checks for product capability and annual capacity;
- a browser-based interactive demo;
- automated tests.

This repository is intentionally a **Lite demonstration edition**. It does not contain the production optimization engine, multi-objective solver, parameter calibration, sensitivity engine, industrial ontology, reusable data adapters, or customer integration layer.

## Architecture

```mermaid
flowchart LR
    A[Synthetic JSON] --> B[Schema Validation]
    B --> C[Basic Cost Calculator]
    C --> D[Feasibility Filter]
    D --> E[Ranked Port Options]
    E --> F[Static Browser Demo]
```

The complete private product follows a broader adapter → scenario → optimization → evaluation → decision interface architecture. Only the public demonstration boundary is represented here.

## Quick start

Requirements: Python 3.10+; no third-party packages.

Run the calculator:

```bash
python src/basic_cost.py --quantity 100000
```

Run the interactive demo:

```bash
python -m http.server 8080 -d demo
```

Open `http://127.0.0.1:8080`.

GitHub Pages instructions are available in [docs/github-pages.md](docs/github-pages.md).

Run tests:

```bash
python -m unittest discover -s tests -v
```

## Public data boundary

Every value in `demo/data/sample_network.json` is synthetic and marked accordingly. It is designed to demonstrate model behavior—not to describe real terminal licences, ammonia-handling capability, freight quotations, or executable dangerous-goods routes.

## Repository boundary

Public contents are listed in [PUBLIC_MANIFEST.md](PUBLIC_MANIFEST.md). The [architecture note](docs/architecture.md) explains what is intentionally excluded and why.

## License

Copyright © 2026. All rights reserved. This repository is available for viewing and evaluation only. See [LICENSE](LICENSE). Contact the author for reuse, commercial licensing, collaboration, or access to extended capabilities.
