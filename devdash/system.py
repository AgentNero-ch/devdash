"""System metrics collector using psutil."""

from __future__ import annotations

import platform
import time
from dataclasses import dataclass
from datetime import datetime

import psutil


@dataclass
class SystemInfo:
    hostname: str
    os_name: str
    os_version: str
    arch: str
    uptime: str
    cpu_percent: float
    cpu_count: int
    ram_total: float
    ram_used: float
    ram_percent: float
    disk_total: float
    disk_used: float
    disk_percent: float
    net_sent: float
    net_recv: float
    load_avg: tuple[float, float, float]
    process_count: int
    boot_time: str


def _bytes_to_gb(b: float) -> float:
    return round(b / (1024**3), 1)


def _bytes_to_mb(b: float) -> float:
    return round(b / (1024**2), 1)


def _format_uptime(seconds: float) -> str:
    days = int(seconds // 86400)
    hours = int((seconds % 86400) // 3600)
    mins = int((seconds % 3600) // 60)
    if days > 0:
        return f"{days}d {hours}h {mins}m"
    if hours > 0:
        return f"{hours}h {mins}m"
    return f"{mins}m"


def get_system_info() -> SystemInfo:
    mem = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    net = psutil.net_io_counters()
    boot = psutil.boot_time()
    uptime_sec = time.time() - boot
    load = psutil.getloadavg() if hasattr(psutil, "getloadavg") else (0.0, 0.0, 0.0)

    return SystemInfo(
        hostname=platform.node(),
        os_name=platform.system(),
        os_version=platform.release(),
        arch=platform.machine(),
        uptime=_format_uptime(uptime_sec),
        cpu_percent=psutil.cpu_percent(interval=0.5),
        cpu_count=psutil.cpu_count(logical=True),
        ram_total=_bytes_to_gb(mem.total),
        ram_used=_bytes_to_gb(mem.used),
        ram_percent=mem.percent,
        disk_total=_bytes_to_gb(disk.total),
        disk_used=_bytes_to_gb(disk.used),
        disk_percent=disk.percent,
        net_sent=_bytes_to_mb(net.bytes_sent),
        net_recv=_bytes_to_mb(net.bytes_recv),
        load_avg=tuple(round(x, 2) for x in load),
        process_count=len(psutil.pids()),
        boot_time=datetime.fromtimestamp(boot).strftime("%Y-%m-%d %H:%M"),
    )
