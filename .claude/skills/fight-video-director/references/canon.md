# Franchise fights: be true to the source

For any fight with a character from a book, film, show, comic or game. Not for real-world fighters such as ninja vs pirate.

People watch these because they love the story. They should feel they have stepped into it, and they will notice every detail that is wrong.

## First question: did this fight happen?

Search for it before you plan anything: "<A> vs <B>", the chapter or episode, the battle it belongs to.

| `canon.status` | When | Who decides what happens |
| --- | --- | --- |
| `written` | The source tells or shows these two fighting each other, to a result or a clear break. Fingolfin vs Morgoth | The source. You choose what to show, never what happens |
| `what_if` | They never fight, or it is only mentioned with no account of it. Jaime Lannister vs Arthur Dayne, Gojo vs Kakashi | You, using only what each can do in the source |

If they fought more than once, take the most famous fight and say which. If the user asks to change the result ("but Fingolfin wins"), it is a `what_if`.

If versions differ, follow the original (the book before the film, the manga before the anime) unless the user names another. Follow one version only, and name it in `canon.source`.

## Retelling a written fight

1. **Read two or more pages that describe the fight closely.** One summary always leaves things out. For Fingolfin, one page gave the seven wounds, and only another gave the three falls to his knees and the left foot. If you cannot find a detailed account, say so to the user.
2. **List the beats** in `canon.beats`, in the story's order: every event, number, weapon, side of the body, sound and witness you can find. Write each in your own words with the page you read. Do not copy sentences from the book.
3. **Mark with `"key": true`** what no reader would forgive leaving out. Key beats go in both cuts.
4. **Give every shot its `canon` beats.** The checker wants them in the story's order, at least 70% of the time on them, and the last shot on one.
5. **Fill between beats with more of the same.** The source says he leapt aside again and again, so show three leaps. Do not add a trick, a weapon, a wound, a line or a rescue. List what you filled in under `added`, and what you skipped under `left_out`.

How this changes the rest of the skill:

| Elsewhere it says | For a written fight |
| --- | --- |
| Invent the rule, the turn and a clever win | Find them. The rule is why it went the way it did. The turn is the moment the source turns |
| The 45 second cut adds a second twist | It adds the next most important beats, or lets the story run on further. It may end later in the story than the 30 |
| A close, arguable result | The result as written, even if it is one-sided |
| The loser kneels or steps back | The loser ends as written, shown with restraint |
| Two or three short lines | Only if they speak at that moment in the source. Keep the sense in a few words of your own, or stay silent |

- **Numbers are exact.** If the source says seven wounds, exactly seven blows land in each cut. Count them.
- **Wounds and death stay true but bloodless.** The blade lands on armor, light or dark smoke comes out, the body reacts, the strength goes. Show a death by stillness and a light fading. If a blow cannot be shown this way, cut on the swing and show the result.
- **Start after the arrival.** The start frame needs both fighters, so the ride or the challenge goes in `left_out` and in the YouTube `hook`.
- **Title and thumbnail** name the event, not "Who would win?". Still keep the result out: many viewers have not read it.

## Inventing a what-if

The fight is yours, the fighters are not. Put at least two things from the source in `canon.beats`: a famous feat, a habit, a fault, something one says about the other. Give them to shots. Nobody gets a power, weapon or weakness they never had. Choose the moment in each one's life, so age, injuries and gear match, and put it in `world.when`. In `outcome`, say which source facts support the result.

## The world

For a written fight, the place and the moment are where it happened. For a what-if, choose with the table in "World" in directing.md. Then go further than for a historical place:

