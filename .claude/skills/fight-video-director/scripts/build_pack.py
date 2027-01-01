#!/usr/bin/env python3
"""Check a fight.json and turn it into a ready-to-paste OpenArt pack.

Usage:
    python build_pack.py path/to/fight.json            # check, then write the pack beside it
    python build_pack.py path/to/fight.json --check    # check only

Exit code 0: pack written (warnings may be printed). 1: errors, nothing written.
Standard library only. The format of fight.json is in references/fight-schema.md.
"""

from __future__ import annotations

import argparse
import html
import json
import math
import re
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

# Where a fighter comes from decides how the fight looks.
ORIGINS = {"anime", "cartoon", "comic", "game", "book", "film", "named_person", "real_world"}
# Fighters with an official drawn design, so a picture of it helps. Film characters and named
# people are left out, because their pictures show a real person's face, and book characters have no official design.
PICTURE_ORIGINS = {"anime", "cartoon", "comic", "game"}
# The first origin found in the matchup sets the family, so a mixed fight has one answer.
FAMILY_ORDER = (("anime", "anime"), ("comic", "comic"), ("cartoon", "cartoon"), ("game", "game"),
                ("book", "stylized"), ("film", "stylized"), ("named_person", "stylized"), ("real_world", "realistic"))
FAMILY_MEDIUMS = {"anime": {"2d"}, "comic": {"2d"}, "cartoon": {"2d", "3d"}, "game": {"3d"},
                  "stylized": {"2d", "3d"}, "realistic": {"live_action"}}
# Fighters owned by a franchise fight in that franchise's world, as its source describes it.
FRANCHISE_ORIGINS = {"anime", "cartoon", "comic", "game", "book", "film"}
WORLD_BASES = {"canon", "historical", "invented"}
MIN_LANDMARKS, MAX_LANDMARKS = 2, 4
MIN_WORLD_FACTS = 2
MIN_WORLD_SHARE = 0.4  # shots that name a landmark
# Fans check a franchise world detail by detail, so it needs more of everything than a historical one.
MIN_CANON_WORLD_FACTS = 4
MIN_CANON_WORLD_SHARE = 0.6
MIN_SCENE_WORDS, MAX_SCENE_WORDS = 30, 120
# Who else the story has there: armies fighting behind the duel, creatures, silent watchers, or nobody.
AROUND_KINDS = {"battle", "creatures", "watchers", "alone"}
MAX_AROUND = 3
MIN_BATTLE_SHARE = 0.4  # shots that name the armies
# "written": the source tells this very fight, so the video retells it. "what_if": it never happened, so we invent
# the fight and borrow from what the sources show of each fighter.
CANON_STATUSES = {"written": 4, "what_if": 2}  # fewest beats
MIN_WRITTEN_SHARE = 0.7  # of the seconds, spent on beats from the source
ASPECTS = {"16:9", "9:16"}
SPEAKERS = {"A", "B", "announcer"}

# Every pack offers both lengths, so the user can choose on OpenArt. Each has its own shot list.
STANDARD_LENGTHS = (30, 45)
MIN_SHOT, MAX_SHOT, MIN_LAST_SHOT = 1.0, 4.0, 2.0
MAX_IMPACTS = 4
# How much of the fight is fighting. A first real take followed its plan cut for cut and still felt
# slow, because half of the planned shots had no attack in them.
BEATS = {"exchange", "move", "hold"}
MIN_EXCHANGE_SHARE, MAX_HOLD_SHARE = 0.55, 0.30
MIN_STRIKES_PER_SECOND = 0.7   # over the whole video
MAX_STRIKES_PER_SECOND = 2.5   # inside one shot; more than this turns into a blur
MAX_OPENING_HOLD, MAX_HOLD, MAX_ENDING_HOLD = 2.0, 1.5, 4.0
MAX_HOLDING_CHANGES = 3        # times a fighter gains, loses or breaks something in one cut
MAX_WHERE = 110                # characters; it is repeated in every shot
EMPTY = "empty hands"
END_SCREEN_MIN = 25  # seconds; YouTube's minimum length
MAX_LINES = 4
WORDS_PER_SECOND, CJK_PER_SECOND = 2.6, 7
MAX_ASK_WORDS = 9
WINNERS = ("A", "B", "draw", "open")
# Characters for up to 30 seconds; a longer cut may use more in proportion. A 13,000 character prompt for
# 45 seconds was followed cut for cut.
LONG_PROMPT = 13000
EPS = 1e-6

FRAMINGS = (
    "close-up", "close up", "wide", "medium", "low angle", "high angle", "overhead",
    "top-down", "over-the-shoulder", "pov", "two-shot", "aerial",
)
GORE = re.compile(
    r"\b(blood\w*|gor[ey]\w*|decapitat\w*|behead\w*|dismember\w*|entrails|"
    r"sever(?:s|ed|ing)?|impal\w*|corpse\w*)\b", re.I)
WEAPON = re.compile(r"\b(\w*swords?|sabres?|sabers?|katana|blades?|spear|axe|daggers?|knife|knives|shield|musket|staff|mace)\b", re.I)
SLOT = re.compile(r"\{([^{}]*)\}")
CJK = re.compile(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]")
NAME_STOPWORDS = {"the", "and", "von", "van", "der", "del", "king", "queen",
                  "lord", "sir", "god", "captain", "man", "woman", "boy", "girl"}

ASK_WINNER = "Who did you have winning? Tell us in the comments, and name the next two fighters."
ASK_READERS = "Know the original? Tell us in the comments what we got right and what we missed, and name the next two fighters."
NEXT_VOTE = "Which matchup should we make next? Name two fighters below and like the ones you want to see."

DISCLOSURE = (
    "Bout of Time uses AI to stage the fights fans argue about: real legends, anime heroes, "
    "movie icons and warriors from history.\n\n"
    "This fight is a fictional scene made with AI. It does not show real events. Bout of Time is an "
    "unofficial fan channel, not affiliated with or endorsed by any person, studio or publisher featured."
)


# ---------------------------------------------------------------- checking

def required(obj: dict, fields: dict, where: str) -> list[str]:
    """Report missing, empty or wrongly typed fields."""
    errors = []
    for name, kind in fields.items():
        value = obj.get(name)
        if value is None or value == "" or value == []:
            errors.append(f"{where}: '{name}' is missing or empty")
        elif not isinstance(value, kind) or (isinstance(value, bool) and kind is not bool):
            errors.append(f"{where}: '{name}' has the wrong type")
    return errors


NUM = (int, float)


def check_shape(fight: dict) -> list[str]:
    """Structure only. The other checks assume this one passed."""
    if not isinstance(fight, dict):
        return ["fight.json must hold one object"]
    errors = required(fight, {
        "title": str, "aspect": str, "logline": str, "rule": str,
        "winner": str, "outcome": str, "style": dict, "fighters": list, "world": dict, "ask": str, "arena": dict, "start_frame": str,
        "cuts": dict, "sound": str, "youtube": dict,
    }, "fight")
    if errors:
        return errors
    if fight["winner"] not in WINNERS:
        errors.append(f"winner: must be one of {', '.join(WINNERS)}")
    errors += required(fight["style"], {"family": str, "medium": str, "look": str, "avoid": str}, "style")
    errors += check_world_shape(fight["world"])
    errors += check_canon_shape(fight.get("canon"))
    errors += required(fight["arena"], {"place": str, "light": str, "reactive": str}, "arena")
    errors += required(fight["youtube"], {
        "title": str, "hook": str, "tags": list, "thumbnail": str, "pinned_comment": str}, "youtube")
    props = fight.get("props", {})
    if not isinstance(props, dict) or not all(isinstance(v, str) and v for v in props.values()):
        errors.append("props: must map each name to a description")
    if fight.get("next_bout") is not None:
        if not isinstance(fight["next_bout"], dict):
            errors.append("next_bout: must be an object with 'title' and 'bridge'")
        else:
            errors += required(fight["next_bout"], {"title": str, "bridge": str}, "next_bout")
    if len(fight["fighters"]) != 2 or not all(isinstance(f, dict) for f in fight["fighters"]):
        return errors + ["fighters: exactly two are needed (A on the left, B on the right)"]
    for key, fighter in zip("AB", fight["fighters"]):
        errors += required(fighter, {"name": str, "origin": str, "label": str, "look": str, "outfit": str,
                                     "voice": str, "power": str, "color": str}, f"fighter {key}")
        if fighter.get("stand_in") is not None:
            errors += required(fighter["stand_in"], {"label": str, "look": str, "outfit": str},
                               f"fighter {key} stand_in")
    if not fight["cuts"]:
        errors.append("cuts: write one shot list per length, for example \"30\" and \"45\"")
    for length, shots in fight["cuts"].items():
        if not re.fullmatch(r"[1-9]\d*", length):
            errors.append(f"cuts: '{length}' must be a length in whole seconds, such as \"30\"")
        elif not isinstance(shots, list) or not shots:
            errors.append(f"cuts {length}: must be a list of shots")
        else:
            errors += check_shot_shapes(shots, f"{length}s: ")
    return errors


