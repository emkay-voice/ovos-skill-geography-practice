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

"""The quiz on the screen: maps, flags, the answer and the score - and that
nothing is shown without a screen."""
import base64
import xml.etree.ElementTree as ET
from unittest.mock import MagicMock

import pytest

from ovos_skill_geography import ALL_COUNTRY_CODES
from ovos_skill_geography_practice import flag, flag_svg, generate_country_questions
from ovos_skill_geography_practice import screen as screen_mod


def _msg(**data):
    m = MagicMock()
    m.data = data
    return m


@pytest.fixture
def gui(skill, monkeypatch):
    gui = MagicMock()
    gui.connected = True
    monkeypatch.setattr(type(skill), "gui", gui, raising=False)
    monkeypatch.setattr(type(skill), "settings", {}, raising=False)
    monkeypatch.setattr(screen_mod, "RELEASE_AFTER", 0)
    skill.speak_dialog = MagicMock()
    skill.speak = MagicMock()
    return gui


def pictures(gui):
    out = []
    for c in gui.__setitem__.call_args_list:
        if c.args[0] == "image":
            picture = base64.b64decode(c.args[1].split(",", 1)[1]).decode()
            ET.fromstring(picture)  # every picture is well-formed
            out.append(picture)
    return out


def test_every_country_has_a_flag():
    missing = [c for c in ALL_COUNTRY_CODES if not flag_svg(c)]
    assert not missing


def test_flags_are_well_formed_on_their_own():
    for c in ("DNK", "SRB", "BRA", "USA", "NPL"):
        ET.fromstring(screen_mod.svg(flag(c, 10, 10, 200)))


def test_capitals_quiz_shows_the_country_then_the_capital(skill, gui, monkeypatch):
    monkeypatch.setattr("ovos_skill_geography_practice.random.choice", lambda seq: "FRA")
    skill.listen_for_answer = MagicMock(return_value="paris")
    skill.handle_quiz_capitals(_msg())
    shown = pictures(gui)
    assert len(shown) == 11  # five questions, five answers, the score
    assert ">France<" in shown[0] and ">Paris<" not in shown[0]
    assert ">Paris<" in shown[1]
    assert "5 / 5" in shown[-1]
    gui.release.assert_called_once()


def test_map_quiz_finds_the_country_in_an_answer(skill, gui, monkeypatch):
    monkeypatch.setattr("ovos_skill_geography_practice.generate_country_questions",
                        lambda n: ["FRA", "DEU", "ITA", "ESP", "DNK"])
    answers = iter(["it's France", "germany", "I think Italy", "Portugal", "denmark"])
    skill.listen_for_answer = MagicMock(side_effect=lambda *a, **k: next(answers))
    skill.handle_quiz_map(_msg())
    final = skill.speak_dialog.call_args_list[-1]
    assert final.args == ("quiz_finished", {"correct": 4, "total": 5})
    shown = pictures(gui)
    assert ">France<" not in shown[0]  # the question doesn't name it
    assert ">France<" in shown[1]


def test_flag_quiz(skill, gui, monkeypatch):
    monkeypatch.setattr("ovos_skill_geography_practice.generate_country_questions",
                        lambda n: ["BRA"] * 5)
    skill.listen_for_answer = MagicMock(return_value="brazil")
    skill.handle_quiz_flags(_msg())
    assert skill.speak_dialog.call_args_list[-1].args == ("quiz_finished", {"correct": 5, "total": 5})


@pytest.mark.parametrize("handler", ["handle_quiz_map", "handle_quiz_flags"])
def test_map_and_flag_quizzes_need_a_screen(skill, monkeypatch, handler):
    gui = MagicMock()
    gui.connected = False
    monkeypatch.setattr(type(skill), "gui", gui, raising=False)
    monkeypatch.setattr(type(skill), "settings", {}, raising=False)
    skill.speak_dialog = MagicMock()
    skill.listen_for_answer = MagicMock()
    getattr(skill, handler)(_msg())
    skill.speak_dialog.assert_called_once_with("needs_screen")
    skill.listen_for_answer.assert_not_called()


def test_border_answer_shows_both_countries(skill, gui, monkeypatch):
    monkeypatch.setattr("ovos_skill_geography_practice.generate_border_question",
                        lambda country_codes=None: ("AUT", "CHE", True))
    skill.listen_for_answer = MagicMock(return_value="yes")
    skill.voc_match = MagicMock(side_effect=lambda u, v: v == "yes")
    skill.handle_quiz_borders(_msg())
    shown = pictures(gui)
    assert "Austria" in shown[0] and "Switzerland" in shown[0]


def test_teaching_shows_the_region_then_each_country(skill, gui):
    skill.listen_for_answer = MagicMock(return_value="next")
    skill.voc_match = MagicMock(return_value=False)
    skill.handle_teach_me(_msg(region="Northern Europe"))
    shown = pictures(gui)
    assert len(shown) == 1 + len(skill._taught_countries)


def test_country_questions_are_different_countries():
    picked = generate_country_questions(5)
    assert len(set(picked)) == 5


def test_nothing_is_shown_with_pictures_turned_off(skill, monkeypatch):
    gui = MagicMock()
    gui.connected = True
    monkeypatch.setattr(type(skill), "gui", gui, raising=False)
    monkeypatch.setattr(type(skill), "settings", {"show_pictures": False}, raising=False)
    skill.speak_dialog = MagicMock()
    skill.listen_for_answer = MagicMock(return_value="paris")
    skill.handle_quiz_capitals(_msg())
    gui.show_page.assert_not_called()
    assert skill.listen_for_answer.call_count == 5
