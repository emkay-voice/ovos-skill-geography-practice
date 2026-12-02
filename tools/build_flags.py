# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Writes data/flags.json, the flags of the 194 countries, from
lipis/flag-icons (MIT - see CREDITS.md). A data-prep script, not part of the
shipped skill.

    python tools/build_flags.py <flag-icons checkout>

Every flag is its 4x3 SVG (viewBox 0 0 640 480) without the outer <svg>
tag, so a picture can place it with a transform; numbers are rounded to one
decimal (plenty at that size) and ids get the country's code in front, so
two flags in one picture never share an id.
"""
import json
import re
import sys
from pathlib import Path

from ovos_skill_geography import CORE_DATA

ROOT = Path(__file__).resolve().parents[1]


def _round(m):
    s = f"{float(m.group(0)):.1f}".rstrip("0").rstrip(".")
    return s[1:] if s.startswith("0.") else (s or "0")


def flag_body(path, prefix):
    s = Path(path).read_text(encoding="utf-8")
    s = re.sub(r"<\?xml.*?\?>|<!--.*?-->", "", s, flags=re.S)
    inner = re.sub(r"^\s*<svg[^>]*>|</svg>\s*$", "", s.strip(), flags=re.S)
    inner = re.sub(r"\d*\.\d{2,}", _round, inner)
    inner = re.sub(r'\bid="([^"]+)"', lambda m: f'id="{prefix}-{m.group(1)}"', inner)
    inner = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{prefix}-{m.group(1)})', inner)
    inner = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{prefix}-{m.group(1)}"', inner)
    inner = re.sub(r">\s+<", "><", inner)
    return re.sub(r"\s{2,}", " ", inner)


def main():
    source = Path(sys.argv[1]) / "flags" / "4x3"
    flags = {}
    for cca3, data in sorted(CORE_DATA.items()):
        path = source / f"{data['cca2'].lower()}.svg"
        if path.exists():
            flags[cca3] = flag_body(path, cca3.lower())
    out = {"_notes": ["Flags from lipis/flag-icons (MIT), 4x3, viewBox 0 0 640 480, without the <svg> tag.",
                      "Made by tools/build_flags.py."], **flags}
    path = ROOT / "data" / "flags.json"
    path.write_text(json.dumps(out, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
    print(f"{path.name}: {path.stat().st_size // 1024} kB, {len(flags)} flags, "
          f"missing {sorted(set(CORE_DATA) - set(flags))}")


if __name__ == "__main__":
    main()
