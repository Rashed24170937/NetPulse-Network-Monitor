import argparse
import csv
import os
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from typing import Dict, List

from rich.console import Console
from rich.table import Table

from analyzer import analyze_latencies
from prober import measure_tcp_latency

console = Console()


def save_report(results: Dict[str, Dict], output_dir: str = "logs") -> str:
    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = os.path.join(output_dir, f"netpulse_report_{timestamp}.csv")

    with open(filepath, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Target", "Avg RTT (ms)", "Jitter (ms)", "Packet Loss (%)", "Status"])
        for host, metrics in results.items():
            writer.writerow([
                host,
                metrics["avg_rtt"],
                metrics["jitter"],
                metrics["packet_loss"],
                metrics["status"],
            ])
    return filepath


def run_monitor(targets: List[str], port: int, rounds: int, interval: float) -> None:
    history: Dict[str, List[float | None]] = {host: [] for host in targets}
    console.print(f"\n[bold cyan]Starting NetPulse Monitor[/bold cyan] on port {port} ({rounds} rounds)...\n")

    for r in range(1, rounds + 1):
        with ThreadPoolExecutor(max_workers=len(targets)) as executor:
            futures = {executor.submit(measure_tcp_latency, host, port): host for host in targets}
            for future in futures:
                host = futures[future]
                latency = future.result()
                history[host].append(latency)

        console.print(f"[dim]Round {r}/{rounds} completed.[/dim]")
        if r < rounds:
            time.sleep(interval)

    table = Table(title="NetPulse Diagnostic Summary")
    table.add_column("Target Host", style="bold")
    table.add_column("Avg RTT (ms)", justify="right")
    table.add_column("Jitter (ms)", justify="right")
    table.add_column("Packet Loss", justify="right")
    table.add_column("Status")

    final_results = {}
    for host, samples in history.items():
        metrics = analyze_latencies(samples)
        final_results[host] = metrics
        status_style = "green" if metrics["status"] == "Healthy" else "bold red"
        table.add_row(
            host,
            f"{metrics['avg_rtt']} ms",
            f"{metrics['jitter']} ms",
            f"{metrics['packet_loss']}%",
            f"[{status_style}]{metrics['status']}[/{status_style}]",
        )

    console.print("\n", table)
    report_path = save_report(final_results)
    console.print(f"\n[bold green]Report saved to:[/bold green] {report_path}\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="NetPulse Local Network Latency & Anomaly Monitor")
    parser.add_argument(
        "--targets",
        nargs="+",
        default=["8.8.8.8", "1.1.1.1", "github.com"],
        help="List of IP addresses or hostnames to monitor",
    )
    parser.add_argument("--port", type=int, default=443, help="TCP port to probe (default: 443)")
    parser.add_argument("--rounds", type=int, default=5, help="Number of probe rounds (default: 5)")
    parser.add_argument("--interval", type=float, default=1.0, help="Seconds between rounds (default: 1.0)")

    args = parser.parse_args()
    run_monitor(args.targets, args.port, args.rounds, args.interval)