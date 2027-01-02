# Directing a fight

Contents: story, acts, two lengths, action, weapons and place, rhythm, camera, impact, looks, characters, world, start frame, sound, live action, fixes.

## Story: the powers write it

This section is for fights you invent. If the story already tells the fight, follow `canon.md`: its rule, turn and winner come from the source.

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
| Standoff | 5% | Who, where, how far apart. Someone is already starting to move |
| First clash | 25% | Close contact within the first 2 seconds. The rule shows itself |
| The rule bites | 25% | One side is clearly in trouble |
| The turn and the peak | 35% | The shutdown, the answer, the longest exchange, the biggest hit |
| Quiet ending | 10% | Slow, almost silent, one image that shows who won |

**Someone wins.** People click a versus video to find out who wins, so an ending without a result feels like a cheat. Make the win close and let it turn on one clever moment planted earlier: that gives fans of the loser something to argue about. The last shot must show the result without words or gore, and with the sound off. The loser lowers the weapon, kneels, bows or steps back; the winner stays upright. Two blades at two throats is a tie, so if you use one, add the detail that breaks it and let the loser see it.

Save a draw or an open ending for when the user asks for one or plans a rematch.

**The last words belong to the viewers.** Every video closes with `ask`: an off-screen announcer asks which matchup they want next. Write it in the flavor of this fight ("Whose style should step in next? Tell us."). Give the ending image a second or two of quiet first, so size the last shot for the image, any final line, and the question. It is spoken because the model cannot write clean text on screen; it also goes in the subtitles for people who watch without sound.

## Two lengths

Every fight is written twice, at 30 and at 45 seconds. Write the 30 first. It must be a complete story by itself.

The 45 second cut has the same start frame, rule and ending. The extra 15 seconds go between the turn and the peak, on **a second twist** (a fight retold from a story gets more of the story instead, see `canon.md`):

- Let the first turn work, then take it away. The winner of the moment loses their weapon, footing or sight, or the place changes.
- Build it from something already planted: the stone that cracked earlier, the rising water, the thrown weapon.
- Move to a new spot or a new kind of fighting, such as blades to grappling, so the middle does not repeat itself.
- Keep the first shots the same if they work. Pick the story up again before the final exchange.

Do not stretch shots, add stares or repeat an exchange to fill the time. If the long cut feels like the short one played slowly, the second twist is missing.

| | 30 seconds | 45 seconds |
| --- | --- | --- |
| Shots | 13 to 16 | 20 to 26 |
| Strikes | 25 to 35 | 38 to 55 |
| Turns | One | Two |

## Action: keep them fighting

The model films the plan it gets. The first real take from this skill matched its shot list almost cut for cut and looked good, but it felt slow, because half of the planned shots were stares, nods and pauses and the others held one attack each. So plan the action first, then place the pauses.

Every shot has a `beat`:

| Beat | What it is | How much |
| --- | --- | --- |
| `exchange` | Attacks thrown, landed, blocked or dodged. Give the number in `strikes` | At least 55% of the time, better 65 to 75% |
| `move` | Whole bodies travelling: a sprint, a leap, a crash, a chase | Fill between exchanges |
| `hold` | A stare, a breath, a line, the ending | At most 30%, better 25%. One second is enough in mid-fight |

- **Count the strikes.** 25 to 35 in 30 seconds, 38 to 55 in 45. The checker wants at least 0.7 a second overall and no more than 2.5 a second inside a shot.
- **Write a chain, not a blow.** Name two to five attacks in the order a trained body would throw them: jab, cross, shin kick. "They fight" or "a flurry" gives you waving arms.
- **Both fighters act in every exchange.** One throws, the other blocks, slips, gives ground, answers. Nobody stands and receives.
- **Cover ground.** Drive someone across the floor, around a post, into a wall. Change the place in the room with every exchange.
- **End in motion.** Cut while a kick swings through or a body lands. If the action finishes on a touch or a pose, the model reaches it early and freezes there for the rest of the shot.
- **Put story inside the action.** A look or a grin can happen while somebody is still walking in. Give it its own shot only when it turns the fight.
- **Get close.** Medium and wide-medium shots with a moving camera carry action best. In an extreme wide or straight top-down shot the same fight looks almost still, so use those for a big shape such as a shockwave, or a jump in scale.

What keeps the picture steady is the start frame, the same descriptions in every shot, clear sides, and named moves. Leave those alone when you add action.

## Weapons and place: what the model forgets

Faces and clothes hold, because the start frame shows them. Everything that changes after it does not: the model draws each shot almost fresh. In the second real take a snapped sword flew off whole with its hilt, came back at four different lengths, and ended as a splinter stuck in the other man's chest. So write the state down in every shot.

