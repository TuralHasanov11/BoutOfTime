"""Run with: python -m unittest discover -s scripts"""

import copy
import html
import json
import unittest

import build_pack as bp

ROOT = bp.ASSETS.parent
OPENART = json.loads((bp.ASSETS / "openart.json").read_text(encoding="utf-8"))
EXAMPLE = json.loads((ROOT / "references" / "example-fight.json").read_text(encoding="utf-8"))
RETOLD = json.loads((ROOT / "references" / "example-canon-fight.json").read_text(encoding="utf-8"))
STAND_IN = {"label": "New", "look": "New face", "outfit": "New coat"}


class BuildPackTest(unittest.TestCase):
    def setUp(self):
        self.fight = copy.deepcopy(EXAMPLE)

    def shots(self, length="30"):
        return self.fight["cuts"][length]

    def cut(self):
        return bp.cuts_of(self.fight)[0]

    def errors(self):
        return " | ".join(bp.check(self.fight, OPENART)[0])

    def test_example_passes_without_warnings(self):
        errors, warnings, _ = bp.check(self.fight, OPENART)
        self.assertEqual((errors, warnings), ([], []))

    def test_prompts_have_no_unfilled_slots(self):
        for text in bp.build_prompts(self.fight, OPENART).values():
            self.assertNotRegex(text, r"[{}]|None")

    def test_rejects_wrong_shapes_without_crashing(self):
        for bad in ([], {}, {**self.fight, "cuts": "x"}, {**self.fight, "cuts": {}}, {**self.fight, "cuts": {"30": []}}, {**self.fight, "fighters": [1, 2]},
                    {**self.fight, "cuts": {"30": [3]}}, {**self.fight, "cuts": {"long": self.shots()}}):
            self.assertTrue(bp.check(bad, OPENART)[0])

    def test_timing(self):
        cases = {
            "gap or overlap": lambda f: f["30"][2].update(start=4.9),
            "must start at 0": lambda f: f["30"][0].update(start=0.5),
            "but the video is": lambda f: f.update({"29": f.pop("30")}),
            "too short": lambda f: (f["30"][1].update(end=2.4), f["30"][2].update(start=2.4)),
            "outside 3-45s": lambda f: (f["45"][-1].update(end=46), f.update({"46": f.pop("45")})),
        }
        for message, change in cases.items():
            with self.subTest(message):
                self.fight = copy.deepcopy(EXAMPLE)
                change(self.fight["cuts"])
                self.assertIn(message, self.errors())

    def test_shot_craft(self):
        cases = {
            "same camera twice": lambda s: s[1].update(camera=s[0]["camera"]),
            "no framing": lambda s: s[1].update(camera="slowly forward"),
            "'cut_on' is missing": lambda s: s[1].pop("cut_on"),
            "unknown placeholder": lambda s: s[1].update(action="{C} jumps"),
            "drawn effect": lambda s: s[1].update(impact=True),
            "risks a refusal": lambda s: s[1].update(action="{A} is covered in blood"),
        }
        for message, change in cases.items():
            with self.subTest(message):
                self.fight = copy.deepcopy(EXAMPLE)
                change(self.shots())
                self.assertIn(message, self.errors())

    def test_world_is_required_and_sourced(self):
        cases = {
            "'world' is missing": lambda f: f.pop("world"),
            "give 2 to 4": lambda f: f["world"].update(landmarks={"gate": "a red gate"}),
            "needs a description": lambda f: f["world"]["landmarks"].update({"gate": ""}),
            "world.basis: must be one of": lambda f: f["world"].update(basis="vibes"),
            "so the place is not made up": lambda f: f["world"].update(facts=[]),
            "must be an https link": lambda f: f["world"]["facts"][0].update(source="my memory"),
            "must be a list of objects": lambda f: f["world"].update(facts=["a gate"]),
        }
        for message, change in cases.items():
            with self.subTest(message):
                self.fight = copy.deepcopy(EXAMPLE)
                change(self.fight)
                self.assertIn(message, self.errors())

    def test_invented_world_needs_no_sources(self):
        self.fight["world"].update(basis="invented")
        self.fight["world"].pop("facts")
        self.assertEqual(self.errors(), "")

    def test_famous_characters_fight_in_a_canon_place(self):
        self.fight["fighters"][0]["origin"] = "anime"
        self.assertIn("fight in a canon place", self.errors())
        self.fight["world"]["requested"] = True
        self.assertNotIn("fight in a canon place", self.errors())

    def test_canon_place_name_stays_out_of_prompts_and_real_one_goes_in(self):
        for file in ("1-start-frame.txt", "2-video-45s.txt"):
            self.assertIn("Itsukushima, Japan", bp.build_prompts(self.fight, OPENART)[file])
        self.fight["world"].update(basis="canon", name="Fog Hold, the Tale")
        self.assertNotIn("Fog Hold", bp.build_prompts(self.fight, OPENART)["1-start-frame.txt"])
        self.fight["arena"]["place"] = "The shore below Fog Hold"
        self.assertIn("contains the name(s) fog hold", self.errors())

    def test_world_reaches_every_picture_and_the_page(self):
        prompts = bp.build_prompts(self.fight, OPENART)
        for file in ("1-start-frame.txt", "2-video-30s.txt", "2-video-45s.txt", "backup-model-3-video-30s.txt"):
            for look in self.fight["world"]["landmarks"].values():
                self.assertIn(look, prompts[file])
        page = bp.render_page(self.fight, prompts, OPENART)
        self.assertIn(self.fight["world"]["facts"][0]["source"], page)
        self.assertIn("Our own additions", page)

    def test_warns_when_shots_forget_the_world(self):
        for shot in self.fight["cuts"]["30"]:
            shot["where"] = "sand"
        warnings = " | ".join(bp.check(self.fight, OPENART)[1])
        self.assertIn("30s: world: no shot names the sea gate", warnings)
        self.assertIn("of the shots name a landmark", warnings)
        self.assertNotIn("45s: world", warnings)

    def test_every_video_ends_with_the_question(self):
        ask = self.fight["ask"]
        prompts = bp.build_prompts(self.fight, OPENART)
        for file in ("2-video-30s.txt", "2-video-45s.txt", "backup-model-3-video-30s.txt"):
            self.assertEqual(prompts[file].count(ask), 1)
            last = [line for line in prompts[file].splitlines() if line.startswith("SHOT ")][-1]
            self.assertIn(ask, last)
        self.assertNotIn(ask, prompts["1-start-frame.txt"])
        for cut in bp.cuts_of(self.fight):
            self.assertIn(ask, bp.render_subtitles(cut))
        self.assertIn("Which matchup should we make next?", bp.youtube_fields(self.fight)["Pinned comment"])

    def test_page_tells_the_maker_who_wins(self):
        a, b = (f["name"] for f in self.fight["fighters"])
        self.fight["outcome"] = "{B} slips & {A} sees it."
        for winner, text in {"A": a, "B": b, "draw": "it is a draw", "open": "Left open on purpose"}.items():
            with self.subTest(winner):
                self.fight["winner"] = winner
                errors, _, prompts = bp.check(self.fight, OPENART)
                self.assertEqual(errors, [])
                page = bp.render_page(self.fight, prompts, OPENART)
                self.assertRegex(page, f"Who wins at the end: [^<]*{text}<")
                self.assertIn(f"{b} slips &amp; {a} sees it.", page)
                for public in (*prompts.values(), bp.render_youtube(self.fight)):
                    self.assertNotIn("Who wins at the end", public)
                    self.assertNotIn("sees it.", public)

    def test_clear_winner_is_the_default(self):
        cuts = bp.cuts_of(self.fight)
        self.assertIn("makes it clear that Janissary won", " ".join(bp.review_list(self.fight, cuts)))
        for winner in ("draw", "open"):
            with self.subTest(winner):
                self.fight["winner"] = winner
                errors, warnings, _ = bp.check(self.fight, OPENART)
                self.assertEqual((errors, len(warnings)), ([], 1))
                self.assertIn("gives viewers no result", warnings[0])
                self.assertNotIn("makes it clear", " ".join(bp.review_list(self.fight, cuts)))

    def test_winner_is_required(self):
        self.fight["winner"] = "maybe"
        self.assertIn("winner: must be one of A, B, draw, open", self.errors())
        del self.fight["winner"]
        self.assertIn("'winner' is missing", self.errors())

    def test_question_is_required_and_fits(self):
        cases = {
            "'ask' is missing": lambda f: f.pop("ask"),
            "must be a question": lambda f: f.update(ask="Tell us who fights next."),
            "over 9 words": lambda f: f.update(ask="Which two of all the great warriors should we make fight next?"),
            "30s: ask: the last shot needs": lambda f: f["cuts"]["30"][-1].update(
                line={"speaker": "A", "text": "I never wanted to win it this way", "delivery": "low"}),
        }
        for message, change in cases.items():
            with self.subTest(message):
                self.fight = copy.deepcopy(EXAMPLE)
                change(self.fight)
                self.assertIn(message, self.errors())

    def test_action_is_enforced(self):
        def slow(shots):
            for shot in shots:
                if shot["beat"] == "exchange":
                    shot["strikes"] = 1
        exchange = next(i for i, s in enumerate(EXAMPLE["cuts"]["30"]) if s["beat"] == "exchange")
        pause = next(i for i, s in enumerate(EXAMPLE["cuts"]["30"]) if s["beat"] == "hold" and i > 0)
        cases = {
            "'beat' is missing": lambda s: s[1].pop("beat"),
            "beat must be one of": lambda s: s[1].update(beat="rest"),
            "'strikes' is missing": lambda s: s[exchange].pop("strikes"),
            "at least one strike": lambda s: s[exchange].update(strikes=0),
            "will blur": lambda s: s[exchange].update(strikes=20),
            "is too few": slow,
            "two holds in a row": lambda s: s[pause - 1].update(beat="hold"),
            "stops the fight": lambda s: (s[pause].update(end=s[pause]["end"] + 1), s[pause + 1].update(start=s[pause]["end"])),
            "is exchanges": lambda s: [x.update(beat="move") for x in s[1:8]],
            "of the video is holds": lambda s: [x.update(beat="hold") for x in s[1:8]],
        }
        for message, change in cases.items():
            with self.subTest(message):
                self.fight = copy.deepcopy(EXAMPLE)
                change(self.shots())
                self.assertIn(message, self.errors())

    def test_first_real_take_would_now_be_rejected(self):
        """The plan behind it: 14 shots, 8 strikes, and no attack in about half of the time."""
        plan = [(2.6, 0), (1.6, 0), (1.6, 1), (1.8, 1), (2.2, 0), (1.8, 2), (1.8, 1), (1.8, 0), (2.2, 1),
                (1.6, 0), (2, 0), (2, 2), (2, 0), (5, 0)]
        at, shots = 0, []
        for length, strikes in plan:
            shots.append({"start": at, "end": at + length, "beat": "exchange" if strikes else "hold", "strikes": strikes})
            at += length
        errors = " | ".join(bp.check_action({"duration": 30, "shots": shots})[0])
        for message in ("is exchanges", "is holds", "is too few", "stops the fight"):
            self.assertIn(message, errors)

    def test_motion_rules_reach_the_prompt(self):
        text = bp.render_video(self.cut())
        self.assertEqual(text.count(" HOLD ("), sum(s["beat"] == "hold" for s in self.shots()))
        self.assertIn("Nothing freezes on contact", text)
        self.fight["style"]["medium"] = "2d"
        self.assertNotIn("Nothing freezes on contact", bp.render_video(self.cut()))

    def test_hands_cannot_change_without_showing_how(self):
        shots = self.shots()
        change = next(i for i, s in enumerate(shots) if s.get("change") and s["holds"] != shots[i + 1]["holds"])
        cases = {
            "holds something else": lambda s: s[change].pop("change"),
            "'holds' is missing": lambda s: s[2].pop("holds"),
            "is not in props": lambda s: s[2]["holds"].update(A="laser"),
            "in two hands": lambda s: s[2]["holds"].update(A="musket", B="musket"),
            "'holds' needs A and B": lambda s: s[2].update(holds={"A": "katana"}),
            "'where' has the wrong type": lambda s: s[2].update(where=3),
        }
        for message, edit in cases.items():
            with self.subTest(message):
                self.fight = copy.deepcopy(EXAMPLE)
                edit(self.shots())
                self.assertIn(message, self.errors())

    def test_missing_props_or_place_is_a_warning(self):
        del self.fight["props"]
        for shot in self.shots():
            shot.pop("holds")
            shot.pop("where")
        errors, warnings, _ = bp.check(self.fight, OPENART)
        self.assertEqual(errors, [])
        self.assertIn("'props' is empty", " ".join(warnings))
        self.assertIn("no 'where' in any shot", " ".join(warnings))

    def test_every_shot_repeats_hands_and_place(self):
        shots = self.shots()
        full, brief = bp.render_video(self.cut()), bp.render_video(self.cut(), references=True)
        self.assertEqual(full.count("In hand: "), len(shots))
        self.assertEqual(full.count("Where: "), len(shots))
        self.assertLess(brief.count("In hand: "), len(shots))
        self.assertIn("JANISSARY curved sabre and dagger", full)
        self.assertIn("DAGGER (first appears at the end of shot 13)", full)
        self.assertIn("Weapon: katana", bp.render_start_frame(self.fight))
        self.assertNotIn("Weapon: dagger", bp.render_start_frame(self.fight))

    def test_vertical_fights_keep_weapons_in_frame(self):
        self.assertNotIn("Tall 9:16", bp.render_video(self.cut()))
        self.assertIn("Tall 9:16", bp.render_video({**self.cut(), "aspect": "9:16"}))

    def test_dialogue_must_fit(self):
        shot = self.shots()[1]
        shot["line"] = {"speaker": "A", "text": "one two three four five six", "delivery": "low"}
        self.assertIn("will not fit", self.errors())
        shot["line"]["text"] = "「まだだ。」"
        self.assertIn("add 'translation'", self.errors())

    def test_real_people_are_stylized_and_not_quoted(self):
        for fighter in self.fight["fighters"]:
            fighter["origin"] = "named_person"
        self.shots()[1]["line"] = {"speaker": "A", "text": "No.", "delivery": "low"}
        self.assertIn("can be realistic", self.errors())
        self.assertIn("real person's mouth", self.errors())

    def test_famous_fight_needs_next_bout_and_hides_names(self):
        for fighter in self.fight["fighters"]:
            fighter["origin"] = "anime"
        self.assertIn("next_bout: missing", self.errors())
        self.assertIn("contains the name(s)", self.errors())

    def test_look_follows_the_fighters(self):
        cases = {
            ("anime", "anime"): "anime", ("anime", "cartoon"): "anime", ("cartoon", "cartoon"): "cartoon",
            ("cartoon", "real_world"): "cartoon", ("comic", "game"): "comic", ("game", "game"): "game",
            ("film", "real_world"): "stylized", ("named_person", "real_world"): "stylized",
            ("anime", "named_person"): "anime", ("real_world", "real_world"): "realistic",
        }
        for origins, family in cases.items():
            for order in (origins, origins[::-1]):
                with self.subTest(order):
                    self.assertEqual(bp.expected_family(set(order)), family)

    def set_style(self, origin, family, medium, **more):
        for fighter in self.fight["fighters"]:
            fighter["origin"] = origin
        self.fight["style"].update(family=family, medium=medium, **more)
        return " | ".join(bp.check_style(self.fight)[0])

    def test_wrong_look_is_rejected_unless_requested(self):
        self.assertIn("should look cartoon", self.set_style("cartoon", "anime", "2d"))
        self.assertEqual(self.set_style("cartoon", "anime", "2d", requested=True), "")
        self.assertEqual(self.set_style("real_world", "stylized", "3d", requested=True), "")

    def test_a_request_cannot_make_named_or_owned_fighters_realistic(self):
        for origin in ("named_person", "film", "anime"):
            with self.subTest(origin):
                self.assertIn("can be realistic", self.set_style(origin, "realistic", "live_action", requested=True))

    def test_mixed_fight_protects_only_the_named_person(self):
        self.fight["fighters"][0]["origin"] = "named_person"
        line = {"text": "No.", "delivery": "low"}
        self.shots()[1]["line"] = {**line, "speaker": "B"}
        self.assertNotIn("real person's mouth", self.errors())
        self.shots()[1]["line"] = {**line, "speaker": "A"}
        self.assertIn("real person's mouth", self.errors())

    def test_realistic_start_frame_is_not_an_illustration(self):
        self.assertIn("film still", bp.render_start_frame(self.fight))

    def test_next_bout_reaches_the_viewer(self):
        self.fight["next_bout"] = {"title": "Karate vs Muay Thai", "bridge": "Same problem"}
        fields = bp.youtube_fields(self.fight)
        for box in ("Description", "Pinned comment"):
            self.assertIn("Next bout: Karate vs Muay Thai. Same problem.", fields[box])
        self.assertIn("end screen over", bp.next_bout_help(self.fight))
        self.assertIn("related video", bp.next_bout_help({**self.fight, "aspect": "9:16"}))
        self.assertIn("too short", bp.next_bout_help({**self.fight, "cuts": {"20": self.shots()}}))

    def test_next_bout_shape(self):
        for bad in ("Karate", {"title": "x"}):
            self.fight["next_bout"] = bad
            self.assertIn("next_bout", self.errors())

    def test_stand_in_version_replaces_both_designs(self):
        for key, fighter in zip("AB", self.fight["fighters"]):
            fighter["stand_in"] = {**STAND_IN, "label": f"New {key}"}
        prompts = bp.build_prompts(self.fight, OPENART)
        for length in ("30s", "45s"):
            text = prompts[f"stand-in-2-video-{length}.txt"]
            self.assertNotIn("JANISSARY", text)
            self.assertNotIn("SAMURAI", text)
            self.assertIn("NEW A", text)
            self.assertIn(html.escape(text), bp.render_page(self.fight, prompts, OPENART))

    def test_hidden_detail_stays_out_of_pictures(self):
        self.fight["fighters"][0]["hidden"] = "a green eye"
        prompts = bp.build_prompts(self.fight, OPENART)
        self.assertIn("a green eye", prompts["2-video-30s.txt"])
        self.assertNotIn("a green eye", prompts["1-start-frame.txt"])

    def test_pictures_only_for_drawn_characters(self):
        page = lambda: bp.render_page(self.fight, bp.build_prompts(self.fight, OPENART), OPENART)
        self.assertNotIn("Add visual references", page())
        for origin in ("named_person", "film"):
            self.fight["fighters"][0]["origin"] = origin
            self.assertEqual(bp.pictured(self.fight), [])
        self.fight["fighters"][1]["origin"] = "anime"
        text = bp.build_prompts(self.fight, OPENART)["1-start-frame-with-pictures.txt"]
        self.assertIn("Image 1 is the design reference for JANISSARY, the fighter on the RIGHT", text)
        self.assertNotIn("Image 2", text)
        self.assertIn("Add visual references", page())

    def test_backup_only_when_the_model_is_long_enough(self):
        prompts = bp.build_prompts(self.fight, OPENART)
        self.assertIn("backup-model-3-video-30s.txt", prompts)
        self.assertNotIn("backup-model-3-video-45s.txt", prompts)
        del self.fight["cuts"]["30"]
        prompts = bp.build_prompts(self.fight, OPENART)
        self.assertFalse([name for name in prompts if name.startswith("backup")])
        self.assertNotIn("If faces keep changing", bp.render_page(self.fight, prompts, OPENART))

    def test_one_file_gives_a_prompt_for_each_length(self):
        prompts = bp.build_prompts(self.fight, OPENART)
        page = bp.render_page(self.fight, prompts, OPENART)
        for length in (30, 45):
            text = prompts[f"2-video-{length}s.txt"]
            self.assertTrue(text.startswith(f"{length}-second fight scene, {len(self.shots(str(length)))} shots"))
            self.assertIn(html.escape(text), page)
            self.assertIn(f"about {length * 35:,} credits", page)
        self.assertEqual([name for name in prompts if "start-frame" in name], ["1-start-frame.txt"])
        self.assertIn("Pick one length", page)

    def test_a_missing_length_is_a_question_not_an_error(self):
        del self.fight["cuts"]["45"]
        errors, warnings, prompts = bp.check(self.fight, OPENART)
        self.assertEqual(errors, [])
        self.assertIn("no 45s version", " ".join(warnings))
        self.assertNotIn("Pick one length", bp.render_page(self.fight, prompts, OPENART))

    def test_problems_name_the_length_they_are_in(self):
        self.shots("45")[1].pop("cut_on")
        self.assertIn("45s: shot 2: 'cut_on' is missing", self.errors())
        self.assertNotIn("30s:", self.errors())

    def test_written_fight_passes_without_warnings(self):
        errors, warnings, prompts = bp.check(RETOLD, OPENART)
        self.assertEqual((errors, warnings), ([], []))
        video = prompts["2-video-45s.txt"]
        self.assertIn("retell one known story", video)
        self.assertNotIn("they keep fighting until the cut", video)
        for file in ("1-start-frame.txt", "2-video-30s.txt", "2-video-45s.txt"):
            self.assertIn(RETOLD["world"]["scene"], prompts[file])

    def test_realistic_fights_need_no_canon(self):
        self.assertNotIn("canon", self.fight)
        self.assertNotIn("scene", self.fight["world"])
        self.assertEqual(self.errors(), "")
        prompts = bp.build_prompts(self.fight, OPENART)
        self.assertNotIn("STORY.", prompts["2-video-30s.txt"])
        self.assertNotIn("The story, for the comments", bp.render_page(self.fight, prompts, OPENART))

    def test_written_fight_follows_its_source(self):
        def untag(f, n):
            for shot in f["cuts"]["30"][:n]:
                shot.pop("canon", None)
        cases = {
            "canon: missing": lambda f: f.pop("canon"),
            "canon.status: must be one of": lambda f: f["canon"].update(status="maybe"),
            "needs at least 4": lambda f: f["canon"].update(beats=f["canon"]["beats"][:3]),
            "must be an https link": lambda f: f["canon"]["beats"][0].update(source="memory"),
            "every 'id' must be different": lambda f: f["canon"]["beats"][1].update(id="comes out"),
            "must be an object with": lambda f: f["canon"].update(beats=["a duel"]),
            "is not in canon.beats": lambda f: f["cuts"]["30"][0].update(canon="tea break"),
            "must be a beat id": lambda f: f["cuts"]["30"][0].update(canon=7),
            "the source tells it earlier": lambda f: f["cuts"]["30"][7].update(canon="hammer pits"),
            "is a key beat and no shot shows it": lambda f: f["cuts"]["30"][0].pop("canon"),
            "mark the ones": lambda f: [b.pop("key", None) for b in f["canon"]["beats"]],
            "end on a beat from the source": lambda f: f["cuts"]["30"][-1].pop("canon"),
            "of the time shows the written fight": lambda f: untag(f, 10),
            "world.around: missing": lambda f: f["world"].pop("around"),
            "world.around 1: 'source'": lambda f: f["world"]["around"][0].pop("source"),
            "canon.added": lambda f: f["canon"].pop("added"),
        }
        for message, change in cases.items():
            with self.subTest(message):
                self.fight = copy.deepcopy(RETOLD)
                change(self.fight)
                self.assertIn(message, self.errors())

    def test_franchise_world_is_described_and_sourced_piece_by_piece(self):
        cases = {
            "world.scene: 0 words": lambda w: w.pop("scene"),
            "'scene' has the wrong type": lambda w: w.update(scene=3),
            "no fact has": lambda w: w["facts"][0].pop("for"),
            "is not one of the landmarks": lambda w: w["facts"][4].update({"for": "moon"}),
            "give at least 4": lambda w: w.update(facts=w["facts"][:3]),
        }
        for message, change in cases.items():
            with self.subTest(message):
                self.fight = copy.deepcopy(RETOLD)
                change(self.fight["world"])
                self.assertIn(message, self.errors())

    def test_franchise_shots_keep_the_world_in_view(self):
        self.fight = copy.deepcopy(RETOLD)
        for shot in self.shots():
            shot["where"], shot["action"] = "grey plain", "{A} and {B} fight"
        self.assertIn("no wide shot shows two landmarks", " | ".join(bp.check(self.fight, OPENART)[1]))

    ARMIES = {"kind": "battle", "name": "two armies", "shows": "silver spearmen against a tide of black orcs"}

    def test_armies_fight_on_behind_the_duel(self):
        self.fight = copy.deepcopy(RETOLD)
        self.fight["world"]["around"] = [{**self.ARMIES, "source": "https://example.org"}]
        self.assertIn("30s: world: only 0% of the shots name the two armies", " | ".join(bp.check(self.fight, OPENART)[1]))
        for shot in self.shots()[:8]:
            shot["where"] += ", two armies beyond"
        self.assertNotIn("30s: world: only", " | ".join(bp.check(self.fight, OPENART)[1]))
        prompts = bp.build_prompts(self.fight, OPENART)
        for file in ("1-start-frame.txt", "2-video-30s.txt", "backup-model-3-video-30s.txt"):
            self.assertIn("TWO ARMIES: silver spearmen against a tide of black orcs.", prompts[file])
            self.assertIn("outside a wide ring of empty ground", prompts[file])
        self.assertIn("never stop fighting each other", prompts["2-video-30s.txt"])
        self.assertIn("No extra people joining the duel", prompts["2-video-30s.txt"])
        self.assertIn("silver spearmen", bp.render_page(self.fight, prompts, OPENART))

    def test_a_creature_that_arrives_is_hidden_until_then(self):
        prompts = bp.build_prompts(RETOLD, OPENART)
        self.assertIn("GREAT EAGLE (not seen before shot 21, acts only in shots that name it)", prompts["2-video-45s.txt"])
        for file in ("1-start-frame.txt", "2-video-30s.txt"):
            self.assertNotIn("GREAT EAGLE", prompts[file])
            self.assertIn("DARK HOST", prompts[file])

    def test_who_is_around_has_the_right_shape(self):
        cases = {
            "must be a list of objects": "armies",
            "'name' is missing": [{"kind": "battle", "shows": "x"}],
            "'kind' must be one of": [{**self.ARMIES, "kind": "party"}],
            "stands by itself": [self.ARMIES, {"kind": "alone", "shows": "nobody"}],
        }
        for message, around in cases.items():
            with self.subTest(message):
                self.fight["world"]["around"] = around
                self.assertIn(message, self.errors())
        self.fight["world"]["around"] = [self.ARMIES]
        self.assertEqual(self.errors(), "")
        self.fight["world"]["around"] = [{"kind": "alone", "shows": "an empty beach"}]
        self.assertNotIn("AROUND THE DUEL", bp.render_video(self.cut()))

    def test_what_if_fight_borrows_but_is_free(self):
        self.fight = copy.deepcopy(RETOLD)
        self.fight["canon"]["status"] = "what_if"
        self.shots()[7]["canon"] = "hammer pits"
        self.assertEqual(self.errors(), "")
        for shot in self.shots():
            shot.pop("canon", None)
        errors, warnings, prompts = bp.check(self.fight, OPENART)
        self.assertEqual(errors, [])
        self.assertIn("30s: canon: no shot uses a beat", " | ".join(warnings))
        self.assertNotIn("STORY.", prompts["2-video-30s.txt"])

    def test_written_result_may_be_a_draw(self):
        self.fight = copy.deepcopy(RETOLD)
        self.fight["winner"] = "draw"
        self.assertEqual(bp.check(self.fight, OPENART)[1], [])

    def test_page_shows_which_shots_come_from_the_source(self):
        page = bp.render_page(RETOLD, bp.build_prompts(RETOLD, OPENART), OPENART)
        self.assertIn("This fight is in the story, and the video follows it.", page)
        self.assertRegex(page, r"mars his face[^<]*<small>\(45s: shot 21\)")
        self.assertIn("Know the original?", page)
        self.assertNotIn("Who did you have winning?", page)

    def test_book_characters_are_drawn_without_pictures(self):
        self.assertEqual(bp.expected_family({"book", "real_world"}), "stylized")
        self.assertEqual(bp.pictured(RETOLD), [])
        self.assertIn("can be realistic", self.set_style("book", "realistic", "live_action", requested=True))

    def test_page_escapes_text(self):
        self.fight["title"] = "<script>x</script>"
        page = bp.render_page(self.fight, bp.build_prompts(self.fight, OPENART), OPENART)
        self.assertNotIn("<script>x", page)


if __name__ == "__main__":
    unittest.main()
