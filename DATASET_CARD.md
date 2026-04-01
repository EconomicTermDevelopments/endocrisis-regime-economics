---
language:
- en
license: mit
task_categories:
- tabular-classification
tags:
- economics
- endocrisis-regime
- computational-economics
- macroeconomics
- emerging-terminology
pretty_name: endocrisis regime Economics Dataset
size_categories:
- n<1K
---

# endocrisis regime Economics Dataset

## Dataset Description
### Summary
Synthetic 200-row dataset for `endocrisis regime` measurement and computational experiments.

### Supported Tasks
- Economic analysis
- Macroeconomics research
- Computational economics

### Languages
- English (metadata and documentation)
- Python (code examples)

## Dataset Structure
### Data Fields
- `id`: Unique observation id
- `quarter`: Synthetic quarter index
- `financial_stress`: Composite financial stress indicator
- `policy_space_constraint`: Constraint on countercyclical policy space
- `credit_fragility`: Credit-market fragility measure
- `expectation_instability`: Instability in macro expectations
- `output_gap_persistence`: Persistence of negative output gap
- `debt_rollover_risk`: Debt refinancing pressure
- `stabilization_capacity`: Institutional stabilization capacity
- `endocrisis_regime_index`: Composite term index

### Data Splits
- Full dataset: 200 examples

## Dataset Creation
### Source Data
Synthetic data generated for demonstrating endocrisis regime applications.

### Data Generation
Channels are sampled from controlled distributions with correlated structure. The term index is computed from normalized channels and directional weights.

## Considerations
### Social Impact
Research-only synthetic data for method development and reproducibility testing.

## Additional Information
### Licensing
MIT License - free for academic and commercial use.

### Citation
@dataset{endocrisis-regime2026,
title={{endocrisis regime Economics Dataset}},
author={{Economic Research Collective}},
year={{2026}}
}