def check_world_shape(world: dict) -> list[str]:
    errors = required(world, {"name": str, "when": str, "basis": str, "landmarks": dict, "details": str}, "world")
    if errors:
        return errors
    for name, look in world["landmarks"].items():
        if not isinstance(look, str) or not look.strip():
            errors.append(f"world.landmarks: '{name}' needs a description")
    facts = world.get("facts", [])
    if not isinstance(facts, list) or not all(isinstance(f, dict) for f in facts):
        return errors + ["world.facts: must be a list of objects with 'shows' and 'source'"]
    for i, fact in enumerate(facts, 1):
        errors += required(fact, {"shows": str, "source": str}, f"world.facts {i}")
        errors += check_link(fact, f"world.facts {i}")
    errors += check_around_shape(world.get("around"))
    if not isinstance(world.get("scene", ""), str):
        errors.append("world: 'scene' has the wrong type")
    return errors


def check_around_shape(around: list | None) -> list[str]:
    if around is None:
        return []
    if not isinstance(around, list) or not all(isinstance(g, dict) for g in around):
        return ["world.around: must be a list of objects, one per group"]
    errors = []
    for i, group in enumerate(around, 1):
        name = {} if group.get("kind") == "alone" else {"name": str}
        errors += required(group, {"kind": str, "shows": str, **name}, f"world.around {i}")
        if group.get("kind") and group["kind"] not in AROUND_KINDS:
            errors.append(f"world.around {i}: 'kind' must be one of {', '.join(sorted(AROUND_KINDS))}")
    if any(g.get("kind") == "alone" for g in around) and len(around) > 1:
        errors.append("world.around: 'alone' means nobody else is there, so it stands by itself")
    return errors


def check_link(item: dict, where: str) -> list[str]:
    if str(item.get("source", "")).startswith("https://"):
        return []
    return [f"{where}: 'source' must be an https link to the page you read"]


def check_canon_shape(canon: dict | None) -> list[str]:
    if canon is None:
        return []
    if not isinstance(canon, dict):
        return ["canon: must be an object"]
    errors = required(canon, {"status": str, "source": str, "beats": list}, "canon")
    if errors:
        return errors
    if canon["status"] not in CANON_STATUSES:
        errors.append(f"canon.status: must be one of {', '.join(sorted(CANON_STATUSES))}")
    for field in ("added", "left_out"):
        if not isinstance(canon.get(field, ""), str):
            errors.append(f"canon: '{field}' has the wrong type")
    for i, beat in enumerate(canon["beats"], 1):
        if not isinstance(beat, dict):
            errors.append(f"canon.beats {i}: must be an object with 'id', 'shows' and 'source'")
            continue
        errors += required(beat, {"id": str, "shows": str, "source": str}, f"canon.beats {i}")
        errors += check_link(beat, f"canon.beats {i}")
    ids = [b.get("id") for b in canon["beats"] if isinstance(b, dict)]
    if len(ids) != len({str(i) for i in ids}):
        errors.append("canon.beats: every 'id' must be different")
    return errors


def check_shot_shapes(shots: list, cut: str) -> list[str]:
    errors = []
    for i, shot in enumerate(shots, 1):
        if not isinstance(shot, dict):
            errors.append(f"{cut}shot {i}: must be an object")
            continue
        errors += required(shot, {"start": NUM, "end": NUM, "camera": str, "action": str, "beat": str}, f"{cut}shot {i}")
        if shot.get("beat") == "exchange":
            errors += required(shot, {"strikes": int}, f"{cut}shot {i}")
        for field in ("where", "change"):
            if not isinstance(shot.get(field, ""), str):
                errors.append(f"{cut}shot {i}: '{field}' has the wrong type")
        if not all(isinstance(name, str) for name in beats_of(shot)):
            errors.append(f"{cut}shot {i}: 'canon' must be a beat id from canon.beats, or a list of them")
        holds = shot.get("holds")
        if holds is not None and not (isinstance(holds, dict) and set(holds) == {"A", "B"}
                                      and all(isinstance(name, str) for key in "AB" for name in held(shot, key))):
            errors.append(f"{cut}shot {i}: 'holds' needs A and B, each a prop name, a list of them, or '{EMPTY}'")
        if shot.get("line") is not None:
            errors += required(shot["line"], {"speaker": str, "text": str, "delivery": str},
                               f"{cut}shot {i} line")
    return errors


def held(shot: dict, key: str) -> list:
    """What fighter `key` holds when the shot starts. Empty hands give an empty list."""
    value = (shot.get("holds") or {}).get(key, EMPTY)
    return [name for name in (value if isinstance(value, list) else [value]) if name != EMPTY]


def beats_of(shot: dict) -> list:
    """The ids of the canon beats a shot shows, in order. A shot of our own has none."""
    value = shot.get("canon", [])
    return value if isinstance(value, list) else [value]


def is_franchise(fight: dict) -> bool:
    return any(f["origin"] in FRANCHISE_ORIGINS for f in fight["fighters"])


def is_written(fight: dict) -> bool:
    return (fight.get("canon") or {}).get("status") == "written"


def cuts_of(fight: dict) -> list[dict]:
    """One complete fight per length, shortest first: the shared parts plus that cut's `duration` and `shots`."""
    return [{**fight, "duration": int(length), "shots": shots}
            for length, shots in sorted(fight["cuts"].items(), key=lambda item: int(item[0]))]


def check_lengths(fight: dict) -> tuple[list[str], list[str]]:
    missing = [n for n in STANDARD_LENGTHS if str(n) not in fight["cuts"]]
    if not missing:
        return [], []
    return [], [f"cuts: no {' or '.join(f'{n}s' for n in missing)} version; add it unless the user asked for other lengths"]


def check_timing(fight: dict, openart: dict) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    shots, duration = fight["shots"], fight["duration"]
    low, high = openart["video"]["min_seconds"], openart["video"]["max_seconds"]
    if not low <= duration <= high:
        errors.append(f"duration: {duration}s is outside {low}-{high}s for {openart['video']['name']}")
    if abs(shots[0]["start"]) > EPS:
        errors.append("shot 1: must start at 0")
    for i, (a, b) in enumerate(zip(shots, shots[1:]), 1):
        if abs(a["end"] - b["start"]) > EPS:
            errors.append(f"shots {i}-{i + 1}: gap or overlap ({a['end']}s then {b['start']}s)")
    if abs(shots[-1]["end"] - duration) > EPS:
        errors.append(f"last shot ends at {shots[-1]['end']}s but the video is {duration}s")
    for i, shot in enumerate(shots, 1):
        length = shot["end"] - shot["start"]
        if length < MIN_SHOT - EPS:
            errors.append(f"shot {i}: {length:.1f}s is too short to read (minimum {MIN_SHOT}s)")
        elif length > MAX_SHOT + EPS and i < len(shots):
            warnings.append(f"shot {i}: {length:.1f}s is long for a fight; split it or make it a deliberate pause")
    lengths = [s["end"] - s["start"] for s in shots]
    if len(shots) > 5 and max(lengths) - min(lengths) < 0.75:
        warnings.append("rhythm: every shot is about the same length; hold on some beats and burst on others")
    if lengths[-1] < MIN_LAST_SHOT - EPS:
        errors.append(f"last shot: give the ending at least {MIN_LAST_SHOT}s so it lands")
    if shots[-1].get("impact"):
        errors.append("last shot: end on a quiet beat, not an impact frame")
    return errors, warnings


def check_shots(fight: dict) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    shots = fight["shots"]
    for i, shot in enumerate(shots, 1):
        if not any(f in shot["camera"].lower() for f in FRAMINGS):
            errors.append(f"shot {i}: camera has no framing (for example: {', '.join(FRAMINGS[2:7])})")
        if i > 1 and shot["camera"].strip().lower() == shots[i - 2]["camera"].strip().lower():
            errors.append(f"shots {i - 1}-{i}: same camera twice; the cut will not read")
        if len(shot["action"].split()) > 60:
            warnings.append(f"shot {i}: over 60 words of action; one shot carries one exchange")
        if i < len(shots) and not shot.get("cut_on"):
            errors.append(f"shot {i}: 'cut_on' is missing; name the movement that triggers the cut")
        for slot in SLOT.findall(shot["camera"] + shot["action"] + shot.get("cut_on", "") + shot.get("sound", "")
                                 + shot.get("where", "") + shot.get("change", "")):
            if slot not in ("A", "B"):
                errors.append(f"shot {i}: unknown placeholder {{{slot}}}; only {{A}} and {{B}} exist")
    everything = " ".join(s["action"] for s in shots)
    for key in "AB":
        if f"{{{key}}}" not in everything:
            errors.append(f"shots: {{{key}}} never appears; refer to fighters with {{A}} and {{B}}")
    impacts = [i for i, s in enumerate(shots, 1) if s.get("impact")]
    if len(impacts) > MAX_IMPACTS:
        errors.append(f"impact frames: {len(impacts)} is too many (maximum {MAX_IMPACTS}); they lose their punch")
    if impacts and fight["style"]["medium"] != "2d":
        errors.append("impact frames: a drawn effect; use them only when style.medium is 2d")
    if any(b - a == 1 for a, b in zip(impacts, impacts[1:])):
        warnings.append("impact frames: two in a row; space them out")
    return errors, warnings


