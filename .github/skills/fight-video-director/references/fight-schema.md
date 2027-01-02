# fight.json

Refer to the fighters as `{A}` and `{B}` in `logline`, `rule`, `start_frame` and every shot. The script puts in the right labels, for both the main and the stand-in version. Never write a character's name anywhere except `title`, `fighters[].name` and `youtube`.

| Field | What to write |
| --- | --- |
| `title` | `Gojo vs Kakashi` |
| `aspect` | `16:9` or `9:16` |
| `logline` | The fight in one sentence |
| `rule` | How the two abilities clash, in one or two sentences |
| `winner` | `A` or `B`. `draw` and `open` (the last image leaves it undecided) are only for when the user asks for one or plans a rematch, and give a warning. It must match what the last shot shows, in every cut |
| `outcome` | One to three plain sentences: how the fight ends, why that is the result, and what fans of the loser can argue. `{A}` and `{B}` become names. Printed with `winner` as a private note at the top of the pack, never in the prompts or YouTube text |
| `style.family` | `anime`, `cartoon`, `comic`, `game`, `stylized` or `realistic`. Follows from the fighters, see "Looks" in directing.md |
| `style.medium` | `2d`, `3d` or `live_action`. Anime and comic are 2d, game is 3d, cartoon and stylized are either, realistic is live_action |
| `style.requested` | Optional. `true` only when the user asked for a look that differs from the table |
| `style.look`, `style.avoid` | See "Looks" in directing.md. Only what a still picture can show |
| `style.motion` | Optional. How it moves: smear frames, stepped motion, real weapon weight. Nothing slow or still. Left out of the pictures |
| `fighters` | Exactly two. First is A, on the left. Second is B, on the right |
| `fighters[].origin` | `anime`, `cartoon`, `comic`, `game`, `book`, `film`, `named_person` (a recognizable real person) or `real_world` (an invented fighter of a real kind) |
| `fighters[].label` | Two or three visual words, printed in capitals |
| `fighters[].look` | Hair, eyes, face, build, posture |
| `fighters[].outfit` | Item by item |
| `fighters[].hidden` | Optional. Anything covered at first and revealed later, such as an eye under a blindfold. Left out of the pictures, so they do not give it away |
| `fighters[].voice` | Pitch and manner |
| `fighters[].power` | What it looks like when used, not its official name |
| `fighters[].color` | Power color, different for each |
| `fighters[].stand_in` | Optional, and left out by default. Only when OpenArt refused the fight or the user asks for new characters. `label`, `look`, `outfit` of a new character who can perform the same shots. Change hair, face, silhouette and costume, not just the color. Add `hidden`, `power` or `color` here only if they should differ too |
| `props` | Every weapon or object in a hand: `{"gold sword": "description with a size"}`. A broken or changed one is a separate entry. The start frame shows what shot 1 `holds`, so leave weapons out of `outfit`. Not needed for unarmed fights |
| `arena.place`, `arena.light`, `arena.reactive` | Where, light, how it shows force |
| `start_frame` | Poses, distance, camera height, and the landmark seen between the fighters |
| `world.name`, `world.when` | The place and its moment: `Itsukushima, Japan` and `1550s, low tide at dawn`. Printed in prompts only for a historical place |
| `world.basis` | `canon` (from a franchise), `historical` (a real place) or `invented`. Famous characters need `canon` |
| `world.scene` | Franchise places only, and required there: 30 to 120 words on what this place is, what just happened here, ground, sky, air. See canon.md |
| `world.around` | Who else is there: a list of `{"kind", "name", "shows", "source"}`. `kind` is `battle` (armies fighting behind the duel), `creatures`, `watchers` or `alone`. `enters: true` for a group that arrives later. Required, with sources, when `canon.status` is `written`; otherwise only if the setting has one. Name it in `where`. See canon.md |
| `world.landmarks` | Two to four: `{"sea gate": "shape, material, color and where it stands"}`. Use the same names in `where` |
| `world.details` | Small things near the fighters, for close shots |
| `world.avoid` | Optional. What does not belong: wrong century, wrong country, things not built yet |
| `world.facts` | List of `{"shows": "what you found, in your own words", "source": "https://..."}`. At least two, unless invented. A franchise place needs four, and each landmark one with `"for": "its name"`. Shown on the page, not in prompts |
| `world.liberties` | Optional. What you made up or could not confirm. Shown on the page |
| `world.requested` | Optional. `true` only when the user asked for a place outside the franchise |
| `canon` | Required with a franchise fighter, otherwise left out. See "Canon" below |
| `cuts` | One shot list per length: `{"30": [shots], "45": [shots]}`. The key is the length in whole seconds, 3 to 45. Write both unless the user asked for one length. Everything outside `cuts` is shared, so it must be true for both |
| `ask` | The closing question to viewers, spoken by an off-screen announcer over the last shot of every cut: `Which two warriors should meet next?` Up to 9 words, in English unless the user asks. No names |
| `sound` | The sound bed and key effects. "No music" is added for you |
| `next_bout` | `title` of an original fight, and a one-line `bridge` to it. Required unless both fighters are `real_world`. See audience.md |
| `youtube` | `title` (up to 100 characters), `hook` (one sentence), `tags` (list), `thumbnail`, `pinned_comment` |

