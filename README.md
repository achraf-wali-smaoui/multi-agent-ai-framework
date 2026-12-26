# Evidence-aware specialist coordinator

Combine bounded specialist scores while rejecting future, stale, nonfinite or invalid inputs. Each decision records accepted and rejected contributors; conflicting evidence may lead to abstention.

```text
timestamped specialist proposals → validate → weighted score → decision / abstain
```

Run with Python 3.10 or newer:

```sh
python -m pip install .
python examples/demo.py
python -m unittest discover -s tests
```

The example combines two proposals with a confidence-weighted score of 0.6 and excludes one stale proposal. A score above the positive threshold or below the negative threshold produces a decision; exactly at either threshold, the coordinator abstains. It also abstains when too few valid specialists remain.

Use the same integer clock for `issued_at`, `now`, and `max_age`. Supply only packets already received at decision time: the coordinator checks issuance time, not delivery or identity. Confidence values are weights supplied by callers, not calibrated probabilities. See [Kuncheva's classifier-combination overview](https://doi.org/10.1002/9781118914564) for background on score fusion; this implementation is a deterministic example, not a learned ensemble.
