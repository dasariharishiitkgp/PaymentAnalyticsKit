import pandas as pd
import pytest
from payment_analytics.synthetic import generate, COLUMNS
from payment_analytics.metrics import summarize, decline_breakdown, retry_breakdown

def test_known_metrics():
    d = pd.DataFrame([('a',1,100,'web',True,''),('b',1,100,'web',False,'funds'),('b',2,100,'web',True,''),('c',1,100,'web',False,'funds')],columns=COLUMNS)
    m = summarize(d)
    assert m['attempt_approval_rate'] == .5
    assert m['first_attempt_approval_rate'] == pytest.approx(1/3)
    assert m['eventual_approval_rate'] == pytest.approx(2/3)
    assert m['retry_recovery_rate'] == 1
    assert decline_breakdown(d)['count'].sum() == 2
    assert retry_breakdown(d).attempts.sum() == 4

def test_reproducible():
    pd.testing.assert_frame_equal(generate(50,1),generate(50,1))
    assert summarize(generate(50))['intents'] == 50

def test_empty():
    assert summarize(generate(0))['attempt_approval_rate'] == 0

def test_duplicate():
    d = generate(1)
    with pytest.raises(ValueError):
        summarize(pd.concat([d,d]))

def test_invalid_count():
    with pytest.raises(ValueError):
        generate(-1)
