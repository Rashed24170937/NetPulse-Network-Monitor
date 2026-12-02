import socket
import time


def measure_tcp_latency(host: str, port: int = 80, timeout: float = 2.0) -> float | None:
    """
    Measures TCP connection latency to a target host and port in milliseconds.
    Returns None if the connection fails or times out.
    """
    start_time = time.perf_counter()
    try:
        with socket.create_connection((host, port), timeout=timeout):
            end_time = time.perf_counter()
            return round((end_time - start_time) * 1000, 2)
    except (socket.timeout, OSError):
        return None