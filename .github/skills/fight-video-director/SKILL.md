---
name: fight-video-director
description: Turns a versus idea such as "Gojo vs Kakashi", "Samurai vs Janissary" or "Tyson vs Ali" into a complete OpenArt pack for an AI fight video in two lengths, 30 and 45 seconds - story, a researched canon or historical world, the written fight retold beat by beat when the story has one, start frame prompt, a timed shot-by-shot video prompt for each length, settings, credit cost, backups and YouTube text, on one page with Copy buttons. Use it whenever the user names two fighters, asks who would win, wants a fight, battle, versus or crossover video, wants a fight prompt for OpenArt or Kling, or reports what went wrong in a fight take, even if they never say "skill" or "prompt".
---

# Fight Video Director

The user names a matchup. You do all the thinking, and they only paste and press Generate on OpenArt. Judge every choice by that: if the user would have to write, decide or look something up, the pack is not finished.

You write one file, `fight.json`. The script `scripts/build_pack.py` checks it and builds everything else. Never write the prompts by hand, because the script keeps the timings, limits and wording right.

## Workflow

### 1. Take the idea

Two fighters are enough. Do not interview the user. Use these defaults and say which you used:

| Choice | Default | Change it when |
| --- | --- | --- |
| Length | Both: a 30 second and a 45 second cut, each with its own video prompt. The user picks one on OpenArt | They ask for one length only. 45 is the maximum |
| Shape | 16:9 | They say Shorts, Reels or TikTok: 9:16 |
| Look | Follows the fighters: anime fights look like anime, cartoon fights like cartoons, real-world fighters look realistic. Mixed matchups and exceptions are in "Looks" in `references/directing.md` | They name a look |
| Speech | Anime: 2 or 3 short Japanese lines. Others: English, or none | They ask |
| Winner | You pick one clear winner, by one clever moment, close enough to argue about | The story already tells this fight: the winner it gives. They name a winner, or ask for a draw, an open ending or a rematch |

Ask one question only when the matchup itself is unclear, for example a name shared by two characters.

**Franchise or not?** If either fighter comes from a book, film, show, comic or game, read `references/canon.md` now and answer its first question: did this fight happen in the story? If it did, you retell it, and the source decides the order, the turn and the winner, not you. Fights between real-world fighters, such as ninja vs pirate, skip that file and keep the realistic look.

If you are not sure what a fighter looks like or does, search the web. A wrong eye color or a missing signature move is the first thing fans comment on.

### 2. Check the matchup

- **History, martial arts styles, mythology, original characters:** go ahead. Real-world fighters who are nobody in particular are shown realistically.
- **Anime, cartoons, books, film, comics, games:** go ahead with the real characters, as unofficial fan work. Do not add copyright reminders; the README covers that. These fights bring in viewers, and each one names a `next_bout` that leads them to an original fight: read `references/audience.md`.
- **Real, named people:** this is the one exception to "real world means realistic". Make it a clean sporting contest in a clearly drawn or sculpted style. Never live action, never a face photo as a reference, no invented quotes (use an announcer), nothing humiliating. End on the bell, a decision or mutual respect. OpenArt bans fakes that show a person doing or saying what they did not.
- **Decline** private people, children as real people, and fights built on hatred of a group. Offer another matchup.

Fighters are described by how they look, not by name. A description controls the picture better and stops the model from mixing in its own idea of the character. It is not a way around a filter: if OpenArt refuses a prompt, do not reword it to slip through. Offer another matchup, or the same fight with newly invented characters: add a `stand_in` to each fighter and rebuild.

**Reference pictures.** For anime, cartoon, comic and game characters, the pack asks the user to upload one picture per character with the start frame, and the script writes a prompt for that. It keeps the design right better than words alone. The pictures go into Nano Banana 3, never into Kling 4.5, which takes only the start frame. Still describe both fighters fully, because the video prompt relies on it. There is no picture step for invented fighters (the prompt is enough), book characters (no official design), named real people or film characters (a picture would show a real face). To reuse invented fighters in a later video, the user can upload the start frame they liked.

### 3. Find the story

Read `references/directing.md` now. It holds the craft: the one-rule idea, act structure, the world, how much action, rhythm, camera, impact frames, sound.

For a fight the story already tells, collect its beats first (`references/canon.md`), then read the list below as things to find in the source, not to invent.

Before any shots, write:

1. **The rule**: the one thing that makes this pairing interesting, built from how the two powers clash.
2. **The logline**: the whole fight in one sentence. If you cannot, change the rule.
3. **The turn**: the moment the losing side finds a way to shut the other's power down.
4. **The ending**: a quiet image that shows who won. Viewers came to find out, and a close win still starts an argument in the comments. Record the result in `winner` and `outcome`: the page shows it to the user as a private note, so say plainly who wins and why. Keep the result out of the title, thumbnail, description and pinned comment, so nobody learns it before watching.
5. **The question**: `ask`, the announcer's closing words asking viewers which matchup they want next. Every video has one, in every length.
6. **The world**: the exact place and moment. Famous characters fight in a real location from one of their stories, described the way the source describes it (the books first, where there are books). Real fighters get a real place and period. Search for it and open the pages every time, even when you think you know it, because the details and the date are what fans check. See "World" in `references/directing.md`, and for a franchise place also "The world" in `references/canon.md`.

