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

"""Shared pytest fixtures for the geography-practice skill test suite."""
import sys
from pathlib import Path
from unittest.mock import MagicMock

import pytest

# the package is installed (pip install -e .), so its own modules (screen.py)
# import as they do on a device
import ovos_skill_geography_practice as _module  # noqa: E402
sys.modules["geographypractice_skill"] = _module  # the tests' own name for it

GeographyPractice = _module.GeographyPractice


@pytest.fixture
def skill(monkeypatch):
    s = GeographyPractice.__new__(GeographyPractice)
    s.log = MagicMock()
    s.skill_id = "ovos-skill-geography-practice.test"
    s.status = MagicMock()
    s._bus = MagicMock()
    monkeypatch.setattr(GeographyPractice, "lang", "en-us", raising=False)
    s.res_dir = str(Path(__file__).resolve().parents[1])
    s._lang_resources = {}
    s._voc_cache = {}  # needed by voc_match()/voc_list(), bypassed by __new__()
    # ovos-workshop >= 9.8 auto-registers entity files on load_lang(); needs
    # attributes that __new__() bypasses, and there are no entity files here
    monkeypatch.setattr(GeographyPractice, "_auto_register_entity_files", lambda *a, **k: None, raising=False)
    s._taught_countries = []  # normally set by initialize(), which __new__() bypasses
    return s
