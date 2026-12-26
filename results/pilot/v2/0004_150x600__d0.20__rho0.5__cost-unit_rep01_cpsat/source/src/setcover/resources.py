"""Coleta de recursos computacionais (CPU, RAM física, RSS e parâmetros alocados) no início do experimento."""

import ctypes
import importlib.metadata
import os
import platform
import sys
import time


class _MemoryStatusEx(ctypes.Structure):
    _fields_ = [
        ("dwLength", ctypes.c_ulong),
        ("dwMemoryLoad", ctypes.c_ulong),
        ("ullTotalPhys", ctypes.c_ulonglong),
        ("ullAvailPhys", ctypes.c_ulonglong),
        ("ullTotalPageFile", ctypes.c_ulonglong),
        ("ullAvailPageFile", ctypes.c_ulonglong),
        ("ullTotalVirtual", ctypes.c_ulonglong),
        ("ullAvailVirtual", ctypes.c_ulonglong),
        ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
    ]


class _ProcessMemoryCounters(ctypes.Structure):
    _fields_ = [
        ("cb", ctypes.c_ulong),
        ("PageFaultCount", ctypes.c_ulong),
        ("PeakWorkingSetSize", ctypes.c_size_t),
        ("WorkingSetSize", ctypes.c_size_t),
        ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
        ("QuotaPagedPoolUsage", ctypes.c_size_t),
        ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
        ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
        ("PagefileUsage", ctypes.c_size_t),
        ("PeakPagefileUsage", ctypes.c_size_t),
    ]


def get_memory_info():
    if os.name == "nt":
        try:
            stat = _MemoryStatusEx()
            stat.dwLength = ctypes.sizeof(stat)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat)):
                return {
                    "physical_ram_bytes": {"value": int(stat.ullTotalPhys), "missing_reason": None},
                    "available_ram_bytes_at_start": {"value": int(stat.ullAvailPhys), "missing_reason": None},
                    "memory_load_percent_at_start": int(stat.dwMemoryLoad),
                }
        except Exception as exc:
            return {
                "physical_ram_bytes": {"value": None, "missing_reason": f"win32_error: {exc}"},
                "available_ram_bytes_at_start": {"value": None, "missing_reason": f"win32_error: {exc}"},
            }
    return {
        "physical_ram_bytes": {"value": None, "missing_reason": "unsupported_platform"},
        "available_ram_bytes_at_start": {"value": None, "missing_reason": "unsupported_platform"},
    }


def get_peak_rss_bytes():
    if os.name == "nt":
        try:
            counters = _ProcessMemoryCounters()
            counters.cb = ctypes.sizeof(counters)
            k32 = ctypes.windll.kernel32
            k32.GetCurrentProcess.restype = ctypes.c_void_p
            handle = k32.GetCurrentProcess()
            fn = getattr(k32, "K32GetProcessMemoryInfo", None) or ctypes.windll.psapi.GetProcessMemoryInfo
            fn.argtypes = [ctypes.c_void_p, ctypes.POINTER(_ProcessMemoryCounters), ctypes.c_ulong]
            fn.restype = ctypes.c_bool
            if fn(handle, ctypes.byref(counters), counters.cb):
                return {"value": int(counters.PeakWorkingSetSize), "missing_reason": None}
            return {"value": None, "missing_reason": f"win32_last_error: {ctypes.GetLastError()}"}
        except Exception as exc:
            return {"value": None, "missing_reason": f"win32_error: {exc}"}
    return {"value": None, "missing_reason": "unsupported_platform"}


def capture_resources(*, workers=1, time_limit_s=None, memory_limit_mb=None, thread_vars=()):
    mem = get_memory_info()
    return {
        "captured_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "python": sys.version,
        "executable": sys.executable,
        "platform": platform.platform(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "logical_cpus": os.cpu_count(),
        "allocated_resources": {
            "workers": int(workers),
            "time_limit_s": float(time_limit_s) if time_limit_s is not None else None,
            "memory_limit_mb": float(memory_limit_mb) if memory_limit_mb is not None else None,
        },
        "thread_environment": {k: os.environ.get(k) for k in thread_vars},
        "clock": vars(time.get_clock_info("perf_counter")),
        "packages": {d.metadata["Name"]: d.version for d in importlib.metadata.distributions()},
        **mem,
    }