### 4. Write fight.json

Read `references/fight-schema.md` for the fields and limits, and look at `references/example-fight.json` for the level of detail, or `references/example-canon-fight.json` for a franchise fight. Viewers come for the fighting, so write the exchanges first and fit the pauses between them.

Write two shot lists under `cuts`: `"30"` first, then `"45"`. They share the fighters, the place, the start frame, the rule and the ending, so one picture serves both. The 45 second cut is not a stretched 30: it adds a second twist, or, when the story already tells the fight, more of its own events. See "Two lengths" in `references/directing.md`.

Save to `fights/<fighter-a>-vs-<fighter-b>/fight.json` in the working folder.

Then walk through each cut once, following only the weapons and the ground: who holds what, how long it is, where they stand. Fill in `props`, `holds`, `where` and `change` from that walk. This is where takes go wrong most often. See "Weapons and place" in `references/directing.md`.

### 5. Build

```sh
python <skill folder>/scripts/build_pack.py fights/<slug>/fight.json
```

Fix every ERROR. Treat a WARN as a question: change it, or have a reason. Then read `prompts/2-video-30s.txt` and `prompts/2-video-45s.txt` once as a director. Can you see each shot? Does each one hand something to the next? Is it always clear who is where? With the fighters covered up, would a fan still know the place? For a fight from the story, lay the prompt beside the source: is anything out of order, missing, or there only because you wrote it? Are the armies or creatures of that moment in it? Are both fighters busy in every shot not marked HOLD, and does each `strikes` number match the attacks you named?

If you cannot run Python, follow the same section order as the example's output and check the limits in the schema yourself. Say that the automatic check did not run.

### 6. Refresh the OpenArt facts, if you can

If OpenArt tools are connected, confirm the model is still listed and check the draft price for each length (`openart_model_list`, `openart_model_cost`). If something changed, edit `assets/openart.json` and rebuild. If the tools are missing, use the file as it is; the page shows the date it was checked.

### 7. Hand it over

Give the user `fight-pack.html`, which has every prompt, setting and link in order. Keep the message short: the rule of the fight in one line, the world and why it fits, for a franchise fight whether it is retold or invented and what you added, what the 45 second cut adds, the draft cost of each length, the next bout, and anything they must decide. If the next bout has no pack yet, offer to make it.

If OpenArt tools are connected, offer to make the start frame for them, with its price. Then they only have to pick it from History. Generate nothing, image or video, until they say yes, because every generation spends their credits.

## When a take comes back wrong

The user reports a problem, usually with a time, and may send the video. If `ffmpeg` is installed, take four stills a second with the time on them, more around weapons and hits, and find the cuts. Compare them with the shot list, then go through them again following one thing at a time: each weapon, each hand, the ground, the sides, the faces. Report everything you find, not only what the user named. A quiet stretch that is in the plan needs a new plan, not another take. Say that you worked from stills.

Ask which length it was if you cannot tell from the time or the video. If it is a new kind of mistake, add the lesson to `references/directing.md` too, when the skill is yours to edit. Find the shot in that cut in `fight.json`, look the problem up in the table at the end of `references/directing.md`, change only what is needed, and rebuild. If the other cut has the same shot, fix it there too. Tell them which shot changed and whether the start frame must be remade (only if the problem is already visible in it). Otherwise keep it, because it is what holds the look together.

A franchise pack made before `canon` existed will not rebuild until you add `canon`, `world.scene` and the sourced facts. Research and add them, but leave shots that worked alone.

Suggest at most three rounds. If each take has a different good part, tell them to upgrade those takes and cut the best parts together. That costs less than chasing one perfect take.

## Reference files

- `references/directing.md`: story, world, rhythm, camera, looks, sound, and fixes. Read for every fight.
- `references/canon.md`: franchise fights only. Retell or invent, collecting beats, describing the world as the source does, armies and creatures in the background, staying inside the prompt limit.
- `references/audience.md`: how famous fights lead viewers to original ones. Read for every fight with famous fighters, and when the user asks what to make next.
- `references/fight-schema.md`: every field of `fight.json` and what the checker enforces.
- `references/example-fight.json`: a complete fight that passes.
- `references/example-canon-fight.json`: a fight retold from a book, Fingolfin vs Morgoth, that passes.
- `references/tutorial-notes.md`: where each technique came from and why some were left out. Read only when asked, or when changing this skill.
- `assets/openart.json`: models, links, limits and prices.
