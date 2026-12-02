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

"""
Interactive geography quizzes (capitals, continents, country
borders) across the 194 independent UN member states.

This skill is QUIZ ONLY - facts ("what is the capital of France") are
ovos-skill-geography's job, which this package depends on directly
for its data and name-lookup functions (CORE_DATA, resolve_country(),
country_name(), etc) rather than duplicating them, the same
relationship ovos-skill-unit-practice has with ovos-skill-convert.
See that package's README/DEVELOPMENT.md for the data sourcing and
the "why fixed intents, not Common Query" reasoning.

See README.md for the full feature list and DEVELOPMENT.md for the
architecture (including why the border quiz is yes/no, not
open-ended).
"""

import json
import random

import functools
import threading
from pathlib import Path

from ovos_bus_client.message import Message
from ovos_bus_client.session import SessionManager
from ovos_workshop.skills import OVOSSkill
from ovos_workshop.decorators import intent_handler

from ovos_skill_geography import (
    CORE_DATA,
    ALL_COUNTRY_CODES,
    resolve_country,
    country_name,
    capital_entry,
    region_name,
    resolve_area,
    countries_in_area,
    render_country_overview,
)
from ovos_skill_geography.maps import area_map, capital_point, country_map, world_map

from .screen import QuizScreen, text, BLUE, GREEN, WHITE

NUM_QUIZ_QUESTIONS = 5
# Cap on how many countries a single "teach me about {region}" round
# recites - Europe alone has ~44 countries, and reciting all of them
# in one go would be a very long, low-value monologue. 10 mirrors
# ovos-skill-math-practice's table size (a times table is 10 rows).
TEACH_MAX_COUNTRIES = 10


def generate_border_question(country_codes=None):
    """Returns (cca3, other_cca3, is_true_border) for a yes/no border
    question. Half true (a real neighbor), half false (a country that
    does NOT border it) - constructed, not guessed: the false case is
    sampled from every country that ISN'T in the true country's own
    borders list, so it can never accidentally produce a false
    negative. A country with zero borders (e.g. an island nation)
    always gets a false-pair question, since it has no true pairs to
    draw from. `country_codes` restricts which country the question
    is ABOUT (for deterministic testing) - the candidate pool for
    'other' always searches the full ALL_COUNTRY_CODES regardless, so
    restricting to a single country never starves that search."""
    codes = country_codes if country_codes is not None else ALL_COUNTRY_CODES
    cca3 = random.choice(codes)
    borders = CORE_DATA[cca3]["borders"]
    ask_true = bool(borders) and random.choice([True, False])
    if ask_true:
        other = random.choice(borders)
        return cca3, other, True
    candidates = [c for c in ALL_COUNTRY_CODES if c != cca3 and c not in borders]
    other = random.choice(candidates)
    return cca3, other, False


def generate_country_questions(count):
    """`count` different countries for the map and flag quizzes, bigger
    countries a little more often - a quiz of only Tuvalu and Nauru is no
    fun - but every country can come up."""
    weights = [1 + min(CORE_DATA[c].get("area") or 0, 2_000_000) / 400_000 for c in ALL_COUNTRY_CODES]
    picked = []
    while len(picked) < min(count, len(ALL_COUNTRY_CODES)):
        c = random.choices(ALL_COUNTRY_CODES, weights)[0]
        if c not in picked:
            picked.append(c)
    return picked


_FLAGS = None