- **Props.** List each weapon once in `props`, with a size the eye can check: "as long as his leg", "dagger-length". Give each shot `holds`: what is in each fighter's hands when it starts. Use the same name every time.
- **A weapon that changes is a new prop.** `gold sword` and `broken gold sword` are two entries. The shot where it happens says in `change` who holds what at the end.
- **One break in a fight.** Set it up in the shot before (a crack in a whole blade), break it with one clean snap on an impact frame, say the hilt stays in the fist, and drop the loose piece out of sight at once. Never follow the piece through the air: the model turns it back into a whole sword. Open the next shot with the broken weapon large in the foreground.
- **No damage that has to be remembered.** Notches, torn cloaks, lost helmets and split floors heal or move by the next cut. Leave them out, unless the story needs one, and then make it a prop or repeat it in `where`.
- **Leave a weapon only in something solid that is in the start frame,** such as a pillar or a tree, and name it in `where` until it is picked up again. A crack in the ground moves and changes shape. Show who takes the weapon back, with body, hand and pillar in one picture.
- **One hand for each job.** If someone holds a broken sword and grabs another, say which hand does what.
- **Say where they stand in every shot** with `where`: the ground and one landmark, in a few words. Use two or three places in the whole fight and show every move between them.
- **Threats need air.** "Set in the gap under his arm" becomes a blade stuck in the body. Write the fist, the weapon and the distance: "holds it just under his chin, touching nothing".
- **Effects are short.** A wall of water that hides the blades becomes the shot, and the fighters stand still behind it. Keep splashes and dust at the feet.
- **Colors stay on things.** "Eyes jerk up" next to a power color gave a glowing stare. Write what the face does, not that something flashes.

## Rhythm

The main thing that makes AI fights look cheap is everything moving at one floaty speed. Build contrast:

- Exchanges of 2 to 3 seconds, single big hits and pauses of 1 to 2. 30 seconds takes about 13 to 16 shots. 45 seconds takes about 20 to 26.
- Before the biggest hit, one very short pause. Elsewhere, show the reaction inside the next exchange.
- One exchange per shot: one place, one chain of attacks, one result. Split it when the place or the attacker's goal changes.
- Every chain ends in a visible result. Always say where the other fighter ends up.
- Each shot ends on something the next one picks up: eyes look, cut to what they see; a hand throws, cut to the thing in flight. Put that in `cut_on`.
- Close distance at least once: a punch, a dodge, a knee, a kick. Beams from far away get dull.

## Camera

Give each shot a framing and one move: `LOW WIDE, slow push-in`. Capital letters for the framing help.

Useful set: extreme close-up, close-up, medium, low angle, over-the-shoulder, POV, top-down, wide, extreme wide.
Useful moves: push-in, pull-back, tracking, whip pan, crane up, crane down, handheld, half orbit. Add "fast" in exchanges. Use locked only for holds.

- Never the same camera twice in a row.
- After every two or three tight shots, one wide or high angle shot so viewers can find both fighters.
- Include one jump in scale: an eye filling the screen, then two tiny figures under a huge sky.
- A half orbit during a duck or a dodge can swap the fighters' sides without warning. Use it when both are upright, and use tracking or handheld otherwise.
- In 9:16, side-by-side fighters are pushed to the edges and their weapons leave the picture. Put one nearer the camera, on a diagonal. The script adds this line for vertical fights.
- Use top-down for a shockwave crossing the ground.
- Keep A on the left and B on the right. If they swap, show the move that swaps them, say in that shot who is now on which side, and keep it from there.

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
| Book and film characters | `stylized` | Hand-painted 2D animated film. Never realistic, because film faces belong to actors |
| Named real people | `stylized` | Bold comic print or sculpted stop motion. Never realistic |

**Mixed matchups** take the first family present in this order: anime, comic, cartoon, game, stylized, realistic. So anime vs cartoon is anime, cartoon vs samurai is cartoon, and a karate fighter vs a named boxer is stylized. Draw both fighters with the same line, shading and light. Let the outsider keep its own body shape: a round cartoon body among sharp anime lines is part of the joke.

If the user asks for another look, use it and set `style.requested` to `true`. That cannot make a named person or an owned character realistic.

"Named" means a real person people could recognize, living or dead, for whom photos or film exist. Figures known only from paintings and chronicles can be `real_world`. Realistic fighters are invented faces: never describe one so that it resembles a famous person.

One scene, one look. Fighters from two shows must be redrawn in the same style, or the picture looks like a collage. Do not write only "anime style", which drifts to glossy 3D. Name line, shading, color, texture, and what to avoid.

