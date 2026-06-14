#!/usr/bin/env python3
"""Generic buyer ZIP verification helper for digital-product launch gates.

Usage:
  python scripts/verify_buyer_zip.py /path/to/product.zip \
    --required BUYER-PACK-v0.2/00-START-HERE.md \
    --required READ-FIRST.txt \
    --blocked-prefix SELLER-KIT \
    --blocked-prefix PRODUCT-OPS \
    --blocked-prefix REPORTS

The script is intentionally conservative: it checks ZIP integrity, blocked
internal prefixes, required paths, risky claim phrases, legacy stack names, and
strict secret/token shapes. It does not replace gitleaks; run gitleaks too.
"""
from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path

DEFAULT_BLOCKED_PREFIXES = [
    "SELLER-KIT",
    "PRODUCT-OPS",
    "REPORTS",
    ".git/",
    "LAUNCH-OPS/",
]

RISKY_CLAIMS = re.compile(
    r"AI employee|replace staff|guaranteed revenue|passive income|passive-income|"
    r"fully autonomous|set it and forget it|no human needed|guaranteed income|"
    r"guaranteed saved hours",
    re.I,
)

STRICT_SECRET_SHAPES = re.compile(
    r"ghp_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
    r"sk-[A-Za-z0-9]{20,}|-----BEGIN (RSA |OPENSSH |EC |DSA )?PRIVATE KEY-----"
)

LEGACY_STACK_NAMES = re.compile(r"agent gateway|sandbox agent|legacy agent", re.I)

TEXT_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".html", ".css", ".js", ".py", ".sh"}


def read_text_from_zip(zf: zipfile.ZipFile, name: str) -> str:
    try:
        data = zf.read(name)
    except Exception:
        return ""
    try:
        return data.decode("utf-8", errors="ignore")
    except Exception:
        return ""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("zip_path", type=Path)
    parser.add_argument("--required", action="append", default=[])
    parser.add_argument("--blocked-prefix", action="append", default=[])
    args = parser.parse_args()

    blocked_prefixes = tuple(args.blocked_prefix or DEFAULT_BLOCKED_PREFIXES)
    failures: list[str] = []

    if not args.zip_path.is_file():
        print(f"FAIL missing_zip {args.zip_path}")
        return 2

    try:
        with zipfile.ZipFile(args.zip_path) as zf:
            bad_member = zf.testzip()
            if bad_member:
                failures.append(f"zip_integrity_bad_member={bad_member}")
            names = zf.namelist()
            blocked = [n for n in names if n.startswith(blocked_prefixes)]
            missing = [r for r in args.required if r not in names]

            if blocked:
                failures.append(f"blocked_internal_entries={len(blocked)} first={blocked[:10]}")
            if missing:
                failures.append(f"missing_required={missing}")

            claim_hits = []
            secret_hits = []
            legacy_hits = []
            for name in names:
                if Path(name).suffix.lower() not in TEXT_SUFFIXES:
                    continue
                text = read_text_from_zip(zf, name)
                if RISKY_CLAIMS.search(text):
                    claim_hits.append(name)
                if STRICT_SECRET_SHAPES.search(text):
                    secret_hits.append(name)
                if LEGACY_STACK_NAMES.search(text):
                    legacy_hits.append(name)

            if claim_hits:
                failures.append(f"risky_claim_hits={claim_hits[:20]}")
            if secret_hits:
                failures.append(f"strict_secret_shape_hits={secret_hits[:20]}")
            if legacy_hits:
                failures.append(f"legacy_stack_name_hits={legacy_hits[:20]}")

            print(f"entries {len(names)}")
            print(f"blocked_count {len(blocked)}")
            print(f"missing_required_count {len(missing)}")
            print(f"risky_claim_file_count {len(claim_hits)}")
            print(f"strict_secret_shape_file_count {len(secret_hits)}")
            print(f"legacy_stack_name_file_count {len(legacy_hits)}")
    except zipfile.BadZipFile:
        print("FAIL bad_zip_file")
        return 2

    if failures:
        print("FAIL")
        for failure in failures:
            print(failure)
        return 1

    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
