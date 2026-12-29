#!/usr/bin/env bash
# Rebuild dist/ artifacts: strict single-file edition + installable skill ZIP.
# The ZIP is built deterministically (sorted entries, fixed timestamps) so
# rebuilding unchanged inputs produces byte-identical output — CI can diff it.
# Run from anywhere:  bash scripts/package.sh
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

python3 scripts/build-single-file.py

rm -f dist/ai-filmmaking-field-guide.zip
python3 - <<'PY'
import zipfile
from pathlib import Path

src = Path("ai-filmmaking-field-guide")
out = Path("dist/ai-filmmaking-field-guide.zip")
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
    for p in sorted(x for x in src.rglob("*") if x.is_file()):
        info = zipfile.ZipInfo(p.as_posix(), date_time=(1980, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        zf.writestr(info, p.read_bytes())
print(f"built {out} (deterministic zip)")
PY

echo "Packaged:"
ls -lh dist/
