#!/usr/bin/env python3
"""
File Integrity Verification System
A beginner-friendly Cyber Analyst project using SHA-256 hashing.
Uses only Python standard-library modules.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import logging
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_TARGET = ROOT / "sample_data"
DEFAULT_BASELINE = ROOT / "baseline.json"
LOG_FILE = ROOT / "integrity.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

def sha256_file(path: Path) -> str:
    """Return the SHA-256 digest of a file, reading it in small blocks."""
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for block in iter(lambda: file.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()

def collect_hashes(target: Path) -> dict:
    """Hash every regular file under target, using relative paths as keys."""
    result = {}
    for path in sorted(target.rglob("*")):
        if path.is_file():
            result[str(path.relative_to(target))] = {
                "sha256": sha256_file(path),
                "size_bytes": path.stat().st_size,
            }
    return result

def save_baseline(target: Path, baseline_path: Path) -> dict:
    if not target.exists() or not target.is_dir():
        raise FileNotFoundError(f"Target folder not found: {target}")
    records = collect_hashes(target)
    payload = {
        "tool": "File Integrity Verification System",
        "algorithm": "SHA-256",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "target_folder": str(target.resolve()),
        "files": records,
    }
    baseline_path.write_text(json.dumps(payload, indent=4), encoding="utf-8")
    logging.info("Baseline created for %s (%d files)", target, len(records))
    return records

def verify_files(target: Path, baseline_path: Path) -> dict:
    if not baseline_path.exists():
        raise FileNotFoundError("Baseline not found. Run the 'baseline' command first.")
    if not target.exists() or not target.is_dir():
        raise FileNotFoundError(f"Target folder not found: {target}")

    baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
    expected = baseline.get("files", {})
    current = collect_hashes(target)

    modified, missing, added = [], [], []
    for name, old in expected.items():
        if name not in current:
            missing.append(name)
        elif current[name]["sha256"] != old["sha256"]:
            modified.append(name)
    for name in current:
        if name not in expected:
            added.append(name)

    result = {"modified": modified, "missing": missing, "added": added,
              "unchanged": sorted(set(expected) & set(current) - set(modified))}
    logging.info("Verification completed: modified=%d missing=%d added=%d",
                 len(modified), len(missing), len(added))
    return result

def print_result(result: dict) -> None:
    print("\n========== INTEGRITY VERIFICATION REPORT ==========")
    print(f"Unchanged files : {len(result['unchanged'])}")
    print(f"Modified files  : {len(result['modified'])}")
    print(f"Missing files   : {len(result['missing'])}")
    print(f"New files       : {len(result['added'])}")
    for label in ("modified", "missing", "added"):
        if result[label]:
            print(f"\n{label.upper()}:")
            for name in result[label]:
                print(f"  - {name}")
    status = "PASS - No integrity changes detected" if not any(
        result[k] for k in ("modified", "missing", "added")
    ) else "WARNING - Integrity changes detected"
    print(f"\nSTATUS: {status}")
    print("===================================================\n")

def main():
    parser = argparse.ArgumentParser(
        description="Create a SHA-256 baseline and verify file integrity."
    )
    parser.add_argument("command", choices=["baseline", "verify"],
                        help="'baseline' stores current hashes; 'verify' compares them.")
    parser.add_argument("--target", type=Path, default=DEFAULT_TARGET,
                        help="Folder to monitor (default: sample_data)")
    parser.add_argument("--baseline-file", type=Path, default=DEFAULT_BASELINE,
                        help="Path to baseline JSON file")
    args = parser.parse_args()

    try:
        if args.command == "baseline":
            records = save_baseline(args.target, args.baseline_file)
            print(f"Baseline created successfully: {args.baseline_file}")
            print(f"Files recorded: {len(records)}")
            print("Hash algorithm: SHA-256")
        else:
            print_result(verify_files(args.target, args.baseline_file))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}")
        raise SystemExit(1)

if __name__ == "__main__":
    main()
