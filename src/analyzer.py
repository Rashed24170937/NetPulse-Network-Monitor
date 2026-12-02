import statistics
from typing import List, Dict


def analyze_latencies(samples: List[float | None]) -> Dict[str, float | str]:
    """
    Calculates packet loss, average RTT, jitter, and detects latency anomalies.
    """
    total = len(samples)
    valid = [s for s in samples if s is not None]
    lost = total - len(valid)
    packet_loss = round((lost / total) * 100, 1) if total > 0 else 100.0

    if not valid:
        return {
            "avg_rtt": 0.0,
            "jitter": 0.0,
            "packet_loss": packet_loss,
            "status": "Offline / Unreachable",
        }

    avg_rtt = round(statistics.mean(valid), 2)
    jitter = round(statistics.stdev(valid), 2) if len(valid) > 1 else 0.0

    # Anomaly detection using Z-score on the latest sample
    status = "Healthy"
    if packet_loss > 20.0:
        status = "High Packet Loss"
    elif len(valid) >= 3 and jitter > 0:
        z_score = (valid[-1] - avg_rtt) / jitter
        if z_score > 2.0:
            status = "Anomaly Flagged (Spike)"

    return {
        "avg_rtt": avg_rtt,
        "jitter": jitter,
        "packet_loss": packet_loss,
        "status": status,
    }