| Look | Good for | Write something like |
| --- | --- | --- |
| Modern action TV anime | Speed, most crossovers | Hand-drawn 2D, raw ink lines of uneven weight, sharp two-tone cel shading, flat color, painted backgrounds (motion: smear frames, sharp poses at the end of a swing) |
| 1990s cel anime | Grit, night, rain | Hand-painted cels, sharp ink outlines, film grain, muted shadows. Fast detail gets rough |
| Hand-painted animated film | Book and film characters, legends | Hand-painted 2D animated film, dark ink outlines, flat two-tone cel shading on characters, detailed painted backgrounds, the colors of that world (motion: smear frames, real weight) |
| Classic TV cartoon | Cartoon matchups | Clean even outlines, simple rounded shapes, flat bright color, simple painted backgrounds, squash and stretch in poses (motion: snappy, exaggerated anticipation) |
| Rounded 3D cartoon | Characters from 3D films | Soft rounded 3D shapes, oversized eyes and hands, clean matte surfaces, warm studio light |
| Game cinematic | Game matchups | Stylized 3D, sculpted armor and cloth, dramatic rim light, painterly textures, slightly exaggerated proportions |
| Painterly storybook | Mood, comedy | Soft watercolor backgrounds, gentle line, warm light. Weak for brutal hits |
| Bold comic print | Real athletes, heroes | Heavy brush ink, halftone dots, limited palette, exaggerated shapes |
| Sculpted stop motion | Real athletes, humor | Carved clay figures, thumbprints, miniature set (motion: stepped, 12 frames per second) |
| Ink and woodblock | Samurai, myth | Brush ink, rice paper texture, flat mineral color |
| Period film, live action | Warriors from history | Photorealistic, 35mm film, natural light, real wool, steel and mud (motion: fast and heavy, real weapon weight) |
| Modern film, live action | Martial arts, today's fighters | Photorealistic, handheld film camera, natural skin and sweat, real gym, ring or street light (motion: fast and heavy, real balance and footwork) |

For 2D, `avoid` should always include: 3D rendering, plastic gloss, smooth gradients, floaty motion. For a cartoon, add: anime faces. For realistic, use: video game look, plastic skin, cartoon proportions, weightless movement.

Describe a look by its craft, not by a studio, artist or show title.

## Characters

- Make them different at thumbnail size: hair, silhouette, main color.
- Label: two or three visual words, such as `WHITE-HAIRED SORCERER`. The label is repeated in every shot, so it must never fit both fighters.
- Outfit: item by item, with one mark near the hands or shoulders so close-ups still show who it is.
- Each gets a power color. Viewers follow the fight by color.
- Give each a voice, even when silent: it colors breaths and effort sounds.

## World: put them somewhere real

Fans know the places as well as the faces. A fight in "a stone square at dusk" could be anyone's video. The same fight under the right cliff, castle or temple belongs to its story. So the setting is researched like the fighters are, for every fight. A franchise place needs more: also read "The world" in `canon.md`.

**Choose the place**

| Matchup | World |
| --- | --- |
| Same franchise | A place that matters to one or both of them, at a time when they could stand there |
| Two franchises | One of the two worlds, whole. The other fighter is the visitor. Pick the place that helps the rule. Never blend two worlds into one street |
| Book first, then screen (such as Game of Thrones) | The book's description. Use the show only for what the books leave open, and say so in `liberties` |
| Real fighters, same time | A real place where one of them lived, trained or fought |
| Real fighters, different centuries | A real place that touches both histories. Janissary vs Spartan: a pass or shore in Greece or western Anatolia, with ruins that were already ancient to one of them |
| Named real people | A venue or city from their career, drawn in the fight's style |
| Original characters | An invented world with the same care: who built it, what it is for, what the weather does |

**Research it.** Search for the place and open the pages. Look for shape, material, color, plants, weather, and what stands next to what. Look for the date too: canon changes. The Hidden Leaf's cliff has four faces when Naruto's story starts, a fifth after the time skip, and the village is later flattened. A castle may be burned, a gate rebuilt. Put at least two findings in `facts`, each with the page you read, in your own words. Do not copy sentences from a book. What you could not find or made up goes in `liberties`; never present it as canon.

**Turn it into things the eye can check**

- **Two to four landmarks**, large and simple enough to recognize when blurred. Say the shape, material, color and where it stands: "on the far right, an enormous wall with huge wooden doors standing open".
- **Describe a franchise place, do not name it**, as with the fighters. Name a real place: it helps the picture.
- **`details`** are what close shots see: roof tiles, headbands on a wall, a carving on a pillar. Everyday things make a world feel lived in.
- **`avoid`** lists what would break it: the wrong century, the wrong country's roofs, a landmark that did not exist yet.
- No writing on buildings, flags or signs. The model turns it into nonsense.

