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

"""Tests for the three quiz modes - listen_for_answer() and (where used)
the generator functions are mocked/patched so scoring/flow logic is
tested deterministically."""
from unittest.mock import MagicMock, patch


def _msg(**data):
    m = MagicMock()
    m.data = data
    return m


def test_quiz_capitals_all_correct(skill):
    skill.speak_dialog = MagicMock()
    skill.listen_for_answer = MagicMock(return_value="Paris")
    with patch("geographypractice_skill.random.choice", return_value="FRA"):
        skill.handle_quiz_capitals(_msg())
    correct_calls = [c for c in skill.speak_dialog.call_args_list if c[0][0] == "quiz_correct"]
    assert len(correct_calls) == 5
    final_call = skill.speak_dialog.call_args_list[-1]
    assert final_call == (("quiz_finished", {"correct": 5, "total": 5}), {})


def test_quiz_capitals_all_wrong(skill):
    skill.speak_dialog = MagicMock()
    skill.listen_for_answer = MagicMock(return_value="Nowhere")
    with patch("geographypractice_skill.random.choice", return_value="FRA"):
        skill.handle_quiz_capitals(_msg())
    final_call = skill.speak_dialog.call_args_list[-1]
    assert final_call == (("quiz_finished", {"correct": 0, "total": 5}), {})
    incorrect_calls = [c for c in skill.speak_dialog.call_args_list if c[0][0] == "quiz_incorrect_capital"]
    assert incorrect_calls[0] == (("quiz_incorrect_capital", {"country": "France", "capital": "Paris"}), {"wait": True})



def test_quiz_continents_all_correct(skill):
    skill.speak_dialog = MagicMock()
    skill.listen_for_answer = MagicMock(return_value="Africa")
    with patch("geographypractice_skill.random.choice", return_value="KEN"):
        skill.handle_quiz_continents(_msg())
    final_call = skill.speak_dialog.call_args_list[-1]
    assert final_call == (("quiz_finished", {"correct": 5, "total": 5}), {})


def test_quiz_continents_wrong_answer_names_the_right_one(skill):
    skill.speak_dialog = MagicMock()
    skill.listen_for_answer = MagicMock(return_value="Europe")
    with patch("geographypractice_skill.random.choice", return_value="KEN"):
        skill.handle_quiz_continents(_msg())
    incorrect_calls = [c for c in skill.speak_dialog.call_args_list if c[0][0] == "quiz_incorrect_continent"]
    assert incorrect_calls[0] == (("quiz_incorrect_continent", {"country": "Kenya", "continent": "Africa"}), {"wait": True})


def test_quiz_borders_true_question_correct_yes_answer(skill):
    skill.speak_dialog = MagicMock()
    skill.listen_for_answer = MagicMock(return_value="yes")
    with patch("geographypractice_skill.generate_border_question", return_value=("FRA", "DEU", True)):
        skill.handle_quiz_borders(_msg())
    correct_calls = [c for c in skill.speak_dialog.call_args_list if c[0][0] == "quiz_correct"]
    assert len(correct_calls) == 5


def test_quiz_borders_false_question_correct_no_answer(skill):
    skill.speak_dialog = MagicMock()
    skill.listen_for_answer = MagicMock(return_value="no")
    with patch("geographypractice_skill.generate_border_question", return_value=("FRA", "JPN", False)):
        skill.handle_quiz_borders(_msg())
    correct_calls = [c for c in skill.speak_dialog.call_args_list if c[0][0] == "quiz_correct"]
    assert len(correct_calls) == 5


def test_quiz_borders_wrong_yes_when_answer_is_no(skill):
    skill.speak_dialog = MagicMock()
    skill.listen_for_answer = MagicMock(return_value="yes")
    with patch("geographypractice_skill.generate_border_question", return_value=("FRA", "JPN", False)):
        skill.handle_quiz_borders(_msg())
    incorrect_calls = [c for c in skill.speak_dialog.call_args_list if c[0][0] == "quiz_incorrect_border_no"]
    assert incorrect_calls[0] == (("quiz_incorrect_border_no", {"country": "France", "other": "Japan"}), {"wait": True})


def test_quiz_borders_wrong_no_when_answer_is_yes(skill):
    skill.speak_dialog = MagicMock()
    skill.listen_for_answer = MagicMock(return_value="no")
    with patch("geographypractice_skill.generate_border_question", return_value=("FRA", "DEU", True)):
        skill.handle_quiz_borders(_msg())
    incorrect_calls = [c for c in skill.speak_dialog.call_args_list if c[0][0] == "quiz_incorrect_border_yes"]
    assert incorrect_calls[0] == (("quiz_incorrect_border_yes", {"country": "France", "other": "Germany"}), {"wait": True})


def test_quiz_borders_question_dialog_receives_both_country_names(skill):
    skill.speak_dialog = MagicMock()
    skill.listen_for_answer = MagicMock(return_value="yes")
    with patch("geographypractice_skill.generate_border_question", return_value=("FRA", "DEU", True)):
        skill.handle_quiz_borders(_msg())
    dialog_name = skill.listen_for_answer.call_args_list[0][1]["dialog"]
    data = skill.listen_for_answer.call_args_list[0][1]["data"]
    assert dialog_name == "quiz_question_border"
    assert data == {"country": "France", "other": "Germany"}
