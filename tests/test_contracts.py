"""Uji kontrak dan loader pada instance sintetis berbentuk 3W."""
import numpy as np
import pytest

from ewa.contracts import ALL_SENSORS, DROPPED_SENSORS, SENSORS_V0, check_prediction_frame
from ewa.data.audit import audit_instance, event_role
from ewa.data.loader import list_instances, make_timeline, read_instance
from ewa.mocks.synthetic import make_instance, proba_stream
from ewa.mocks.synthetic import make_timeline as synth_tl


def test_sensor_lists():
    assert len(ALL_SENSORS) == 27 and len(SENSORS_V0) == 27 - len(DROPPED_SENSORS) == 20


def test_roundtrip_parquet_audit_and_timeline(tmp_path):
    (tmp_path / "8").mkdir()
    p = tmp_path / "8" / "WELL-00099_20200101000000.parquet"
    make_instance(k=8).to_parquet(p)
    df = read_instance(p)
    tl = make_timeline(df["class"].to_numpy(), p.name, "WELL-00099", 8)
    assert (tl.t_transient, tl.t_steady) == (4200, 6000)
    row = audit_instance(str(p))
    assert row["pattern"] == "-1>0>108>8" and row["well"] == "WELL-00099" and row["gap_rows"] == 0
    assert row["miss::QBS"] == 1.0
    import pandas as pd
    assert event_role(pd.DataFrame([row])).iloc[0] == "lead_time"
    assert len(list_instances(tmp_path)) == 1


def test_prediction_contract_rejects_bad_frames():
    good = proba_stream(synth_tl())
    check_prediction_frame(good)
    with pytest.raises(AssertionError):
        check_prediction_frame(good.drop(columns=["p_event"]))
    bad = good.copy()
    bad.loc[0, "p_event"] = 1.5
    with pytest.raises(AssertionError):
        check_prediction_frame(bad)
    assert np.isfinite(good["t"]).all()