def check_continuity(fight: dict) -> tuple[list[str], list[str]]:
    """The model forgets between shots what a fighter holds and where they stand. In the second real take a
    snapped sword flew off whole, came back at four different lengths and ended up stuck in the other fighter."""
    errors, warnings = [], []
    shots, props = fight["shots"], fight.get("props", {})
    lost = [str(i) for i, s in enumerate(shots, 1) if not s.get("where")]
    if lost:
        which = "any shot" if len(lost) == len(shots) else f"shot {', '.join(lost)}"
        warnings.append(f"place: no 'where' in {which}; the fighters may jump to another spot between cuts")
    for i, shot in enumerate(shots, 1):
        if len(shot.get("where", "")) > MAX_WHERE:
            warnings.append(f"shot {i}: 'where' is over {MAX_WHERE} characters; name the spot and one landmark")
    if not props:
        if any(WEAPON.search(s["action"]) for s in shots):
            warnings.append("props: the shots use weapons but 'props' is empty; list them, and what each fighter holds in every shot")
        return errors, warnings
    for i, shot in enumerate(shots, 1):
        if shot.get("holds") is None:
            errors.append(f"shot {i}: 'holds' is missing; say what each fighter has in hand when the shot starts")
            continue
        hands = [name for key in "AB" for name in held(shot, key)]
        errors += [f"shot {i}: '{name}' is not in props" for name in hands if name not in props]
        if len(hands) != len(set(hands)):
            errors.append(f"shot {i}: the same prop is in two hands; there is only one of each")
    if errors:
        return errors, warnings
    changes = 0
    for i, (now, after) in enumerate(zip(shots, shots[1:]), 1):
        for key in "AB":
            if held(now, key) != held(after, key):
                changes += 1
                if not now.get("change"):
                    errors.append(f"shot {i}: {{{key}}} holds something else in shot {i + 1}; show how, and describe the result in 'change'")
    if changes > MAX_HOLDING_CHANGES:
        warnings.append(f"props: hands change {changes} times (aim for {MAX_HOLDING_CHANGES} or fewer); each change is a chance to go wrong")
    return errors, warnings


def seconds_of(fight: dict, beat: str) -> float:
    return sum(s["end"] - s["start"] for s in fight["shots"] if s["beat"] == beat)


def count_strikes(fight: dict) -> int:
    return sum(s.get("strikes", 0) for s in fight["shots"] if s["beat"] == "exchange")


def check_action(fight: dict) -> tuple[list[str], list[str]]:
    """Keep the fight busy: enough attacks, and short, rare pauses."""
    errors = []
    shots, duration = fight["shots"], fight["duration"]
    unknown = [i for i, s in enumerate(shots, 1) if s["beat"] not in BEATS]
    if unknown:
        return [f"shot {i}: beat must be one of {', '.join(sorted(BEATS))}" for i in unknown], []
    for i, shot in enumerate(shots, 1):
        length = shot["end"] - shot["start"]
        if shot["beat"] == "exchange":
            if shot["strikes"] < 1:
                errors.append(f"shot {i}: an exchange needs at least one strike; call it a move or a hold")
            elif shot["strikes"] / length > MAX_STRIKES_PER_SECOND + EPS:
                errors.append(f"shot {i}: {shot['strikes']} strikes in {length:.1f}s will blur; "
                              f"stay under {MAX_STRIKES_PER_SECOND} a second")
        elif shot["beat"] == "hold":
            limit = MAX_OPENING_HOLD if i == 1 else MAX_ENDING_HOLD if i == len(shots) else MAX_HOLD
            if length > limit + EPS:
                errors.append(f"shot {i}: a {length:.1f}s hold stops the fight (maximum {limit}s here)")
            if i > 1 and shots[i - 2]["beat"] == "hold":
                errors.append(f"shots {i - 1}-{i}: two holds in a row; put an exchange between them")
    exchange, hold = seconds_of(fight, "exchange") / duration, seconds_of(fight, "hold") / duration
    if exchange < MIN_EXCHANGE_SHARE - EPS:
        errors.append(f"action: only {exchange:.0%} of the video is exchanges (minimum {MIN_EXCHANGE_SHARE:.0%})")
    if hold > MAX_HOLD_SHARE + EPS:
        errors.append(f"action: {hold:.0%} of the video is holds (maximum {MAX_HOLD_SHARE:.0%})")
    needed = math.ceil(duration * MIN_STRIKES_PER_SECOND - EPS)
    if count_strikes(fight) < needed:
        errors.append(f"action: {count_strikes(fight)} strikes is too few for {duration}s (minimum {needed})")
    return errors, []


def speech_seconds(text: str) -> float:
    cjk = len(CJK.findall(text))
    return cjk / CJK_PER_SECOND if cjk else len(text.split()) / WORDS_PER_SECOND


def check_ask(fight: dict) -> tuple[list[str], list[str]]:
    """Every video ends by asking viewers for the next matchup. The words must fit after any last line."""
    errors, last = [], fight["shots"][-1]
    if "?" not in fight["ask"]:
        errors.append("ask: must be a question that invites viewers to name the next matchup")
    if len(fight["ask"].split()) > MAX_ASK_WORDS:
        errors.append(f"ask: over {MAX_ASK_WORDS} words; keep it short enough to land")
    needed = speech_seconds(fight["ask"]) + (speech_seconds(last["line"]["text"]) if last.get("line") else 0)
    if needed > last["end"] - last["start"] + EPS:
        errors.append(f"ask: the last shot needs {needed:.1f}s for its speech; make it longer or the words fewer")
    return errors, []


def check_dialogue(fight: dict) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    spoken = [(i, s) for i, s in enumerate(fight["shots"], 1) if s.get("line")]
    if len(spoken) > MAX_LINES:
        errors.append(f"dialogue: {len(spoken)} lines is too many (maximum {MAX_LINES})")
    for i, shot in spoken:
        line, seconds = shot["line"], shot["end"] - shot["start"]
        if line["speaker"] not in SPEAKERS:
            errors.append(f"shot {i} line: speaker must be A, B or announcer")
        speaker = dict(zip("AB", fight["fighters"])).get(line["speaker"])
        if speaker and speaker["origin"] == "named_person":
            errors.append(f"shot {i} line: do not put invented words in a real person's mouth; use the announcer")
        cjk = len(CJK.findall(line["text"]))
        rate, limit, unit = (cjk / seconds, 7, "characters") if cjk else (len(line["text"].split()) / seconds, 2.6, "words")
        if rate > limit + EPS:
            errors.append(f"shot {i} line: {rate:.1f} {unit} per second will not fit (maximum {limit})")
        if cjk and not line.get("translation"):
            errors.append(f"shot {i} line: add 'translation' for the subtitles")
    return errors, warnings


def expected_family(origins: set[str]) -> str:
    return next(family for origin, family in FAMILY_ORDER if origin in origins)


def check_style(fight: dict) -> tuple[list[str], list[str]]:
    style = fight["style"]
    origins = {f["origin"] for f in fight["fighters"]}
    if origins - ORIGINS:
        return [f"fighters: origin must be one of {', '.join(sorted(ORIGINS))}"], []
    if style["family"] not in FAMILY_MEDIUMS:
        return [f"style.family: must be one of {', '.join(sorted(FAMILY_MEDIUMS))}"], []
    errors = []
    allowed = FAMILY_MEDIUMS[style["family"]]
    if style["medium"] not in allowed:
        errors.append(f"style.medium: a {style['family']} look needs {' or '.join(sorted(allowed))}")
    realistic = style["family"] == "realistic" or style["medium"] == "live_action"
    if realistic and origins != {"real_world"}:
        errors.append("style: only invented real-world fighters can be realistic; named people and owned characters stay stylized")
    expected = expected_family(origins)
    if style["family"] != expected and style.get("requested") is not True:
        errors.append(f"style.family: this matchup should look {expected}, not {style['family']}; "
                      "set style.requested to true only if the user asked for another look")
    return errors, []