def flag_svg(cca3):
    """The country's flag (data/flags.json, from lipis/flag-icons) as the
    inside of a 640 x 480 picture, or None."""
    global _FLAGS
    if _FLAGS is None:
        try:
            _FLAGS = json.loads((Path(__file__).resolve().parent / "data" / "flags.json")
                                .read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _FLAGS = {}
    return _FLAGS.get(cca3)


def flag(cca3, x, y, w):
    """The flag `w` wide with its top left corner at x, y, framed."""
    inner = flag_svg(cca3)
    if not inner:
        return ""
    h = w * 0.75
    s = w / 640
    return (f'<g transform="translate({x:.1f} {y:.1f})"><g transform="scale({s:.4f})">{inner}</g>'
            f'<rect width="{w:.1f}" height="{h:.1f}" rx="4" stroke="#666" stroke-width="2" fill="none"/></g>')


class QuizStopped(Exception):
    """Raised inside a quiz or lesson once "stop" was requested for its
    session, so the question loop ends instead of asking the next one."""


class QuizAbandoned(Exception):
    """Raised when a question gets no answer (silence, timeout or
    "cancel"), so the quiz ends instead of asking the next question.
    Nobody is there to answer it, and on ovos-workshop 7.x every
    unanswered get_response() holds one of ovos-core's bus threads."""


# How many silent listening windows get_response() allows before it
# gives up and returns None (it listens again in between, without
# repeating the question). ovos-workshop's default, -1, never gives up
# on 7.x, which stable/testing still ship (fixed in 9.x by
# ovos-workshop#514). 2 = one extra chance for a slow answer.
ASK_RETRIES = 2


def _session_id(message):
    try:
        return SessionManager.get(message).session_id
    except Exception:  # no usable session in the message
        return "default"


def stoppable(handler):
    """Marks an intent handler as stoppable: while it runs, can_stop()
    answers True for its session, and a stop for that session makes the
    next (or current) question end the handler quietly."""
    @functools.wraps(handler)
    def wrapper(self, message):
        sid = _session_id(message)
        state = self._stop_state()
        state["active"].add(sid)
        state["requested"].discard(sid)
        state["local"].sid = sid
        try:
            return handler(self, message)
        except QuizStopped:
            self.log.info(f"stopped in session {sid}")
        except QuizAbandoned:
            self.log.info(f"no answer, ending in session {sid}")
            self.speak_dialog("quiz_no_answer")
        finally:
            screen = self.__dict__.get("_screen")
            if screen is not None:
                screen.end()
            state["active"].discard(sid)
            state["requested"].discard(sid)
            state["local"].sid = None
    return wrapper


class GeographyPractice(OVOSSkill):


    # ------------------------------------------------------------------
    # Stop support (session-scoped)
    # ------------------------------------------------------------------

    def _stop_state(self):
        state = self.__dict__.get("_stop_state_data")
        if state is None:
            state = {"active": set(), "requested": set(), "local": threading.local()}
            self.__dict__["_stop_state_data"] = state
        return state

    def _raise_if_stopped(self):
        state = self._stop_state()
        sid = getattr(state["local"], "sid", None)
        if sid is not None and sid in state["requested"]:
            raise QuizStopped()

    def _ask(self, *args, end_on_no_answer=True, **kwargs):
        """get_response() that ends the quiz/lesson once stop was
        requested - before asking, and after the (then aborted) wait.

        Listens at most ASK_RETRIES times for an answer, and when
        there is still none (or the user said "cancel"),
        ends the quiz via QuizAbandoned instead of asking the next
        question. end_on_no_answer=False is for prompts where silence
        means "go on" (continue_teaching_prompt)."""
        kwargs.setdefault("num_retries", ASK_RETRIES)
        self._raise_if_stopped()
        response = self.get_response(*args, **kwargs)
        self._raise_if_stopped()
        if response is None and end_on_no_answer:
            raise QuizAbandoned()
        return response

    def can_stop(self, message) -> bool:
        return _session_id(message) in self._stop_state()["active"]

    def stop_session(self, session) -> bool:
        state = self._stop_state()
        if session.session_id in state["active"]:
            state["requested"].add(session.session_id)
            # End a get_response() that is waiting right now. Setting the
            # response to None (what workshop does after a successful stop)
            # is not enough on ovos-workshop 7.x: the wait loop keeps going.
            # abort_question is the supported way on 7.x and 9.x alike.
            self.bus.emit(Message("mycroft.skills.abort_question",
                                  {"skill_id": self.skill_id},
                                  {"session": session.serialize(),
                                   "skill_id": self.skill_id}))
            # ovos-workshop 7.x: after the wait is aborted, get_response()
            # keeps polling its validated answer, which is still [] - so it
            # never returns. None is what workshop itself sets on "cancel".
            validated = getattr(self, "_OVOSSkill__validated_responses", None)
            if isinstance(validated, dict):
                validated[session.session_id] = None
            return True
        return False

    def initialize(self):
        # Session-only, not persisted across restarts - same
        # deliberate v1 scoping choice as ovos-skill-math-practice's
        # _taught_facts (see its README "Shared pattern: teach-then-
        # practice").
        self._taught_countries = []

    # ------------------------------------------------------------------
    # The screen (screen.py): the country on a map, its flag, the answer
    # and the score. Every picture is optional - without a screen the quiz
    # is the same.
    # ------------------------------------------------------------------

    @property
    def screen(self):
        return self.__dict__.get("_screen") or QuizScreen()

    def _start_screen(self, total=None):
        self._screen = QuizScreen(self, total)
        return self._screen

    def _name(self, cca3):
        return country_name(cca3, self.lang)

    def _capital_picture(self, cca3, answer=None, ok=None):
        body = text(200, 66, self._name(cca3), 30, BLUE, weight="bold")
        box = (16, 84, 384, 340)
        if answer is None:
            body += country_map(cca3, box=box)
            return body + text(200, 378, "?", 40, BLUE, weight="bold")
        body += country_map(cca3, capital=True, box=box)
        point = capital_point(cca3, box=box)
        if point:
            x, y = point
            anchor = "start" if x < 250 else "end"
            body += text(x + (14 if anchor == "start" else -14), y + 8, answer, 24, WHITE, anchor)
        return body + text(200, 378, answer, 30, GREEN if ok else WHITE, weight="bold")

    def _continent_picture(self, cca3, answer=None, ok=None):
        body = text(200, 66, self._name(cca3), 30, BLUE, weight="bold")
        if answer is None:
            body += flag(cca3, 110, 110, 180)
            return body + text(200, 378, "?", 40, BLUE, weight="bold")
        region = CORE_DATA[cca3]["region"]
        body += world_map([c for c, d in CORE_DATA.items() if d["region"] == region], cca3,
                          box=(10, 110, 390, 310))
        return body + text(200, 378, answer, 30, GREEN if ok else WHITE, weight="bold")

    def _border_picture(self, cca3, other, answered=False, ok=None):
        body = text(200, 66, f"{self._name(cca3)} · {self._name(other)}", 26, BLUE, weight="bold")
        if not answered:
            body += flag(cca3, 40, 130, 150) + flag(other, 210, 130, 150)
            return body + text(200, 340, "?", 44, BLUE, weight="bold")
        return body + country_map(cca3, also=[other], box=(16, 84, 384, 384))

    def _map_picture(self, cca3, answer=None, ok=None):
        """Which country is this? The country in blue, no name."""
        body = country_map(cca3, box=(16, 56, 384, 340))
        if answer is None:
            return body + text(200, 378, "?", 40, BLUE, weight="bold")
        return body + text(200, 378, self._name(cca3), 30, GREEN if ok else WHITE, weight="bold")

    def _flag_picture(self, cca3, answer=None, ok=None):
        body = flag(cca3, 60, 80, 280)
        if answer is None:
            return body + text(200, 378, "?", 40, BLUE, weight="bold")
        return body + text(200, 378, self._name(cca3), 30, GREEN if ok else WHITE, weight="bold")

    def _teach_picture(self, cca3, number=None, total=None):
        body = text(200, 44, self._name(cca3), 32, BLUE, weight="bold")
        body += country_map(cca3, capital=True, box=(16, 62, 384, 340))
        entry = capital_entry(cca3, self.lang)
        point = capital_point(cca3, box=(16, 62, 384, 340))
        if entry and point:
            x, y = point
            anchor = "start" if x < 250 else "end"
            body += text(x + (14 if anchor == "start" else -14), y + 8, entry["primary"], 24, WHITE, anchor)
        body += flag(cca3, 150, 350, 64) if flag_svg(cca3) else ""
        if number and total and total > 1:
            body += text(16, 30, f"{number}/{total}", 20, "#888", "start")
        return body

    # ------------------------------------------------------------------
    # The questions
    # ------------------------------------------------------------------

    def _ask_and_grade_capital(self, cca3):
        name = country_name(cca3, self.lang)
        entry = capital_entry(cca3, self.lang)
        self.screen.question(self._capital_picture(cca3))
        response = self._ask(dialog="quiz_question_capital", data={"country": name})
        if response is None:
            self.speak_dialog("quiz_no_answer")
            return False
        valid_answers = {entry["primary"].strip().lower()} | {c.strip().lower() for c in entry["all"]} if entry else set()
        ok = response.strip().lower() in valid_answers
        self.screen.answered(self._capital_picture(cca3, entry["primary"] if entry else "?", ok), ok)
        if ok:
            self.speak_dialog("quiz_correct", wait=True)
            return True
        self.speak_dialog("quiz_incorrect_capital", {
            "country": name, "capital": entry["primary"] if entry else "?"}, wait=True)
        return False

    def _ask_and_grade_continent(self, cca3):
        name = country_name(cca3, self.lang)
        continent = region_name(CORE_DATA[cca3]["region"], self.lang)
        self.screen.question(self._continent_picture(cca3))
        response = self._ask(dialog="quiz_question_continent", data={"country": name})
        if response is None:
            self.speak_dialog("quiz_no_answer")
            return False
        ok = response.strip().lower() == continent.strip().lower()
        self.screen.answered(self._continent_picture(cca3, continent, ok), ok)
        if ok:
            self.speak_dialog("quiz_correct", wait=True)
            return True
        self.speak_dialog("quiz_incorrect_continent", {"country": name, "continent": continent}, wait=True)
        return False

    def _ask_and_grade_border(self, cca3, other_cca3, is_true):
        name = country_name(cca3, self.lang)
        other_name = country_name(other_cca3, self.lang)
        self.screen.question(self._border_picture(cca3, other_cca3))
        response = self._ask(dialog="quiz_question_border", data={
            "country": name, "other": other_name})
        if response is None:
            self.speak_dialog("quiz_no_answer")
            return False
        said_yes = self.voc_match(response, "yes")
        said_no = self.voc_match(response, "no")
        user_answer = True if said_yes else (False if said_no else None)
        ok = user_answer == is_true
        self.screen.answered(self._border_picture(cca3, other_cca3, True, ok), ok)
        if ok:
            self.speak_dialog("quiz_correct", wait=True)
            return True
        self.speak_dialog(
            "quiz_incorrect_border_yes" if is_true else "quiz_incorrect_border_no",
            {"country": name, "other": other_name}, wait=True)
        return False

    def _country_answer(self, response):
        """The country named somewhere in an answer ("it's France", "det er
        Frankrig"): the longest run of words that is a known name."""
        words = (response or "").replace("?", "").replace(".", "").split()
        for size in range(len(words), 0, -1):
            for i in range(len(words) - size + 1):
                cca3 = resolve_country(" ".join(words[i:i + size]), self.lang)
                if cca3:
                    return cca3
        return None

    def _ask_and_grade_seen(self, cca3, picture, dialog):
        """A country shown - on the map or as its flag: which is it?"""
        self.screen.question(picture(cca3))
        response = self._ask(dialog=dialog)
        if response is None:
            self.speak_dialog("quiz_no_answer")
            return False
        ok = self._country_answer(response) == cca3
        self.screen.answered(picture(cca3, True, ok), ok)
        if ok:
            self.speak_dialog("quiz_correct", wait=True)
            return True
        self.speak_dialog("quiz_incorrect_country", {"country": country_name(cca3, self.lang)}, wait=True)
        return False

    def _finish(self, correct_count, total):
        self.screen.finish(correct_count, total)
        self.speak_dialog("quiz_finished", {"correct": correct_count, "total": total})

    def _run_capitals_quiz(self):
        self._start_screen(NUM_QUIZ_QUESTIONS)
        correct_count = 0
        for _ in range(NUM_QUIZ_QUESTIONS):
            cca3 = random.choice(ALL_COUNTRY_CODES)
            if self._ask_and_grade_capital(cca3):
                correct_count += 1
        self._finish(correct_count, NUM_QUIZ_QUESTIONS)

    def _run_continents_quiz(self):
        self._start_screen(NUM_QUIZ_QUESTIONS)
        correct_count = 0
        for _ in range(NUM_QUIZ_QUESTIONS):
            cca3 = random.choice(ALL_COUNTRY_CODES)
            if self._ask_and_grade_continent(cca3):
                correct_count += 1
        self._finish(correct_count, NUM_QUIZ_QUESTIONS)

    def _run_borders_quiz(self):
        self._start_screen(NUM_QUIZ_QUESTIONS)
        correct_count = 0
        for _ in range(NUM_QUIZ_QUESTIONS):
            cca3, other_cca3, is_true = generate_border_question()
            if self._ask_and_grade_border(cca3, other_cca3, is_true):
                correct_count += 1
        self._finish(correct_count, NUM_QUIZ_QUESTIONS)

    def _run_seen_quiz(self, picture, dialog):
        screen = self._start_screen(NUM_QUIZ_QUESTIONS)
        if not screen.on:
            self.speak_dialog("needs_screen")
            return
        correct_count = 0
        for cca3 in generate_country_questions(NUM_QUIZ_QUESTIONS):
            if self._ask_and_grade_seen(cca3, picture, dialog):
                correct_count += 1
        self._finish(correct_count, NUM_QUIZ_QUESTIONS)

    @intent_handler("quiz_capitals.intent")
    @stoppable
    def handle_quiz_capitals(self, message):
        self._run_capitals_quiz()

    @intent_handler("quiz_continents.intent")
    @stoppable
    def handle_quiz_continents(self, message):
        self._run_continents_quiz()

    @intent_handler("quiz_borders.intent")
    @stoppable
    def handle_quiz_borders(self, message):
        self._run_borders_quiz()

    @intent_handler("quiz_map.intent")
    @stoppable
    def handle_quiz_map(self, message):
        """Only with a screen: a country in blue on the map - which is it?"""
        self._run_seen_quiz(self._map_picture, "quiz_question_map")

    @intent_handler("quiz_flags.intent")
    @stoppable
    def handle_quiz_flags(self, message):
        """Only with a screen: a flag - whose is it?"""
        self._run_seen_quiz(self._flag_picture, "quiz_question_flag")

    # ------------------------------------------------------------------
    # Teach-then-practice (see README "Teach-then-practice" and
    # ovos-skill-math-practice issue #1 for the shared pattern this
    # follows)
    # ------------------------------------------------------------------

    def _teach_countries(self, cca3_list):
        """Speaks each country's combined continent+capital+borders
        overview in turn (render_country_overview(), shared with
        ovos-skill-geography's own 'tell me about X' fact intent -
        this repo carries its own copy of the about_country*.dialog
        WORDING for self.resources.load_dialog_file() to find, but
        the LOGIC of what data goes into it lives in one place).
        Offers 'repeat' before moving to the next country, and
        records exactly which countries were presented so the
        follow-up quiz asks about them - and only them. With a screen,
        each country is shown on the map with its capital and flag."""
        self._taught_countries = []
        for idx, cca3 in enumerate(cca3_list):
            dialog_name, data = render_country_overview(cca3, self.lang)
            rendered = self.resources.load_dialog_file(dialog_name, data)[0]
            self.screen.show(self._teach_picture(cca3, idx + 1, len(cca3_list)), dots=False)
            self.speak(rendered, wait=True)
            self._taught_countries.append(cca3)

            if idx == len(cca3_list) - 1:
                break
            response = self._ask(dialog="continue_teaching_prompt", end_on_no_answer=False)
            if response and self.voc_match(response, "repeat"):
                self.speak(rendered, wait=True)

        self.speak_dialog("teaching_finished", {"count": len(self._taught_countries)}, wait=True)

    @intent_handler("teach_me.intent")
    @stoppable
    def handle_teach_me(self, message):
        region_raw = message.data.get("region")
        resolved = resolve_area(region_raw, self.lang)
        if resolved is None:
            self.speak_dialog("region_not_understood", {"region": region_raw or ""})
            return
        kind, key = resolved
        codes = list(countries_in_area(kind, key))
        if len(codes) > TEACH_MAX_COUNTRIES:
            codes = random.sample(codes, TEACH_MAX_COUNTRIES)
        else:
            random.shuffle(codes)
        screen = self._start_screen()
        screen.show(area_map(list(countries_in_area(kind, key))), dots=False)
        self._teach_countries(codes)

    @intent_handler("quiz_taught.intent")
    @stoppable
    def handle_quiz_taught(self, message):
        """Quizzes ONLY on the recorded taught countries (not
        NUM_QUIZ_QUESTIONS=5) - for each one, a RANDOMLY chosen topic
        (capital/continent/border), reusing the exact same grading
        methods the regular per-topic quizzes use. For the border
        topic, generate_border_question(country_codes=[cca3]) forces
        the question to be ABOUT that taught country while still
        drawing the yes/no comparison country from the full universe,
        same true/false-pair construction as the regular border quiz."""
        if not self._taught_countries:
            self.speak_dialog("nothing_taught_yet")
            return
        correct_count = 0
        total = len(self._taught_countries)
        self._start_screen(total)
        for cca3 in self._taught_countries:
            topic = random.choice(["capital", "continent", "border"])
            if topic == "capital":
                ok = self._ask_and_grade_capital(cca3)
            elif topic == "continent":
                ok = self._ask_and_grade_continent(cca3)
            else:
                _, other_cca3, is_true = generate_border_question(country_codes=[cca3])
                ok = self._ask_and_grade_border(cca3, other_cca3, is_true)
            if ok:
                correct_count += 1
        self._finish(correct_count, total)
