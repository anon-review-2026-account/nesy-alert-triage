# Symbolic Rule Mining for Alert Triage

Code for the experiments in the accompanying paper. The system mines symbolic
rules (contrast sets and decision-tree rules over alert-group attributes) that
describe benign behaviour, uses them as features for alert-group classifiers
and anomaly detectors, and monitors them for drift in deployment.

## Setup

Python 3.10 or newer.

```bash
pip install -e .
```

AlertBERT grouping additionally needs `graph-tool`, which is not installable
with pip (conda: `conda install -c conda-forge graph-tool`). DeepCASE is
installed as a pinned git dependency (see `pyproject.toml`).

## Data

Experiments use the public AIT Alert Data Set (AIT-ADS) and a second, private
SOC alert dataset (CSCAS) that is not distributed with this repository. The
private dataset's experiments are included for completeness and cannot be
re-run.

Place data under `data/` (git-ignored). Paths are defined in
`src/alert_triage/paths.py`.

## Layout

```
src/alert_triage/
├── preprocessing/    alert tokenization and ingestion
├── grouping/         alert grouping (time-window, AlertBERT, DeepCASE)
├── mining/           contrast-set, decision-tree and itemset miners
├── features/         base and symbolic feature schemas, dynamic schema
├── training/         classifier and anomaly-detector training
├── monitor/          drift monitor
├── baselines/        baseline models for both datasets
├── system_eval/      experiment implementations
├── scripts/          command-line entry points for the experiments
├── shell-scripts/    wrappers that run the experiments end to end
├── metrics/          evaluation metrics
├── visualization/    plotting helpers
├── configs/          experiment grids
├── notebooks/        analysis notebooks for the paper's tables
└── figures/          scripts that draw the paper's figures
```

## Reproducing the experiments

Wrappers are in `src/alert_triage/shell-scripts/`, Python entry points in
`src/alert_triage/scripts/`. Experiments without a wrapper are run with their
Python script directly.

| Experiment | Run | Analysis |
|---|---|---|
| CSCAS and AIT-ADS baselines | `baselines/*.sh` | results in `results/` |
| Mining parameter sweeps | `mining_sweep/sweep_attribute_schema.sh` | |
| Mining setting selection (Check 1) | `paper/run_mining_setting_selection.sh`, `paper/run_check1_step5.sh` | `notebooks/01_mining_setting_selection.ipynb` |
| Rule precision gate (Check 2) | `paper/run_rule_precision_gate.sh` | `notebooks/02_rule_precision_gate.ipynb` |
| Signature leakage (Check 3) | `paper/run_signature_leakage.sh` | `notebooks/03_signature_leakage.ipynb` |
| Mining comparison and mini experiment | `scripts/system_eval/run_mining_mini_experiment.py`, `run_mining_comparison.py` | `notebooks/04_mining_mini_experiment.ipynb`, `06_mining_comparison.ipynb` |
| Grouping and token granularity (AIT-ADS) | `scripts/system_eval/run_grouping_token_grid.py`, `paper/run_mining_comparison_ait_ads.sh` | `notebooks/05_grouping_token_granularity.ipynb`, `07_mining_comparison_ait_ads.ipynb` |
| Mining budget and settings sensitivity | `paper/run_mining_budget_sweep.sh`, `paper/run_mining_settings_sweep.sh` | |
| Temporal decay, rolling walk-forward, drift monitor | `system_eval/run_temporal_decay.sh`, `run_rolling_walk_forward.sh`, `run_monitor_drift.sh`, `run_monitor_attached.sh` | `figures/plot_decay_timeline.py`, `plot_rule_validity.py` |
| Operational cost | `system_eval/run_sysops_cost_comparison.sh` | `figures/plot_accuracy_cost.py` |
| Synthetic drift | `system_eval/run_synthetic_drift.sh`, `paper/run_deepcase_synthetic_drift.sh` | `figures/plot_injected_drift.py` |
| DeepCASE comparison (CSCAS and AIT-ADS) | `paper/run_deepcase_*.sh` | `figures/plot_workload_recall.py` |
| AIT-ADS grouping comparison | `paper/run_ait_ads_grouping_comparison.sh` | `figures/plot_grouping_tradeoff.py` |

Run a wrapper from the repository root, for example:

```bash
bash src/alert_triage/shell-scripts/paper/run_rule_precision_gate.sh
```

Results are written to `artifacts/` and `results/`. The notebooks in
`src/alert_triage/notebooks/` read those outputs and produce the paper's tables.
The scripts in `src/alert_triage/figures/` draw the figures.

## Configuration

Experiment grids are YAML files in `src/alert_triage/configs/` (mining settings
and granularities), passed to the scripts through the `MINING_SETTINGS`
variable in the shell wrappers.

## External code

AlertBERT (alert embedding and grouping) is third-party code and is not
included in this repository. To use the AlertBERT grouping, clone the original
AlertBERT repository to `external/AlertBERT` and use its pretrained
checkpoints from `saved_models/`.