If there are stand-ins, they use the same shots, so do not mention clothing or hair in a shot unless both designs have it.

## Canon

For franchise fights. Shown on the page, never in the prompts. How to fill it in: canon.md.

```json
"canon": {
  "status": "written",
  "source": "The Silmarillion, chapter 18. The book is the version followed",
  "beats": [
    {"id": "hammer pits", "key": true, "shows": "He leaps aside each time, and the hammer tears smoking pits", "source": "https://..."}
  ],
  "added": "What we filled in between the beats",
  "left_out": "What the video skips, and why"
}
```

`status` is `written` (the source tells this fight, at least four beats) or `what_if` (it does not, at least two things from the source). Beats are in the story's order. A shot names the ones it shows: `"canon": "hammer pits"`, or a list. Leave it out of a shot that is ours.

## A shot

```json
{
  "start": 4.0, "end": 6.2,
  "beat": "exchange", "strikes": 3,
  "camera": "LOW ANGLE MEDIUM, fast tracking right",
  "where": "wet sand, sea gate behind",
  "holds": {"A": "empty hands", "B": "short staff"},
  "action": "{B} whips a kick at the head. {A} ducks under it, drives a palm into {B}'s guard and follows with a knee that sends him skidding back three metres, heels cutting two lines in the sand.",
  "change": "{B} has lost the staff in the surf",
  "impact": true,
  "line": {"speaker": "B", "text": "「まだだ。」", "translation": "Not yet.", "delivery": "low, out of breath"},
  "sound": "one dry thud, sand spraying",
  "cut_on": "{B}'s heels cutting the sand"
}
```

`beat` is `exchange`, `move` or `hold`; see "Action" in directing.md. `strikes` is needed on exchanges: count every attack named in `action`, whether it lands or not. `where` is the ground and one landmark, in a few words, using a name from `world.landmarks` when that shot looks toward it. `holds` is what each fighter has in hand when the shot starts: a name from `props`, a list of names, or `empty hands`. `change` describes the result when hands, weapons or the place are different at the end; the next shot's `holds` must match it. `impact`, `line` and `sound` are optional. `cut_on` is needed on every shot but the last. `speaker` is `A`, `B` or `announcer`.

## What the checker enforces

- A warning if the 30 or the 45 second cut is missing. Every rule below applies to each cut by itself, and messages start with its length.
- Shots start at 0, touch each other, and end exactly at the length of the cut.
- Each shot is at least 1 second, and the last at least 2 with no impact frame.
- At least 55% of the time is exchanges, at most 30% is holds, and no two holds touch. The first hold is at most 2 seconds, the last 4, any other 1.5.
- With `props`: every shot has `holds`, names exist, nobody shares a prop, and hands never change between shots without a `change`. A warning over three changes.
- A warning when weapons are used without `props`, or a shot has no `where`.
- Every fight has a `world` with landmarks, and sources unless it is invented. Famous characters get a canon place. A warning when a landmark is never named in a cut, or fewer than 40% of its shots name one.
- A franchise fight has `canon`. Its world has a `scene`, four facts and a source for every landmark. A warning when fewer than 60% of the shots name a landmark, or no wide shot shows two.
- A `written` fight shows its beats in order, every `key` beat in every cut, at least 70% of the time, and ends on one. What is ours is listed in `added`.
- A `written` fight says who is around it. A warning when fewer than 40% of the shots name a battle, when no shot names another group, or for more than three groups.
- At least 0.7 strikes a second over the whole video, at most 2.5 a second in one shot.
- Every camera names a framing, and no two shots in a row share a camera.
- At most 4 impact frames, only in 2D. At most 4 spoken lines. Speech stays under 2.6 words, or 7 Japanese characters, per second.
- `ask` is a question and fits in the last shot, after any line spoken there.
- The look matches the matchup, unless `style.requested` is true.
- Realistic only when both fighters are `real_world`.
- A famous matchup names its next bout.
- No gore words. No names in prompts, except for `real_world` fighters and historical places.
- A named person never has a spoken line.
- Prompt length within OpenArt's limit. Title and tags within YouTube's.
