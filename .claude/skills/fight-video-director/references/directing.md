# Directing a fight

Contents: story, acts, rhythm, camera, impact, looks, characters, place, sound, live action, fixes.

## Story: the powers write it

Two strong people trading punches is boring, because halfway through you know who wins. Start from how the two abilities interfere with each other.

Shapes that work:

- **Untouchable vs adaptive.** One cannot be reached, the other learns from every failure.
- **Shutdown.** One fighter finds a way to remove what the other depends on, and the other finds a leftover of it. (A sound fighter sealed in silence can still use a heartbeat.)
- **Effort vs ease.** One gives everything, the other barely notices, until one small thing changes.
- **Test, not grudge.** The stronger one wants to be proven wrong.
- **Tool vs tool.** For history: reach against speed, armor against edge, formation against duel.
- **Silly stakes.** Two titans fight over something tiny.

Plant the winning move early. If a clock, puddle or loose strap decides the fight, show it in the start frame.

## Acts

| Act | Share | Job |
| --- | --- | --- |
| Standoff | 10-15% | Who, where, how far apart. One breath of stillness |
| First clash | 20% | Close contact. The rule shows itself |
| The rule bites | 25% | One side is clearly in trouble |
| The turn and the peak | 30% | The shutdown, the answer, the biggest hit |
| Quiet ending | 10-15% | Slow, almost silent, one image worth arguing about |

## Rhythm

The main thing that makes AI fights look cheap is everything moving at one floaty speed. Build contrast:

- Shots of 1.2 to 2.5 seconds, with a few held longer. 30 seconds takes about 13 to 17 shots. 45 seconds takes about 20 to 28.
- Before a big hit, one still or slow shot. After it, a reaction shot.
- One main action per shot. If you write "then" twice, split the shot.
- Every attack is wind-up, contact, reaction. Always say where the other fighter ends up.
- Each shot ends on something the next one picks up: eyes look, cut to what they see; a hand throws, cut to the thing in flight. Put that in `cut_on`.
- Close distance at least once: a punch, a dodge, a knee, a kick. Beams from far away get dull.

## Camera

Give each shot a framing and one move: `LOW WIDE, slow push-in`. Capital letters for the framing help.

Useful set: extreme close-up, close-up, medium, low angle, over-the-shoulder, POV, top-down, wide, extreme wide.
Useful moves: locked, push-in, pull-back, tracking, whip pan, crane up, crane down, handheld, half orbit.

- Never the same camera twice in a row.
- After every two or three tight shots, one wide or top-down shot so viewers can find both fighters.
- Include one jump in scale: an eye filling the screen, then two tiny figures under a huge sky.
- Use top-down for a shockwave crossing the ground.
- Keep A on the left and B on the right. If they swap, show the move that swaps them.

## Impact

`"impact": true` asks for one or two frames of black and white ink on contact. It is the strongest anime effect and it wears out fast: two or three in 30 seconds, never two shots in a row, never in the ending. It is a drawn effect, so use it only in 2D, and leave it out of gentle or comic scenes.

Show force through the world: cracking stone, a trench in the grass, a coat snapping in the wind, water jumping off the ground. No blood. It gets prompts refused and limits ads.

## Looks

The look follows where the fighters come from. Set `origin` on each fighter, then take the family from this table. The checker enforces it.

| Matchup | Family | Default look |
| --- | --- | --- |
| Anime vs anime | `anime` | Modern action TV anime, or the look that suits both shows |
| Cartoon vs cartoon | `cartoon` | Classic TV cartoon, or rounded 3D cartoon if both come from 3D films |
| Comic vs comic | `comic` | Bold comic print |
| Game vs game | `game` | Stylized 3D game cinematic |
| Real-world fighters who are nobody in particular: samurai vs janissary, karate fighter vs Muay Thai fighter, boxer vs wrestler | `realistic` | Period or modern film, live action |
| Named real people, and film characters, whose faces belong to actors | `stylized` | Bold comic print or sculpted stop motion. Never realistic |

**Mixed matchups** take the first family present in this order: anime, comic, cartoon, game, stylized, realistic. So anime vs cartoon is anime, cartoon vs samurai is cartoon, and a karate fighter vs a named boxer is stylized. Draw both fighters with the same line, shading and light. Let the outsider keep its own body shape: a round cartoon body among sharp anime lines is part of the joke.

If the user asks for another look, use it and set `style.requested` to `true`. That cannot make a named person or an owned character realistic.

"Named" means a real person people could recognize, living or dead, for whom photos or film exist. Figures known only from paintings and chronicles can be `real_world`. Realistic fighters are invented faces: never describe one so that it resembles a famous person.

One scene, one look. Fighters from two shows must be redrawn in the same style, or the picture looks like a collage. Do not write only "anime style", which drifts to glossy 3D. Name line, shading, color, texture, and what to avoid.

