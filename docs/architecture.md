# Public architecture and product boundary

## Demonstration flow

```text
Synthetic sample data
        ↓
JSON Schema
        ↓
Basic operating-cost calculation
        ↓
Capability and capacity checks
        ↓
Deterministic ranking
        ↓
Static interactive demo
```

The public calculator evaluates one origin, one selected port, and one inland mode at a time:

```text
Operating Cost
= Quantity × (
    Inland Distance × Inland Rate
    + Port Handling Cost
    + Sea Transport Cost
  )
```

A candidate is excluded when the synthetic sample marks liquid-ammonia handling unavailable or when annual export exceeds the sample annual loading capacity.

## Deliberate exclusions

The production/private system contains materially broader capabilities. The following are not represented by stub code, obfuscated code, compiled artifacts, or hidden branches in this public repository:

- multi-objective normalization and scoring;
- full cost/carbon/risk decomposition;
- scenario override and sensitivity engines;
- parameter calibration and confidence policies;
- general industrial ontology;
- public-source and enterprise data adapters;
- customer-facing integration contracts.

This keeps the public repository honest: everything included can be read and run, while excluded capabilities are described only at a high level.