def check_world(fight: dict) -> tuple[list[str], list[str]]:
    """The world comes from the source: the franchise for famous characters, a real place and time for real fighters."""
    world, errors = fight["world"], []
    if world["basis"] not in WORLD_BASES:
        return [f"world.basis: must be one of {', '.join(sorted(WORLD_BASES))}"], []
    if (is_franchise(fight) and world["basis"] != "canon"
            and world.get("requested") is not True):
        errors.append("world.basis: famous characters fight in a canon place from one of their stories; "
                      "set world.requested to true only if the user asked for another place")
    if not MIN_LANDMARKS <= len(world["landmarks"]) <= MAX_LANDMARKS:
        errors.append(f"world.landmarks: give {MIN_LANDMARKS} to {MAX_LANDMARKS}; fewer look like nowhere, more get lost")
    needed = MIN_CANON_WORLD_FACTS if world["basis"] == "canon" else MIN_WORLD_FACTS
    if world["basis"] != "invented" and len(world.get("facts", [])) < needed:
        errors.append(f"world.facts: give at least {needed} with sources, so the place is not made up")
    return errors + check_canon_world(world), []


def check_canon_world(world: dict) -> list[str]:
    """A franchise place is described as its source does: what it is, what just happened there, and proof per landmark."""
    if world["basis"] != "canon":
        return []
    errors = []
    words = len(world.get("scene", "").split())
    if not MIN_SCENE_WORDS <= words <= MAX_SCENE_WORDS:
        errors.append(f"world.scene: {words} words; describe the place at this moment of the story in "
                      f"{MIN_SCENE_WORDS} to {MAX_SCENE_WORDS}: ground, sky, air, what just happened here")
    covered = {fact.get("for") for fact in world.get("facts", [])}
    errors += [f"world.landmarks: no fact has \"for\": \"{name}\"; source it, or use a landmark the story has"
               for name in world["landmarks"] if name not in covered]
    errors += [f"world.facts: \"for\": \"{name}\" is not one of the landmarks"
               for name in sorted(str(c) for c in covered if c and c not in world["landmarks"])]
    return errors


def check_canon(fight: dict) -> tuple[list[str], list[str]]:
    """Was this fight ever told? That decides whether we retell it or invent it, so it has to be answered."""
    canon = fight.get("canon")
    if canon is None:
        return ([f"canon: missing; say whether the source tells this fight ('written') or not ('what_if'). "
                 "See references/canon.md"] if is_franchise(fight) else []), []
    fewest = CANON_STATUSES[canon["status"]]
    if len(canon["beats"]) < fewest:
        return [f"canon.beats: a {canon['status']} fight needs at least {fewest}, each with its source"], []
    around = fight["world"].get("around", [])
    if is_written(fight) and not around:
        return ["world.around: missing; find out who else was there as they fought: armies, creatures, watchers, or nobody ('alone')"], []
    return [e for i, g in enumerate(around, 1) if is_written(fight) for e in check_link(g, f"world.around {i}")], []


def check_canon_use(fight: dict) -> tuple[list[str], list[str]]:
    """One cut against the source: known beats only and, for a written fight, the key ones, in order, to the end."""
    canon, shots = fight.get("canon"), fight["shots"]
    shown = [(i, name) for i, s in enumerate(shots, 1) for name in beats_of(s)]
    if canon is None:
        return [f"shot {i}: 'canon' names {name}, but the fight has no canon.beats" for i, name in shown], []
    order = {beat["id"]: n for n, beat in enumerate(canon["beats"])}
    errors = [f"shot {i}: '{name}' is not in canon.beats" for i, name in shown if name not in order]
    if errors:
        return errors, []
    used = {name for _, name in shown}
    if not is_written(fight):
        return [], ([] if used else ["canon: no shot uses a beat; let the fight borrow something fans will recognize"])
    for (_, before), (i, after) in zip(shown, shown[1:]):
        if order[after] < order[before]:
            errors.append(f"shot {i}: '{after}' comes after '{before}', but the source tells it earlier")
    errors += [f"canon: '{beat['id']}' is a key beat and no shot shows it" for beat in canon["beats"]
               if beat.get("key") and beat["id"] not in used]
    if not any(beat.get("key") for beat in canon["beats"]):
        errors.append("canon.beats: mark the ones no reader would forgive leaving out with \"key\": true")
    if not beats_of(shots[-1]):
        errors.append("last shot: end on a beat from the source, not on an ending of our own")
    share = sum(s["end"] - s["start"] for s in shots if beats_of(s)) / fight["duration"]
    if share < MIN_WRITTEN_SHARE - EPS:
        errors.append(f"canon: only {share:.0%} of the time shows the written fight (minimum {MIN_WRITTEN_SHARE:.0%})")
    if any(not beats_of(s) for s in shots) and not canon.get("added"):
        errors.append("canon.added: some shots show no beat, so say what is ours")
    return errors, []


def check_world_use(fight: dict) -> tuple[list[str], list[str]]:
    """A world that no shot names stays in the start frame and is gone after the first cut."""
    landmarks, shots = fight["world"]["landmarks"], fight["shots"]
    texts = [f"{s.get('where', '')} {s['action']}".lower() for s in shots]
    warnings = [f"world: no shot names the {name}; put it in a 'where'" for name in landmarks
                if not any(name.lower() in t for t in texts)]
    canon = fight["world"]["basis"] == "canon"
    named = [sum(name.lower() in t for name in landmarks) for t in texts]
    share, aim = sum(map(bool, named)) / len(shots), MIN_CANON_WORLD_SHARE if canon else MIN_WORLD_SHARE
    if share < aim:
        warnings.append(f"world: only {share:.0%} of the shots name a landmark (aim for {aim:.0%})")
    if canon and not any(n >= 2 and "wide" in s["camera"].lower() for n, s in zip(named, shots)):
        warnings.append("world: no wide shot shows two landmarks together; give viewers one look at the whole place")
    groups = fight["world"].get("around", [])
    if len(groups) > MAX_AROUND:
        warnings.append(f"world.around: {len(groups)} groups pull the eye off the duel; keep the {MAX_AROUND} the scene needs most")
    for group in crowds(fight):
        share = len(shots_naming(fight, group)) / len(shots)
        if group["kind"] == "battle" and share < MIN_BATTLE_SHARE:
            warnings.append(f"world: only {share:.0%} of the shots name the {group['name']} (aim for {MIN_BATTLE_SHARE:.0%}), "
                            "so the battle will vanish behind the duel")
        elif not share and not group.get("enters"):
            warnings.append(f"world: no shot names the {group['name']}; put them in a 'where'")
    return [], warnings


def crowds(fight: dict) -> list[dict]:
    """Everyone the story has there besides the two fighters."""
    return [g for g in fight["world"].get("around", []) if g["kind"] != "alone"]


def shots_naming(cut: dict, group: dict) -> list[int]:
    return [i for i, s in enumerate(cut["shots"], 1)
            if group["name"].lower() in f"{s.get('where', '')} {s['action']}".lower()]


def world_names(fight: dict) -> set[str]:
    """Names of a franchise place, which prompts describe instead. Real places are named, because it helps the picture."""
    if fight["world"]["basis"] != "canon":
        return set()
    return {part.strip().lower() for part in re.split(r"[,()]", fight["world"]["name"]) if part.strip()}


def check_gore(fight: dict) -> tuple[list[str], list[str]]:
    errors = []
    for i, shot in enumerate(fight["shots"], 1):
        found = GORE.search(" ".join((shot["action"], shot.get("sound", ""), shot.get("change", ""))))
        if found:
            errors.append(f"shot {i}: '{found.group()}' risks a refusal and ad limits; show dust, sparks or cracked armor")
    return errors, []


def check_cast(fight: dict) -> tuple[list[str], list[str]]:
    errors = []
    if fight["aspect"] not in ASPECTS:
        errors.append(f"aspect: must be one of {', '.join(sorted(ASPECTS))}")
    a, b = fight["fighters"]
    for field in ("label", "color"):
        if a[field].strip().lower() == b[field].strip().lower():
            errors.append(f"fighters: both have the same {field}; viewers and the model will mix them up")
    return errors, []


def name_tokens(fight: dict) -> set[str]:
    words = (w for f in fight["fighters"] if f["origin"] != "real_world" for w in re.findall(r"[^\W\d_]{3,}", f["name"]))
    return {w.lower() for w in words} - NAME_STOPWORDS


