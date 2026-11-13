"""Run logs: every command writes logs/<YYYY-MM-DD_HH-MM-SS>_<what>.log and a row in logs/index.csv.

The .log file captures everything the run prints (stdout and stderr, including tracebacks), with a header holding the
command, arguments, model, git commit and output locations, and a footer with the status and duration.
Per-call details (full prompts, replies, reasoning, token usage) stay in each step's own output folder; the header
points to it.

    from idbench import logs
    logs.start("generate_w_006_claude-fable-5-2", model=..., outputs=...)
"""

from __future__ import annotations

import atexit
import csv
import json
import os
import platform
import re
import signal
import subprocess
import sys
import threading
import time
import traceback
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOGS = ROOT / "logs"
_state: dict = {}


class _Tee:
    """Write to the console and the log file; safe across threads."""

    def __init__(self, console, fh, lock):
        self.console, self.fh, self.lock = console, fh, lock

    def write(self, s):
        with self.lock:
            self.console.write(s)
            self.fh.write(s)
        return len(s)

    def flush(self):
        with self.lock:
            self.console.flush()
            self.fh.flush()

    def isatty(self):
        return False

    def fileno(self):
        return self.console.fileno()


def _git() -> str:
    try:
        commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True,
                                text=True, timeout=5).stdout.strip()
        dirty = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True,
                               timeout=5).stdout.strip()
        return f"{commit}{' (uncommitted changes)' if dirty else ''}" if commit else "no git"
    except Exception:
        return "unknown"


def _command() -> str:
    """The command as typed: `python -m idbench.x ...` for modules, `python script.py ...` otherwise."""
    spec = getattr(sys.modules.get("__main__"), "__spec__", None)
    head = ["python", "-m", spec.name] if spec and spec.name else ["python", sys.argv[0]]
    return " ".join(head + sys.argv[1:])


def slug(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "-", s).strip("-")[:120]


def start(what: str, **meta) -> Path:
    """Start logging this process. `what` names what the run creates; meta goes into the header."""
    if _state:
        return _state["path"]
    LOGS.mkdir(exist_ok=True)
    t0 = datetime.now()
    path = LOGS / f"{t0.strftime('%Y-%m-%d_%H-%M-%S')}_{slug(what)}.log"
    fh = open(path, "a", buffering=1, encoding="utf-8")
    header = {
        "what": what,
        "started": t0.isoformat(timespec="seconds"),
        "command": _command(),
        "cwd": os.getcwd(),
        "python": f"{platform.python_version()} ({sys.executable})",
        "host": platform.node(),
        "git": _git(),
        **meta,
    }
    fh.write("=" * 100 + "\n")
    for k, v in header.items():
        fh.write(f"{k:>10}: {v if isinstance(v, str) else json.dumps(v, default=str)}\n")
    fh.write("=" * 100 + "\n")
    lock = threading.Lock()
    sys.stdout = _Tee(sys.__stdout__, fh, lock)
    sys.stderr = _Tee(sys.__stderr__, fh, lock)
    _state.update(path=path, fh=fh, t0=time.time(), started=header["started"], what=what,
                  command=header["command"], status="finished", meta=meta)

    hook = sys.excepthook

    def _excepthook(tp, val, tb):
        _state["status"] = f"error: {tp.__name__}: {val}"
        fh.write("".join(traceback.format_exception(tp, val, tb)))
        hook(tp, val, tb)

    sys.excepthook = _excepthook
    atexit.register(_finish)

    def _on_signal(signum, frame):  # Ctrl-C or kill: record it, then exit so the footer is written
        _state["status"] = f"interrupted ({signal.Signals(signum).name})"
        raise SystemExit(128 + signum)

    if threading.current_thread() is threading.main_thread():
        for sig in (signal.SIGINT, signal.SIGTERM):
            signal.signal(sig, _on_signal)
    print(f"[log] {path}")
    return path


def note(**fields):
    """Add key results to the footer and index (e.g. passed=True, n_stories=125)."""
    _state.setdefault("results", {}).update(fields)


def _finish():
    if not _state or _state.get("closed"):
        return
    _state["closed"] = True
    secs = round(time.time() - _state["t0"], 1)
    results = _state.get("results", {})
    fh = _state["fh"]
    fh.write("=" * 100 + "\n")
    fh.write(f"    status: {_state['status']}\n  duration: {secs}s\n")
    if results:
        fh.write(f"   results: {json.dumps(results, default=str)}\n")
    fh.write(f"  finished: {datetime.now().isoformat(timespec='seconds')}\n")
    sys.stdout, sys.stderr = sys.__stdout__, sys.__stderr__
    fh.close()
    index = LOGS / "index.csv"
    new = not index.exists()
    with open(index, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["started", "what", "status", "seconds", "results", "command", "log_file"])
        w.writerow([_state["started"], _state["what"], _state["status"], secs, json.dumps(results, default=str),
                    _state["command"], _state["path"].name])


def interrupted():
    """Mark the run as interrupted (call from a KeyboardInterrupt handler)."""
    _state["status"] = "interrupted"