**Keep it alive in the shots**

- Name a landmark in the `where` of at least four shots in ten, mostly the wide and medium ones: "middle of the square, great gate behind". Every landmark appears at least once. If no shot names it, it is gone after the first cut.
- Mind the direction. What is behind a fighter seen from the left is not behind them seen from the right. Two landmarks on different sides make this easy.
- Let the fight touch the world at least once: thrown against the gate, running along the lantern posts, a blow that shakes dust from the temple beams.
- The world stays behind the fight. If a landmark needs its own shot, make it the opening or the ending.

**The ground they fight on** is `arena`. Choose one that takes part: rain that becomes glass, sand that shows footwork, lanterns that swing with every blow. `reactive` says how it shows the force. Avoid crowds close to the action, because they turn into extra fighters. Distant life is fine: smoke, boats, banners, birds. If the story has armies or creatures there, list them in `world.around`, see `canon.md`.

## Start frame

The video begins on this picture, so it must allow the first move. Both full bodies, both pairs of feet, hands visible, a wide gap between them. If they stand too close, make the first action a retreat.

## Sound

The model makes sound with the picture. Give one bed (rain, wind, arena hum), then the few effects that matter, tied to shots. A drop to near silence before the biggest hit does more than a louder hit. The prompt always asks for no music, so a track can be added later without a clash.

Dialogue: two or three very short lines, on shots where the speaker's face is visible. Japanese makes an anime fight feel like a real episode. Always add the translation. The voice may start a second or two away from the plan, so subtitles are timed by ear.

## Live action

Just as busy as anime, but heavier: longer exchanges (2 to 3 seconds) with fewer cuts, real footwork and weapon weight, combinations a trained fighter could throw. Never write "deliberate", "slow" or "stillness" in `style.motion`. No power colors beyond a cloth or shield. Set `power` to a fighting method and `color` to the main cloth color. Correct gear matters: check the century, armor and weapon of both sides.

## Fixing a take

| What the user sees | Change |
| --- | --- |
| A famous character looks wrong from the first moment | Remake the start frame with a clearer reference picture |
| A face or outfit drifts | Add the missing detail to `look` or `outfit`. If it still drifts, use the backup model with character pictures |
| Too little action, or they stand and look | Turn holds into exchanges, add named attacks to each chain, make the other fighter answer, end shots in motion |
| Slow and floaty | Name each attack, move the camera fast, take slow words out of `style.motion` and the shots |
| Middle is a blur or chaos | Take one attack out of that shot's chain or give it half a second more, and use a tracking camera from further back |
| Same rhythm throughout | Vary shot lengths and angles |
| Hits feel weak | Write the reaction and where the body lands. Add sound to the hit |
| Opening rushes by | Give the first shot 2.5 to 3 seconds |
| Predictable | Strengthen the turn: a shutdown and an answer |
| A weapon vanishes, grows back or changes length | List it in `props`, fill in `holds` for every shot, and give the broken one its own entry |
| A break looks wrong, or the broken piece turns into a whole weapon | One clean snap on an impact frame. The hilt stays in the fist, the piece drops out of sight. Next shot: the broken weapon in the foreground |
| A weapon looks stuck in a body | Write the fist that holds it and the distance, "touching nothing" |
| The fighters jump to another place | Fill in `where` for every shot, use fewer places, show the move between them |
| A background soldier joins the duel, or the battle freezes or vanishes | Describe the mass, not single soldiers, move it further back, and name it in more `where` fields |
| Fans say "that is not how it happened" | Check the shot against `canon.beats`. Restore the order, the count or the side of the body, and cut what we added |
| The background is generic, empty or from the wrong place | Make the landmarks bigger and simpler, name them in more `where` fields, remake the start frame so they are clearly in it |
| A landmark moves or changes between shots | Say its side in the description, and name it only in shots that look that way |
| The fighters swap sides | Replace the orbit with tracking, keep dodges on their own side |
| Splash or dust fills the shot and they freeze | Make the effect smaller, name an attack to end on |
| Someone comes from nowhere, or an object appears | Show it in an earlier shot, name who throws it |
| A detail turns up in the wrong shot | Repeat it in the shot where it belongs |
| Glossy 3D look | Strengthen `avoid`, remake the start frame if it is already there |
| Extra fingers, bad hands | Remake the start frame with clear hands, keep hands off close-ups |
| Text or logos appear | Remake the start frame without writing on clothes |
| Wrong person speaks | Put the line on a close-up with only the speaker in view |
| Everything good except the end | Rebuild a copy of fight.json whose only cut is the last shots, such as `"8"`, and cut it on |
| Refused by OpenArt | Offer another matchup, or add a `stand_in` for each fighter and rebuild. Do not disguise it |