def check_prompts(fight: dict, prompts: dict[str, str], openart: dict) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    for file, text in prompts.items():
        leaked = sorted(t for t in name_tokens(fight) | world_names(fight) if re.search(rf"\b{re.escape(t)}\b", text, re.I))
        if leaked:
            errors.append(f"{file}: contains the name(s) {', '.join(leaked)}; describe the look instead")
    long = LONG_PROMPT * max(1, fight.get("duration", 0) / 30)
    limits = {"video": openart["video"]["max_prompt_chars"], "backup": openart["backup"]["max_prompt_chars"]}
    for file, text in prompts.items():
        limit = limits["backup"] if "backup-model" in file else limits["video"]
        if len(text) > limit:
            errors.append(f"{file}: {len(text)} characters is over OpenArt's {limit}")
        elif len(text) > long:
            warnings.append(f"{file}: {len(text)} characters; long prompts drop beats, so trim adjectives")
    return errors, warnings


def check_winner(fight: dict) -> tuple[list[str], list[str]]:
    """People click a versus video to see who wins, so a fight without a winner has to be a deliberate choice."""
    if fight["winner"] in "AB" or is_written(fight):
        return [], []
    return [], [f"winner: '{fight['winner']}' gives viewers no result; keep it only if the user asked for it or plans a rematch"]


def check_youtube(fight: dict) -> tuple[list[str], list[str]]:
    errors = []
    famous = any(f["origin"] != "real_world" for f in fight["fighters"])
    if famous and not fight.get("next_bout"):
        errors.append("next_bout: missing; a famous matchup must lead viewers to an original fight (references/audience.md)")
    yt = fight["youtube"]
    if len(yt["title"]) > 100:
        errors.append("youtube.title: over YouTube's 100 characters")
    if len(", ".join(yt["tags"])) > 500:
        errors.append("youtube.tags: over YouTube's 500 characters")
    return errors, []


# --------------------------------------------------------------- rendering

def cast(fight: dict, stand_in: bool) -> dict[str, dict]:
    """Fighters keyed A and B; `stand_in` swaps in the newly invented characters."""
    return {k: {**f, **((f.get("stand_in") or {}) if stand_in else {})} for k, f in zip("AB", fight["fighters"])}


def fill(text: str, fighters: dict[str, dict]) -> str:
    return SLOT.sub(lambda m: fighters[m[1]]["label"].upper() if m[1] in fighters else m[0], text)


def sentence(text: str) -> str:
    text = text.strip()
    return text if text.endswith((".", "!", "?", "」")) else text + "."


def clock(seconds: float) -> str:
    return f"{seconds:g}"


def describe(fighter: dict, reveal: bool = False) -> str:
    """`reveal` adds what is covered at first. Pictures leave it out, or they would show it."""
    parts = [sentence(fighter["look"]), "Outfit: " + sentence(fighter["outfit"])]
    if reveal and fighter.get("hidden"):
        parts.append("Covered until a shot reveals it: " + sentence(fighter["hidden"]))
    return " ".join(parts)


def has_impacts(fight: dict) -> bool:
    return any(s.get("impact") for s in fight["shots"])


def render_shot(number: int, shot: dict, fighters: dict, before: dict | None = None) -> str:
    """`before`, the previous shot, gives the brief form for the backup model's shorter limit: no sound or cut cues,
    and place and weapons only when they change. The full form repeats both every time, because the model forgets."""
    brief = before is not None
    before = before or {}
    tag = " HOLD" if shot["beat"] == "hold" else ""
    parts = [f"SHOT {number}{tag} ({clock(shot['start'])}-{clock(shot['end'])}s) {shot['camera'].strip().rstrip('.')}."]
    if shot.get("where") and shot["where"] != before.get("where"):
        parts.append("Where: " + sentence(shot["where"]))
    if shot.get("holds") and shot["holds"] != before.get("holds"):
        parts.append("In hand: " + "; ".join(f"{{{key}}} {' and '.join(held(shot, key)) or EMPTY}" for key in "AB") + ".")
    parts.append(sentence(shot["action"]))
    if shot.get("impact"):
        parts.append("IMPACT FRAME at the moment of contact, then a short camera shake.")
    if shot.get("change"):
        parts.append("By the end: " + sentence(shot["change"]))
    if shot.get("line"):
        line = shot["line"]
        who = "ANNOUNCER (off screen)" if line["speaker"] == "announcer" else fighters[line["speaker"]]["label"].upper()
        quote = f"「{line['text'].strip('「」')}」" if CJK.search(line["text"]) else f"\"{line['text']}\""
        parts.append(f"{who} ({line['delivery']}): {quote}")
    if shot.get("sound") and not brief:
        parts.append("Sound: " + sentence(shot["sound"]))
    if shot.get("cut_on") and not brief:
        parts.append("Cut on " + sentence(shot["cut_on"]))
    return fill(" ".join(parts), fighters)


def render_world(fight: dict, video: bool = False, brief: bool = False) -> str:
    world = fight["world"]
    named = f"{world['name']}, {world['when']}. " if world["basis"] == "historical" else ""
    landmarks = " ".join(f"{name.upper()}: {sentence(look)}" for name, look in world["landmarks"].items())
    scene = f"{sentence(world['scene'])} " if world.get("scene") and not brief else ""
    parts = [f"WORLD. {named}{scene}{landmarks}"]
    if not brief:
        parts.append(f"Close by: {sentence(world['details'])}")
    if world.get("avoid") and not brief:
        parts.append(f"Never in this world: {sentence(world['avoid'])}")
    if brief:
        parts.append("Same landmarks, same places, every shot.")
    elif video:
        parts.append("The landmarks keep their place, size and shape in every shot. A shot that names one shows it clearly behind "
                     "the fighters; close shots show the things close by. The background never goes blank or generic.")
    else:
        parts.append("Draw the world with as much care and detail as the fighters, with every landmark clearly recognizable behind them.")
    return " ".join(parts)


AROUND_RULES = {
    "battle": "The two sides never stop fighting each other. They move behind the duel in every shot that looks past it, and are heard in close shots.",
    "creatures": "",
    "watchers": "They only watch.",
}


def render_around(fight: dict, video: bool = False, brief: bool = False) -> list[str]:
    """Armies and creatures are a moving backdrop around a ring of empty ground, or they turn into extra fighters. One that
    `enters` later stays out of the start frame, and out of a cut that never names it."""
    backdrop, arrivals = [], []
    for group in crowds(fight):
        name = group["name"].upper()
        if group.get("enters"):
            seen = shots_naming(fight, group) if video else []
            if seen:
                arrivals.append(f"{name} (not seen before shot {seen[0]}, acts only in shots that name it): {sentence(group['shows'])}")
        else:
            rule = AROUND_RULES[group["kind"]] if video and not brief else ""
            backdrop.append(f"{name}: {sentence(group['shows'])} {rule}".strip())
    if backdrop:
        backdrop.append("They stay in the background, smaller and softer than {A} and {B}, outside a wide ring of empty ground, "
                        "and never step into the duel.")
    lines = backdrop + arrivals
    return ["AROUND THE DUEL. " + " ".join(lines)] if lines else []


def render_ask(fight: dict) -> str:
    return (f" Last, over the same picture, ANNOUNCER (off screen, warm, clear): \"{fight['ask']}\" No mouth moves.")


def render_props(cut: dict) -> str:
    """Each prop once, in fixed words. One that appears later says so, or the model shows it too early."""
    lines = []
    for name, look in cut["props"].items():
        seen = [i for i, s in enumerate(cut["shots"], 1) if name in held(s, "A") + held(s, "B")]
        if seen:
            when = f" (first appears at the end of shot {seen[0] - 1})" if seen[0] > 1 else ""
            lines.append(f"{name.upper()}{when}: {sentence(look)}")
    return ("PROPS. Exactly one of each. Same length, shape and color in every shot.\n" + "\n".join(lines) +
            "\n'In hand' is what each fighter holds as a shot starts. It stays in that hand until the shot says otherwise: it never "
            "vanishes, doubles, changes length or floats. What is broken stays broken, and loose pieces are never seen again.")


def render_motion(fight: dict) -> str:
    contact = ("A big hit may freeze for two frames, then the bodies fly on. " if fight["style"]["medium"] == "2d" else
               "Nothing freezes on contact: the blow lands, the body gives way, and both keep moving. ")
    early = ("If the moves end early, the same blows and dodges go on without landing until the cut" if is_written(fight)
             else "If the moves end early, they keep fighting until the cut")
    return ("MOTION. Relentless fighting at full speed. Only HOLD shots are calm; in every other shot both fighters move from "
            "the first frame to the last. Perform every attack a shot names, in order, each flowing out of the one before. While "
            "one attacks, the other blocks, slips or counters. Every hit has a short wind-up and a visible reaction. "
            f"{contact}{early}. Real weight, never floaty, no slow motion unless "
            "a shot asks for it. Only fast hands, feet and weapons blur. The camera stays on one side of the fight, so {A} is "
            "always left of {B} unless a shot says they swap.")


