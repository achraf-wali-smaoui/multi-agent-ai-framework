# Evidence-aware specialist coordinator

This independently written example combines bounded specialist scores while rejecting future, stale, nonfinite or invalid inputs. Each decision records accepted and rejected contributors; conflicting evidence may lead to abstention.

```text
timestamped specialist proposals → validate → weighted score → decision / abstain
```

Install with `python -m pip install .`, then run `python examples/demo.py` and `python -m unittest discover -s tests`. Confidence weights are user-provided, not calibrated probabilities. This deterministic demonstration is not an autonomous production system, and it does not implement XDTA's private orchestration.
