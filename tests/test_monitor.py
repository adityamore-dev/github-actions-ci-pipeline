import pytest

from src.monitoring.monitor import evaluate_system_health


def test_healthy_metrics():
    assert evaluate_system_health(40.0, 50.0) == "HEALTHY"


def test_warning_metrics():
    assert evaluate_system_health(75.0, 60.0) == "WARNING"


def test_critical_metrics():
    assert evaluate_system_health(90.0, 50.0) == "CRITICAL"


def test_invalid_metrics():
    with pytest.raises(ValueError):
        evaluate_system_health(-5.0, 50.0)
