<img width="959" height="503" alt="Output" src="https://github.com/user-attachments/assets/6dbca386-5769-446f-a52b-c376171c068b" />
# NetPulse — Local Network Latency & Anomaly Monitor

A lightweight, Python-based network diagnostics and anomaly detection tool designed to monitor host availability, measure real-time latency jitter, and detect unusual port scanning or connection spikes across local subnets.

---

## 🎯 Problem & Motivation
Standard command-line tools like `ping` or `traceroute` provide isolated snapshots of network health, making it difficult to track intermittent packet drops, latency spikes, or unauthorized port probing over time. **NetPulse** bridges this gap by combining multi-threaded socket probing with statistical anomaly detection to log network behavior and generate structured diagnostic reports.

## ✨ Key Features
- **Multi-Host Concurrent Probing:** Uses Python's `concurrent.futures` to monitor multiple local/remote endpoints simultaneously without blocking.
- **Latency & Jitter Analytics:** Calculates rolling average RTT (Round-Trip Time), packet loss percentage, and jitter variance over configurable time windows.
- **Statistical Anomaly Detection:** Flags sudden latency surges or unexpected open-port changes using Z-score threshold analysis.
- **Automated Diagnostic Logs:** Exports structured session summaries in CSV/JSON formats for post-incident analysis or visualization.
- **CLI Dashboard:** Clean, color-coded terminal output displaying live host health status.

## 🛠️ Tech Stack & Core Concepts
- **Language:** Python 3.x
- **Networking & Concurrency:** `socket`, `subprocess`, `concurrent.futures`, `ipaddress`
- **Data & Metrics:** `statistics`, `csv`, `json`
- **Core CS Concepts Applied:** TCP/ICMP probing, multi-threading, sliding-window metrics, and threshold-based anomaly detection.

## 📊 Sample Benchmark / Observations
| Target Node | Probe Interval | Avg RTT (ms) | Jitter (ms) | Packet Loss | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Gateway (`192.168.1.1`) | 1.0s | 2.4 ms | 0.6 ms | 0.0% | Healthy |
| DNS (`8.8.8.8`) | 1.0s | 24.8 ms | 3.1 ms | 0.0% | Healthy |
| Test Local Node | 1.0s | 112.5 ms | 41.2 ms | 4.5% | Anomaly Flagged |

## 🚀 Getting Started

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/rashed24170937/NetPulse-Network-Monitor.git](https://github.com/rashed24170937/NetPulse-Network-Monitor.git)
   <img width="959" height="503" alt="Output" src="https://github.com/user-attachments/assets/451766e5-f6a2-4dd4-a3e6-178baff9735f" />

