# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-skill-geography-practice/main/icon.png' card_color='#DB4062' width='50' height='50' style='vertical-align:bottom'/> Geography Practice

Interactive geography quizzes across the 194 independent UN member
states - capitals, continents/regions, and land borders, plus a
teach-then-practice mode covering all three at once. Fully offline,
available in all of Emkay's languages: English, Danish, German,
Spanish, French, Italian, Dutch, Portuguese (Brazil and Portugal),
Catalan, Galician and Basque.

It is made for [Emkay](https://github.com/emkay-voice/emkay), OpenVoiceOS in
the browser, and works on any [OpenVoiceOS](https://openvoiceos.org).

[![Build](https://github.com/emkay-voice/ovos-skill-geography-practice/actions/workflows/publish.yml/badge.svg)](https://github.com/emkay-voice/ovos-skill-geography-practice/actions/workflows/publish.yml)
[![PyPI version](https://img.shields.io/pypi/v/ovos-skill-geography-practice.svg)](https://pypi.org/project/ovos-skill-geography-practice/)

- [On a screen](#on-a-screen)
- [Quiz only - depends on ovos-skill-geography](#quiz-only---depends-on-ovos-skill-geography)
- [Quiz](#quiz)
- [Teach-then-practice](#teach-then-practice)
- [Usage](#usage)
- [Known simplifications](#known-simplifications)
- [Install](#install)
- [Development](#development)

## On a screen

On a device with a screen - Emkay, a Mark II, any OVOS with a GUI - the
quiz shows what it asks: the country on a map for its capital (and the
capital marked once answered), the country's flag and then the world with
its continent lit, both flags and then both countries on the map for a
border question. A dot per question turns green or red, and the score comes
at the end. Teaching shows the region, then every country with its capital
and flag as it is described. Without a screen it is the same quiz by voice.

<p align="center"><img src="https://raw.githubusercontent.com/emkay-voice/ovos-skill-geography-practice/main/docs/screens.svg" width="900" alt="Six quiz screens: Norway in blue on a map with a question mark; Norway again with Oslo marked; Austria and Switzerland side by side on the map; Italy in blue, unnamed; the flag of Brazil; Iceland with Reykjavík and its flag."></p>

Two quizzes need the screen: `"quiz me on the map"` shows a country in
blue and you say which it is, `"quiz me on flags"` shows a flag.

The maps come from ovos-skill-geography (`maps.py`, Natural Earth) and the
flags from [flag-icons](https://github.com/lipis/flag-icons) (MIT), both
bundled - nothing is fetched. Turn the pictures off with the
`show_pictures` setting.

## Quiz only - depends on ovos-skill-geography

This skill used to bundle its own copy of the country/capital/region
data and answer facts directly ("what is the capital of France").
That's been split out into
[ovos-skill-geography](https://github.com/emkay-voice/ovos-skill-geography),
a utility skill this package now depends on - the same relationship
`ovos-skill-unit-practice` has with `ovos-skill-convert`. Installing
this skill pulls in `ovos-skill-geography` as a dependency, so both
the facts intents AND the quiz intents below end up active. See
`ovos-skill-geography`'s README for why facts have standalone value
independent of any quiz, and its DEVELOPMENT.md for why it's not a
`CommonQuerySkill`.

## Quiz

- `"quiz me on capitals"` - 5 questions, listens for a spoken capital
  name, accepts either the localized name or any of the country's
  actual capital names.
- `"quiz me on continents"` - 5 questions, listens for a spoken
  continent/region name.
- `"quiz me on country borders"` - yes/no format ("does France border
  Germany"), half true and half false, constructed so it can never
  accidentally produce a false negative - see DEVELOPMENT.md for why
  this isn't an open-ended "name a border" question.
- `"quiz me on the map"` - only on a screen: 5 countries shown in blue
  on the map, and you say which each is ("it's Italy").
- `"quiz me on flags"` - only on a screen: 5 flags, and you say whose.

## Teach-then-practice

The shared pattern from
[ovos-skill-math-practice](https://github.com/emkay-voice/ovos-skill-math-practice)
(see its [issue #1](https://github.com/emkay-voice/ovos-skill-math-practice/issues/1)),
adapted for geography: `"teach me about Europe"` (a continent or
subregion) speaks a combined overview - continent, capital, AND
borders together - for each country in that region, one at a time
("say repeat to hear that again, or say anything else to continue").
Large regions are capped at 10 countries, randomly sampled, rather
than reciting all ~44 European countries in one go.

`"quiz me on what you taught me"` then quizzes ONLY on the countries
that were actually taught - not a fresh random set - asking a
randomly chosen topic (capital, continent, or border) per country,
reusing the exact same grading logic as the regular per-topic
quizzes above.

## Usage
```
"quiz me on capitals"
"quiz me on continents"
"quiz me on country borders"
"quiz me on the map"                    (needs a screen)
"quiz me on flags"                      (needs a screen)
"teach me about Europe"
"teach me about Northern Europe"
"quiz me on what you taught me"
"quiz mig i hovedstæder"                (Danish)
"quiz mig i landegrænser"               (Danish)
"lær mig om Europa"                     (Danish)
"quiz mig i det du lærte mig"           (Danish)
"quiz mich zu hauptstädten"             (German)
"quiz mich zu landesgrenzen"            (German)
"bring mir etwas über Europa bei"       (German)
"interroge-moi sur les capitales"       (French)
"interroge-moi sur les frontières"      (French)
"apprends-moi l'Europe"                 (French)
"pregúntame sobre capitales"            (Spanish)
"pregúntame sobre fronteras"            (Spanish)
"enséñame sobre Europa"                 (Spanish)
```

## Known simplifications

- **Teach mode caps at 10 countries per region** - a deliberate size
  limit, not a bug, so "teach me about Europe" doesn't turn into a
  44-country monologue.
- **Taught facts are session-only**, same choice as
  `ovos-skill-math-practice`'s `_taught_facts` - resets when the
  skill restarts.
- Data quality/coverage caveats (capital-name translation coverage,
  scope limited to 194 UN member states, etc) live in
  [ovos-skill-geography](https://github.com/emkay-voice/ovos-skill-geography)'s
  README/CREDITS.md, since that's where the data actually lives now.

## Time to think

An answer is heard without the wake word (`answer_seconds`, 30 seconds),
however long you think – the listener's hybrid mode, through [ovos-patient-listening](https://github.com/emkay-voice/ovos-patient-listening). After a quiet while it says "take your time", then "are you
still there?".

## Without the control panel

The settings are in `~/.config/mycroft/skills/ovos-skill-geography-practice.emkay-voice/settings.json`:

| Setting | Default | What it does |
|---|---|---|
| `show_pictures` | `true` | Show pictures on the screen |
| `answer_seconds` | `30` | How long it waits for an answer before it says "take your time" |
| `break_seconds` | `600` | After "I need a break": how long it listens for "ready" before it wants the wake word |
| `calm` | not set | `true` gives half as long again to answer. Not set, it follows the learner in [ovos-teacher-core](https://github.com/emkay-voice/ovos-teacher-core), if you have it |

For example, more time to think:

```json
{
  "answer_seconds": 60
}
```

OpenVoiceOS makes the file the first time the skill runs: add your line inside its `{ }` and keep
the rest. Changes work at once.

## Install
```bash
pip install ovos-skill-geography-practice
```

## Development

See [DEVELOPMENT.md](https://github.com/emkay-voice/ovos-skill-geography-practice/blob/main/DEVELOPMENT.md).

## Category
**Education**

## Tags
#geography #education #capitals #countries #quiz #kids

## Questions and ideas

Ask, share an idea or show what you made in [Store & Skills](https://github.com/orgs/emkay-voice/discussions/categories/store-skills) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-skill-geography-practice/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
