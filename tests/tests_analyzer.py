import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from analyzer import analyze_latencies


def test_healthy_samples():
    result = analyze_latencies([20.0, 21.0, 19.5, 20.5])
    assert result["packet_loss"] == 0.0
    assert result["status"] == "Healthy"


def test_anomaly_spike():
    result = analyze_latencies([10.0, 10.5, 10.2, 10.1, 95.0])
    assert "Anomaly" in result["status"]


def test_all_packets_lost():
    result = analyze_latencies([None, None, None])
    assert result["packet_loss"] == 100.0
    assert result["status"] == "Offline / Unreachable"