- **`scene`**, 30 to 120 words, goes at the top of the world description in the prompts. Describe the place at this hour of the story: what it is and who made it, what happened here just before, ground, sky, air, light. "Not long ago this was green grassland. Rivers of fire from the mountains burned it to a dead plain of choking ash" puts the viewer inside the story; "a dark volcanic plain" does not.
- **Every landmark is in the source**, with a fact of its own: `"for": "three peaks"`. Count, material and position as the source gives them: three peaks, not "mountains". If you need something the source does not mention, put it in `details` and own up in `liberties`.
- **At least four facts**, about this place at this date. Check what came later or earlier: a land burned, a gate broken, a jewel still in the crown.
- **The wrong version is the danger.** The model knows the films better than the books. Put the film's look-alike in `avoid`.
- **Show it.** One wide shot with two landmarks together, early. Name a landmark in six shots of ten. Let the fight mark the ground as it does in the story.
- **Say sizes by comparison** when a fighter is a giant: "three times the height of the other fighter", in `look` and in `start_frame`. Give his weapons sizes against his own body.
- **No names in the prompts**, of places and weapons too: "ice-bright sword", not its name.

## Who else is there: armies and creatures

Many of these duels happen inside a battle. If the story has armies fighting around the two, they fight in the background of the video too. The same goes for creatures. This makes the scene feel alive, but the two fighters stay the subject.

**Look it up for this exact moment**, not for the battle as a whole, because it differs each time:

| Duel | Who is there | In `world.around` |
| --- | --- | --- |
| Fingolfin vs Morgoth | No battle. He rode alone; Morgoth's armies watch | `watchers`. The eagle arrives after: `creatures`, `enters: true` |
| Fëanor vs Gothmog | A battle, but Fëanor has run ahead of his army with a few friends. Balrogs ring him, and his sons' army comes up at the end | `creatures` for the Balrogs, and the army as `battle` with `enters: true` |
| A duel in the middle of a battlefield | Both armies, all the time | `battle` |
| Two people alone in the wild | Nobody | `alone`, and do not add anyone |

One entry per group, three at most. A written fight must have this field, even if the answer is `alone`. In a what-if, use it when the moment you chose has a battle going on.

- **`shows`**, 10 to 30 words: who the two sides are, told apart by color and shape, what they carry, where they are, and what the mass does. "On both sides beyond the ring, silver spearmen with blue banners against a tide of black-iron orcs, lines surging, arrows, dust".
- **Write a mass, not people.** Banners, spear tips, dust, fire, a line that bends. No single soldier gets an action, or he becomes a third fighter.
- **Keep the ring.** Empty ground around the two. The script adds that rule, and that the battle never stops.
- **Give it a name and use it** in the `where` of at least four shots in ten, the wide and medium ones: "trampled grass, two armies behind". Let close shots hear it in `sound`.
- **Let the battle answer the duel** once, if the story does: a line breaks or a host cries out when someone falls.
- **Someone who arrives** has `enters: true`. They stay out of the start frame, and out of a cut that never names them.
- Leave them out of `details`, so they are described once.

## Staying inside Kling's limit

OpenArt takes up to 20,000 characters for Kling 4.5, and 10,000 for the Kling 4.0 backup. The build prints the length and stops when it is over. It warns earlier, at 13,000 for 30 seconds and 19,500 for 45, because a long prompt makes the model drop things. Franchise fights carry more, so when it warns, cut in this order:

1. Words that repeat: a landmark described again in `arena.place`, `details` or an action.
2. Adjectives, sound notes, and the third item in any list.
3. `details` and `avoid`, down to what really gets confused.
4. Shots that are ours, not the story's.

Never cut key beats, the landmarks, the armies or creatures the story has there, or what tells the fighters apart.

## Look

Drawn or painted, never realistic. Anime, comic, cartoon and game characters keep their own look. For book and film characters the default is the look the channel already uses: hand-painted 2D animated film, family `stylized`, medium `2d`, with the colors of that world. Use `origin: "book"` when there is no film or show version, or the user wants the book's.

## Before you build

Cover the names and read the video prompt as a fan. Would they know which scene this is by shot 3? Would they write "that never happened" under any shot?