def render_video(fight: dict, stand_in: bool = False, references: bool = False) -> str:
    """The one prompt that makes the fight. `references` writes it for the backup model, which takes
    character pictures instead of a start frame and has a shorter limit, so it carries only what is seen."""
    fighters = cast(fight, stand_in)
    a, b = fighters["A"], fighters["B"]
    n = len(fight["shots"])
    look = " ".join(sentence(fight["style"][k]) for k in ("look", "motion") if fight["style"].get(k))
    if references:
        opening = (f"REFERENCES. Image 1 is {a['label'].upper()}. Image 2 is {b['label'].upper()}. Take face, hair, "
                   "body and outfit from them. Ignore their poses, backgrounds and any writing. "
                   "Neither image is a frame of the video.")
    else:
        opening = ("START FRAME. The video begins exactly on the start frame. Keep its characters, clothes, "
                   "place, light and visual style in every shot.")
    blocks = [
        f"{fight['duration']}-second fight scene, {n} shots, hard cuts between shots. {sentence(fill(fight['logline'], fighters))}",
        opening,
        f"STYLE. {look} Both fighters are rendered in this one style. Avoid: {sentence(fight['style']['avoid'])}",
        "CHARACTERS, identical in every shot.\n" + "\n".join(
            f"{f['label'].upper()} (starts on the {side}): {describe(f, reveal=True)} Power: {sentence(f['power'])} "
            f"Power color: {f['color']}. Voice: {sentence(f['voice'])}"
            for f, side in ((a, "left"), (b, "right"))),
        f"PLACE. {sentence(fight['arena']['place'])} Light: {sentence(fight['arena']['light'])} "
        f"The place reacts to every hit: {sentence(fight['arena']['reactive'])}",
        render_world(fight, video=True, brief=references),
        *render_around(fight, video=True, brief=references),
        *([render_props(fight)] if fight.get("props") else []),
        *(["FRAMING. Tall 9:16. Stage the fighters on a diagonal, one nearer the camera, so both bodies and whole weapons "
           "stay in frame."] if fight["aspect"] == "9:16" else []),
        *([] if references else ["RULE OF THE FIGHT. " + sentence(fill(fight["rule"], fighters))]),
        render_motion(fight),
        *(["STORY. The shots retell one known story. Show every event once, in this order. Add no event, weapon or turn of "
           "your own."] if is_written(fight) else []),
    ]
    if has_impacts(fight):
        blocks.append("IMPACT FRAME means one or two frames of stark black and white ink drawing with radial lines, "
                      "then straight back to full color. Use it only where a shot asks for it.")
    blocks.append("\n".join(
        render_shot(i, s, fighters, before if references else None)
        for i, (before, s) in enumerate(zip([{}, *fight["shots"]], fight["shots"]), 1)) + render_ask(fight))
    if any(s.get("line") for s in fight["shots"]):
        blocks.append("TALK. Only the lines written above, each spoken once by the named speaker, one voice at a time. "
                      "Mouths move only on those lines.")
    else:
        blocks.append("TALK. The fighters never speak, only breaths and effort sounds. The announcer's closing question is the only "
                      "speech, said once.")
    blocks.append("SOUND. " + sentence(fight["sound"]) + " No music.")
    blocks.append(f"NEVER. No on-screen text, subtitles, logos or watermarks. No extra people joining the {'duel' if crowds(fight) else 'fight'}. "
                  "No change of clothes, hair or side without a visible move. No glowing eyes. No weapon passing through a face or body. No injuries shown. Outside HOLD shots, no idle "
                  "standing, no posing, no stop-start motion.")
    return fill("\n\n".join(blocks), fighters) + "\n"


def pictured(fight: dict) -> list[tuple[str, dict]]:
    """Fighters who get a reference picture, with their side, in upload order."""
    return [(side, f) for side, f in zip(("left", "right"), fight["fighters"]) if f["origin"] in PICTURE_ORIGINS]


def render_picture_rules(fight: dict) -> str:
    lines = [f"Image {i} is the design reference for {f['label'].upper()}, the fighter on the {side.upper()}."
             for i, (side, f) in enumerate(pictured(fight), 1)]
    return ("REFERENCES. " + " ".join(lines) + " Match the face, hair, body and outfit in the reference, even where the text "
            "below differs. Keep covered whatever the text says is covered. Take only the design: draw it in the STYLE below, "
            "and ignore the pose, background, framing and any writing in the reference.")


def first_weapon(fight: dict, key: str) -> str:
    first = cuts_of(fight)[0]["shots"][0]
    if not (fight.get("props") and first.get("holds")):
        return ""
    return "".join(f" Weapon: {name}, {sentence(fight['props'][name])}" for name in held(first, key) if name in fight["props"])


def render_start_frame(fight: dict, stand_in: bool = False, pictures: bool = False) -> str:
    fighters = cast(fight, stand_in)
    a, b = fighters["A"], fighters["B"]
    kind = "photorealistic film still" if fight["style"]["medium"] == "live_action" else "illustration"
    return fill("\n\n".join((
        f"One single {fight['aspect']} {kind}: the opening frame of a fight scene. Not a poster, not a collage, no split screen.",
        *([render_picture_rules(fight)] if pictures else []),
        f"STYLE. {sentence(fight['style']['look'])} Both fighters in this one style. Avoid: {sentence(fight['style']['avoid'])}",
        f"LEFT, facing right: {a['label'].upper()}. {describe(a)}{first_weapon(fight, 'A')}",
        f"RIGHT, facing left: {b['label'].upper()}. {describe(b)}{first_weapon(fight, 'B')}",
        f"PLACE. {sentence(fight['arena']['place'])} Light: {sentence(fight['arena']['light'])}",
        render_world(fight),
        *render_around(fight),
        "FRAMING. " + sentence(fight["start_frame"]) + " Both full bodies and both pairs of feet visible, hands clearly "
        "drawn, a wide empty gap between the fighters.",
        "No text, no logos, no watermark, no other people in the foreground.",
    )), fighters) + "\n"


def render_character(fight: dict, key: str, stand_in: bool = False) -> str:
    f = cast(fight, stand_in)[key]
    side = "right" if key == "A" else "left"
    return (f"Character reference of one person on a plain light grey background. {f['label'].upper()}. {describe(f)}\n\n"
            f"Full body, standing relaxed, facing slightly {side}, hands empty and visible, feet visible.\n\n"
            f"STYLE. {sentence(fight['style']['look'])} Avoid: {sentence(fight['style']['avoid'])}\n\n"
            "One figure only. No text, no logos.\n")


def backup_fits(cut: dict, openart: dict) -> bool:
    return cut["duration"] <= openart["backup"]["max_seconds"]


def has_stand_in(fight: dict) -> bool:
    return any(f.get("stand_in") for f in fight["fighters"])


def picture_prompts(fight: dict, openart: dict) -> dict[str, str]:
    """Shared by every length."""
    files = {"1-start-frame.txt": render_start_frame(fight)}
    if pictured(fight):
        files["1-start-frame-with-pictures.txt"] = render_start_frame(fight, pictures=True)
    if has_stand_in(fight):
        files["stand-in-1-start-frame.txt"] = render_start_frame(fight, stand_in=True)
    if any(backup_fits(cut, openart) for cut in cuts_of(fight)):
        files["backup-model-1-character-left.txt"] = render_character(fight, "A")
        files["backup-model-2-character-right.txt"] = render_character(fight, "B")
    return files


def video_prompts(cut: dict, openart: dict) -> dict[str, str]:
    """The prompts of one length."""
    length = f"{cut['duration']}s"
    files = {f"2-video-{length}.txt": render_video(cut)}
    if has_stand_in(cut):
        files[f"stand-in-2-video-{length}.txt"] = render_video(cut, stand_in=True)
    if backup_fits(cut, openart):
        files[f"backup-model-3-video-{length}.txt"] = render_video(cut, references=True)
    return files


def build_prompts(fight: dict, openart: dict) -> dict[str, str]:
    files = picture_prompts(fight, openart)
    for cut in cuts_of(fight):
        files.update(video_prompts(cut, openart))
    return files


def youtube_fields(fight: dict) -> dict[str, str]:
    """One entry per box in YouTube Studio, so each can be copied on its own."""
    yt, after = fight["youtube"], fight.get("next_bout")
    next_line = [f"Next bout: {after['title']}. {sentence(after['bridge'])}"] if after else []
    description = "\n\n".join((
        f"{fight['title']}. {yt['hook']}",
        *next_line,
        ASK_READERS if is_written(fight) else ASK_WINNER,
        "Subscribe for the next bout: https://www.youtube.com/@boutoftime?sub_confirmation=1",
        DISCLOSURE,
        "#WhoWouldWin #Versus #BoutOfTime",
    ))
    return {"Title": yt["title"], "Description": description, "Tags": ", ".join(yt["tags"]),
            "Thumbnail idea": yt["thumbnail"], "Pinned comment": "\n\n".join((yt["pinned_comment"], *next_line, NEXT_VOTE))}


