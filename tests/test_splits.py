"""Uji split: tidak ada sumur di dua fold, fold dalam tidak menyentuh fold uji."""
import numpy as np
import pandas as pd
import pytest

from ewa.splits.grouped import check_no_leak, inner_folds, make_grouped_folds


def _wells(n=20, seed=0):
    rng = np.random.default_rng(seed)
    return pd.DataFrame({"k1": rng.integers(0, 3, n), "k8": rng.integers(0, 2, n),
                         "normal_days": rng.random(n) * 5}, index=[f"W{i:02d}" for i in range(n)])


def test_every_well_in_exactly_one_fold():
    folds = make_grouped_folds(_wells(), n_folds=5, seed=0, n_restarts=200)
    assert set(folds.unique()) == set(range(5)) and folds.index.is_unique


def test_split_is_reproducible():
    a = make_grouped_folds(_wells(), seed=3, n_restarts=100)
    b = make_grouped_folds(_wells(), seed=3, n_restarts=100)
    assert a.equals(b)


def test_inner_folds_exclude_test_wells():
    folds = make_grouped_folds(_wells(), seed=0, n_restarts=100)
    inner = inner_folds(folds, outer=2)
    assert not set(inner.index) & set(folds.index[folds == 2])


def test_leak_check_catches_duplicated_well():
    good = pd.DataFrame({"well": ["A", "A", "B"], "fold": [0, 0, 1]})
    check_no_leak(good)
    with pytest.raises(AssertionError):
        check_no_leak(pd.DataFrame({"well": ["A", "A"], "fold": [0, 1]}))