| Look | Good for | Write something like |
| --- | --- | --- |
| Modern action TV anime | Speed, most crossovers | Hand-drawn 2D, raw ink lines of uneven weight, sharp two-tone cel shading, flat color, painted backgrounds (motion: smear frames, held poses) |
| 1990s cel anime | Grit, night, rain | Hand-painted cels, sharp ink outlines, film grain, muted shadows. Fast detail gets rough |
| Classic TV cartoon | Cartoon matchups | Clean even outlines, simple rounded shapes, flat bright color, simple painted backgrounds, squash and stretch in poses (motion: snappy, exaggerated anticipation) |
| Rounded 3D cartoon | Characters from 3D films | Soft rounded 3D shapes, oversized eyes and hands, clean matte surfaces, warm studio light |
| Game cinematic | Game matchups | Stylized 3D, sculpted armor and cloth, dramatic rim light, painterly textures, slightly exaggerated proportions |
| Painterly storybook | Mood, comedy | Soft watercolor backgrounds, gentle line, warm light. Weak for brutal hits |
| Bold comic print | Real athletes, heroes | Heavy brush ink, halftone dots, limited palette, exaggerated shapes |
| Sculpted stop motion | Real athletes, humor | Carved clay figures, thumbprints, miniature set (motion: stepped, 12 frames per second) |
| Ink and woodblock | Samurai, myth | Brush ink, rice paper texture, flat mineral color |
| Period film, live action | Warriors from history | Photorealistic, 35mm film, natural light, real wool, steel and mud (motion: weighty, deliberate) |
| Modern film, live action | Martial arts, today's fighters | Photorealistic, handheld film camera, natural skin and sweat, real gym, ring or street light (motion: weighty, real balance and footwork) |

For 2D, `avoid` should always include: 3D rendering, plastic gloss, smooth gradients, floaty motion. For a cartoon, add: anime faces. For realistic, use: video game look, plastic skin, cartoon proportions, weightless movement.

Describe a look by its craft, not by a studio, artist or show title.

## Characters

- Make them different at thumbnail size: hair, silhouette, main color.
- Label: two or three visual words, such as `WHITE-HAIRED SORCERER`. The label is repeated in every shot, so it must never fit both fighters.
- Outfit: item by item, with one mark near the hands or shoulders so close-ups still show who it is.
- Each gets a power color. Viewers follow the fight by color.
- Give each a voice, even when silent: it colors breaths and effort sounds.

## Place

Choose a place that takes part: rain that becomes glass, sand that shows footwork, lanterns that swing with every blow. `reactive` says how it shows the force. Avoid crowds close to the action, because they turn into extra fighters.

## Start frame

The video begins on this picture, so it must allow the first move. Both full bodies, both pairs of feet, hands visible, a wide gap between them. If they stand too close, make the first action a retreat.

## Sound

The model makes sound with the picture. Give one bed (rain, wind, arena hum), then the few effects that matter, tied to shots. A drop to near silence before the biggest hit does more than a louder hit. The prompt always asks for no music, so a track can be added later without a clash.

Dialogue: two or three very short lines, on shots where the speaker's face is visible. Japanese makes an anime fight feel like a real episode. Always add the translation. The voice may start a second or two away from the plan, so subtitles are timed by ear.

## Live action

Slower and heavier. Fewer cuts (2 to 3.5 seconds), more footwork and breathing, real weapon weight, no power colors beyond a cloth or shield. Set `power` to a fighting method and `color` to the main cloth color. Correct gear matters: check the century, armor and weapon of both sides.

## Fixing a take

| What the user sees | Change |
| --- | --- |
| A famous character looks wrong from the first moment | Remake the start frame with a clearer reference picture |
| A face or outfit drifts | Add the missing detail to `look` or `outfit`. If it still drifts, use the backup model with character pictures |
| Slow and floaty | Shorten the middle shots, put a still shot before each big hit |
| Middle is a blur or chaos | One action per shot, closer to 2 seconds, add a wide shot, use locked or tracking cameras |
| Same rhythm throughout | Vary shot lengths and angles |
| Hits feel weak | Write the reaction and where the body lands. Add sound to the hit |
| Opening rushes by | Give the first shot 2.5 to 3 seconds |
| Predictable | Strengthen the turn: a shutdown and an answer |
| Someone comes from nowhere, or an object appears | Show it in an earlier shot, name who throws it |
| A detail turns up in the wrong shot | Repeat it in the shot where it belongs |
| Glossy 3D look | Strengthen `avoid`, remake the start frame if it is already there |
| Extra fingers, bad hands | Remake the start frame with clear hands, keep hands off close-ups |
| Text or logos appear | Remake the start frame without writing on clothes |
| Wrong person speaks | Put the line on a close-up with only the speaker in view |
| Everything good except the end | Rebuild a short fight.json with only the last shots and cut it on |
| Refused by OpenArt | Offer another matchup, or add a `stand_in` for each fighter and rebuild. Do not disguise it |