def render_youtube(fight: dict) -> str:
    return "\n\n".join(f"{name.upper()}\n{text}" for name, text in youtube_fields(fight).items()) + "\n"


def render_subtitles(fight: dict) -> str:
    rows = [f"{clock(s['start'])}s  {s['line'].get('translation') or s['line']['text']}"
            for s in fight["shots"] if s.get("line")]
    rows.append(f"{clock(round(fight['shots'][-1]['end'] - speech_seconds(fight['ask']), 1))}s  {fight['ask']}")
    return "\n".join(rows) + "\n"


# -------------------------------------------------------------------- page

def next_bout_help(fight: dict) -> str:
    """How to send viewers on, which depends on the kind of YouTube video."""
    after = fight.get("next_bout")
    if not after:
        return ""
    title = html.escape(after["title"])
    if fight["aspect"] == "9:16":
        how = ("Links do not work in the description or comments of a Short. In YouTube Studio, open the Short and set "
               f"<b>{title}</b> as its related video.")
    elif max(cut["duration"] for cut in cuts_of(fight)) >= END_SCREEN_MIN:
        how = (f"In YouTube Studio, add an end screen over the last 5 seconds with <b>{title}</b> and Subscribe. "
               "Then add its link to the description and the pinned comment. "
               f"End screens need a video of at least {END_SCREEN_MIN} seconds.")
    else:
        how = f"This video is too short for an end screen, so add the link to <b>{title}</b> to the description and pinned comment."
    return f"<h3>Send viewers to {title}</h3><p>Post {title} first, so there is something to link to. {how}</p>"


def copy_block(file: str, text: str) -> str:
    return (f'<div class="block"><div class="bar"><span>{html.escape(file)}</span>'
            f'<button type="button">Copy</button></div><pre tabindex="0">{html.escape(text)}</pre></div>')


def chips(*values: str) -> str:
    return '<p class="chips">' + "".join(f"<span>{html.escape(v)}</span>" for v in values) + "</p>"


def start_frame_step(fight: dict, prompts: dict[str, str], openart: dict) -> str:
    img = openart["image"]
    link = f'<a href="{img["url"]}" target="_blank" rel="noopener">Open {img["name"]} on OpenArt</a>'
    settings = chips("Output: " + fight["aspect"] + ", 2K", "Quantity: 2", "Auto Polish: off", "Transparent Background: off")
    keep = "<p>Keep the picture where both full bodies and hands are clean and there is space between them. About {} credits for two.</p>"
    plain = copy_block("Start frame prompt", prompts["1-start-frame.txt"])
    fighters = pictured(fight)
    if not fighters:
        return f"<p>{link}, paste, and set:</p>{settings}{plain}{keep.format(2 * img['credits'])}"
    order = "".join(f"<li>Image {i}: <b>{html.escape(f['name'])}</b>, in this outfit: {html.escape(sentence(f['outfit']))}</li>" for i, (_, f) in enumerate(fighters, 1))
    return (f"<p>{link}. Under <i>Add visual references</i>, upload one picture per character, in this order:</p><ul>{order}</ul>"
            "<p>Choose official art with the full body from the front, one character, a plain background and no text. JPEG, PNG or WEBP, "
            f"up to 20 MB. Then paste and set:</p>{settings}"
            + copy_block("Start frame prompt, with pictures", prompts["1-start-frame-with-pictures.txt"])
            + keep.format(2 * img["credits_with_pictures"])
            + "<details><summary>Without pictures, or if OpenArt refuses them</summary><p>Remove the pictures and use this prompt. "
              f"The settings are the same.</p>{plain}</details>")


def either(values: list, unit: str) -> str:
    """'30 or 45 seconds': one value per length, in the order of the cuts."""
    return " or ".join(f"{v:,}" for v in values) + f" {unit}"


def video_block(cut: dict, prompts: dict[str, str], openart: dict) -> str:
    v, d = openart["video"], cut["duration"]
    draft, final = d * v["draft_credits_per_second"], d * v["final_credits_per_second"]
    return (f"<h3>{d} seconds</h3><p>{len(cut['shots'])} shots, {count_strikes(cut)} strikes.</p>"
            + chips(f"Output: {d}s", "Resolution: 480p", "Quantity: 1")
            + copy_block(f"Video prompt, {d} seconds", prompts[f"2-video-{d}s.txt"])
            + f"<p>The Generate button should read about {draft:,} credits. If it reads about {final:,}, it is still on 1080p.</p>")


def review_list(fight: dict, cuts: list[dict]) -> list[str]:
    drawn = fight["style"]["medium"] == "2d"
    names = {k: f["name"] for k, f in zip("AB", fight["fighters"])}
    impacts = [f"{', '.join(str(i) for i, s in enumerate(cut['shots'], 1) if s.get('impact'))} at {cut['duration']} seconds"
               for cut in cuts if has_impacts(cut)]
    return [
        "Both fighters still look like the start frame, in every shot.",
        "The fight stays busy: outside the short pauses, both fighters are always moving.",
        *([f"The ink impact frames land on the big hits (planned for shots {'; '.join(impacts)})."] if impacts else []),
        "You can follow who hits whom, and each hit gets a reaction.",
        f"One {fight['style']['family']} look throughout, with no drift to glossy 3D." if drawn
        else "One look throughout, from the first shot to the last.",
        *(["Weapons stay in the right hand, keep their length, and what breaks stays broken."] if fight.get("props") else []),
        f"The world is right and stays put: {', '.join(fight['world']['landmarks'])}.",
        *(f"The {g['name']}: " + ("only in the shots planned for it." if g.get("enters") else "there behind the fighters, never in the duel.")
          for g in crowds(fight)),
        "Hands are clean, nobody extra walks in, and no writing appears.",
        *([f"The last shot makes it clear that {names[fight['winner']]} won."] if fight["winner"] in names else []),
        *(["The story is the written one: nothing happens that the source does not have, and nothing is out of order."] if is_written(fight) else []),
        "The ending is quiet, then the announcer asks for the next matchup, clearly and once.",
        *(["Each line is said once, by the correct speaker."] if any(s.get("line") for c in cuts for s in c["shots"]) else []),
    ]


def stand_in_help(fight: dict, cuts: list[dict], prompts: dict[str, str]) -> str:
    if not has_stand_in(fight):
        return ""
    videos = "".join(copy_block(f"Video, {c['duration']} seconds", prompts[f"stand-in-2-video-{c['duration']}s.txt"]) for c in cuts)
    return ("<details><summary>Same fight, newly invented characters</summary><p>Use these prompts instead if OpenArt refuses "
            "the first ones. The steps and settings are the same.</p>"
            + copy_block("Start frame", prompts["stand-in-1-start-frame.txt"]) + videos + "</details>")


def backup_help(fight: dict, cuts: list[dict], prompts: dict[str, str], openart: dict) -> str:
    bk = openart["backup"]
    fitting = [cut for cut in cuts if backup_fits(cut, openart)]
    if not fitting:
        return ""
    videos = "".join(
        f"<p>For {c['duration']} seconds, set {c['duration']}s, 720p, {fight['aspect']}. "
        f"About {c['duration'] * bk['credits_per_second_720p']:,} credits.</p>"
        + copy_block(f"Video, {c['duration']} seconds", prompts[f"backup-model-3-video-{c['duration']}s.txt"]) for c in fitting)
    limit = f" It makes at most {bk['max_seconds']} seconds, so there is no longer version." if len(fitting) < len(cuts) else ""
    return (f"<details><summary>If faces keep changing: use {bk['name']} with character pictures</summary><p>Make the two character "
            f"pictures in {openart['image']['name']} (3:4). Then open Video, choose {bk['name']}, and add them as visual references: "
            f"left fighter first, right fighter second.{limit}</p>"
            + copy_block("Left fighter picture", prompts["backup-model-1-character-left.txt"])
            + copy_block("Right fighter picture", prompts["backup-model-2-character-right.txt"]) + videos + "</details>")


def subtitles_help(cuts: list[dict]) -> str:
    blocks = "".join(copy_block(f"Subtitles, {c['duration']} seconds", render_subtitles(c)) for c in cuts if render_subtitles(c))
    if not blocks:
        return ""
    return ("<h3>Subtitles</h3><p>Planned times. The voice can start a second or two off, so match each line to what you hear.</p>"
            + blocks)


def winner_note(fight: dict) -> str:
    """For the person making the video. Never goes into the prompts or the YouTube text."""
    names = {k: f["name"] for k, f in zip("AB", fight["fighters"])}
    result = {**names, "draw": "Nobody, it is a draw", "open": "Left open on purpose"}[fight["winner"]]
    why = SLOT.sub(lambda m: names.get(m[1], m[0]), fight["outcome"])
    return (f'<aside><h2>Who wins at the end: {html.escape(result)}</h2><p>{html.escape(why)}</p>'
            "<p><small>This note is only for you. It is not in the video prompts or the YouTube text.</small></p></aside>")


def world_help(fight: dict) -> str:
    """What is true to the source and what is ours, so comments can be answered."""
    world = fight["world"]
    facts = "".join(f'<li>{html.escape(sentence(f["shows"]))} <a href="{html.escape(f["source"])}" target="_blank" rel="noopener">Source</a></li>'
                    for f in world.get("facts", []))
    ours = f"<p><b>Our own additions:</b> {html.escape(sentence(world['liberties']))}</p>" if world.get("liberties") else ""
    return (f"<h3>The world, for the comments</h3><p><b>{html.escape(world['name'])}</b>, {html.escape(sentence(world['when']))}</p>"
            + (f"<ul>{facts}</ul>" if facts else "") + around_help(world.get("around", [])) + ours)


def around_help(around: list[dict]) -> str:
    if not around:
        return ""
    rows = "".join(
        f"<li><b>{html.escape(g.get('name', 'nobody else'))}:</b> {html.escape(sentence(g['shows']))}"
        + (f' <a href="{html.escape(g["source"])}" target="_blank" rel="noopener">Source</a>'
           if str(g.get("source", "")).startswith("https://") else "") + "</li>" for g in around)
    return f"<p><b>Who else is there:</b></p><ul>{rows}</ul>"


def canon_help(fight: dict) -> str:
    """Which shots come from the source, so every claim can be checked and every comment answered."""
    canon = fight.get("canon")
    if not canon:
        return ""
    def seen(name: str) -> str:
        places = [(cut["duration"], [str(i) for i, s in enumerate(cut["shots"], 1) if name in beats_of(s)]) for cut in cuts_of(fight)]
        return "; ".join(f"{d}s: shot {', '.join(at)}" for d, at in places if at) or "not shown"
    beats = "".join(f'<li>{html.escape(sentence(b["shows"]))} <small>({seen(b["id"])})</small> '
                    f'<a href="{html.escape(b["source"])}" target="_blank" rel="noopener">Source</a></li>' for b in canon["beats"])
    told = ("This fight is in the story, and the video follows it." if is_written(fight)
            else "This fight never happens in the story, so it is ours. These parts are borrowed from it.")
    notes = "".join(f"<p><b>{label}:</b> {html.escape(sentence(canon[field]))}</p>"
                    for field, label in (("added", "Our own additions"), ("left_out", "Left out")) if canon.get(field))
    return f"<h3>The story, for the comments</h3><p>{told} <b>{html.escape(sentence(canon['source']))}</b></p><ul>{beats}</ul>{notes}"


def render_page(fight: dict, prompts: dict[str, str], openart: dict) -> str:
    v, img, cuts = openart["video"], openart["image"], cuts_of(fight)
    pictures = 2 * img["credits_with_pictures" if pictured(fight) else "credits"]
    names = {k: f["name"] for k, f in zip("AB", fight["fighters"])}
    logline = SLOT.sub(lambda m: names.get(m[1], m[0]), fight["logline"])
    finals = either([c["duration"] * v["final_credits_per_second"] for c in cuts], "credits")
    choose = ("<p><b>Pick one length.</b> Both start from the same picture and tell the same story; the longer one has more fighting "
              "and one more twist. To make both, repeat this step.</p>") if len(cuts) > 1 else ""
    body = f"""
<header><p class="brand">Bout of Time</p><h1>{html.escape(fight['title'])}</h1><p>{html.escape(logline)}</p>
{chips(either([c['duration'] for c in cuts], 'seconds'), fight['aspect'], either([len(c['shots']) for c in cuts], 'shots'), either([count_strikes(c) for c in cuts], 'strikes'), 'Draft about ' + either([c['duration'] * v['draft_credits_per_second'] + pictures for c in cuts], 'credits'))}</header>
<main>
{winner_note(fight)}
<section><h2><b>1</b> Make the start frame</h2>
{start_frame_step(fight, prompts, openart)}</section>
<section><h2><b>2</b> Make the draft video</h2>
{choose}<p><a href="{v['url']}" target="_blank" rel="noopener">Open {v['name']}, Frame to Video</a>. Under <i>Add a start frame</i>, choose History and pick your picture. Leave the end frame empty. Character pictures do not go here: this model takes only the start frame. Clear any sample text, paste, and set:</p>
{"".join(video_block(c, prompts, openart) for c in cuts)}</section>
<section><h2><b>3</b> Check it, then upgrade</h2><ul>{"".join(f"<li>{html.escape(r)}</li>" for r in review_list(fight, cuts))}</ul>
<p>Happy? Upgrade that same draft to 1080p within 14 days, so the fight stays the same. Read the price on the button first; a new 1080p video of this length costs about {finals}.</p>
<p>Not happy? Tell Claude which length you made, what went wrong and at which second, and you get a corrected pack. Do not just press Generate again.</p></section>
<section><h2><b>4</b> Post it</h2>{subtitles_help(cuts)}<h3>YouTube</h3>{"".join(copy_block(k, t) for k, t in youtube_fields(fight).items())}{next_bout_help(fight)}{canon_help(fight)}{world_help(fight)}
<p>In YouTube Studio, answer the AI use question for this video.</p></section>
<section><h2>Backups</h2>{stand_in_help(fight, cuts, prompts)}{backup_help(fight, cuts, prompts, openart)}</section>
<footer>OpenArt screens and prices checked {html.escape(openart['checked'])}. The price on the Generate button is the one that counts.</footer>
</main>"""
    template = (ASSETS / "page.html").read_text(encoding="utf-8")
    return template.replace("%TITLE%", html.escape(fight["title"])).replace("%BODY%", body)


# -------------------------------------------------------------------- main

def check(fight: dict, openart: dict) -> tuple[list[str], list[str], dict[str, str]]:
    shape = check_shape(fight)
    if shape:
        return shape, [], {}
    results = [check_lengths(fight), check_style(fight), check_cast(fight), check_world(fight), check_canon(fight), check_winner(fight), check_youtube(fight),
               check_prompts(fight, picture_prompts(fight, openart), openart)]
    for cut in cuts_of(fight):
        found = [check_timing(cut, openart), check_shots(cut), check_action(cut), check_continuity(cut), check_world_use(cut), check_canon_use(cut), check_dialogue(cut), check_ask(cut), check_gore(cut),
                 check_prompts(cut, video_prompts(cut, openart), openart)]
        results += [tuple([f"{cut['duration']}s: {message}" for message in kind] for kind in result) for result in found]
    return [e for r in results for e in r[0]], [w for r in results for w in r[1]], build_prompts(fight, openart)


def main() -> int:
    parser = argparse.ArgumentParser(description="Check a fight.json and build its OpenArt pack.")
    parser.add_argument("fight", type=Path)
    parser.add_argument("--check", action="store_true", help="check only, write nothing")
    args = parser.parse_args()
    try:
        fight = json.loads(args.fight.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR  cannot read {args.fight}: {exc}")
        return 1
    openart = json.loads((ASSETS / "openart.json").read_text(encoding="utf-8"))
    errors, warnings, prompts = check(fight, openart)
    for w in warnings:
        print("WARN  ", w)
    for e in errors:
        print("ERROR ", e)
    if errors:
        print(f"\n{len(errors)} error(s). Nothing written.")
        return 1
    for cut in cuts_of(fight):
        d = cut["duration"]
        print(f"OK     {d}s: {len(cut['shots'])} shots, {count_strikes(cut)} strikes, {seconds_of(cut, 'exchange') / d:.0%} exchanges, "
              f"{seconds_of(cut, 'hold') / d:.0%} holds, video prompt {len(prompts[f'2-video-{d}s.txt'])} characters")
    if args.check:
        return 0
    out = args.fight.resolve().parent
    folder = out / "prompts"
    folder.mkdir(exist_ok=True)
    for old in folder.glob("*.txt"):
        if old.name not in prompts:
            old.unlink()
    for name, text in prompts.items():
        (folder / name).write_text(text, encoding="utf-8")
    (out / "youtube.txt").write_text(render_youtube(fight), encoding="utf-8")
    (out / "fight-pack.html").write_text(render_page(fight, prompts, openart), encoding="utf-8")
    print(f"WROTE  {out / 'fight-pack.html'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
