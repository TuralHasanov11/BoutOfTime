# Fight Video Director: how to use it

You type a matchup. Claude writes the whole fight, in a 30 second and a 45 second version. You pick one and paste twice on OpenArt.

> **You:** Gojo vs Kakashi

A few minutes later you get `fight-pack.html`, one page with every prompt, a Copy button on each, the exact settings, links to the right OpenArt screens, and the text for YouTube. [The Gojo vs Kakashi pack](../../../fights/gojo-vs-kakashi/) is a real example; download `fight-pack.html` and open it in your browser.

## Install it once

Upload `fight-video-director.skill` where you manage your skills in Claude's settings. Then type a matchup in any chat, or start with `/fight-video-director`.

## Pick a length

Every new pack has two video prompts, and both use the same start frame:

- **30 seconds:** the whole story, a third cheaper. Start here if you are unsure.
- **45 seconds:** the same story with a second twist and more fighting.

You can make both. Then you pay for two drafts, but only one start frame step. Want only one length? Say so.

At the top of the pack, a private note tells you **who wins at the end** and why. New fights always have a clear winner, usually a close one. If you want a draw, an open ending or a rematch, just ask. The note is not in the video prompts or the YouTube text.

## Make a video

Your hands-on time is about two minutes. OpenArt's own rendering comes on top of that; a 45 second Kling draft took one reviewer 4 to 6 minutes.

### 1. Start frame, in Nano Banana 3

This picture is the first moment of the video. It decides how both fighters look.

1. Open the first link in the pack. Check that the model says **Nano Banana 3**.
2. **Anime, cartoon, comic and game characters:** under **Add visual references**, upload one picture per character, left fighter first. **Invented fighters**, such as karate vs Muay Thai: skip this.
3. Copy the start frame prompt and paste it.
4. Set Output to **16:9** and **2K**, quantity **2**. Leave Auto Polish and Transparent Background off.
5. Press Generate. Keep the picture with clean hands, both full bodies and space between the fighters.

**A good reference picture** is official art: full body, from the front, one character, plain background, no text. The prompt already tells the model to copy the design and ignore the pose, the background and the art style. OpenArt's terms ask you to have the rights to what you upload. If it refuses the pictures, the pack has a prompt that works without them.

**To bring the same invented fighters back** in another video, upload the start frame you liked as the reference and tell Claude you are reusing it.

### 2. Draft video, in Kling 4.5 Preview

1. Open the second link. It opens **Frame to Video** with **Kling 4.5 Preview**. If you go there by hand, check the model, because OpenArt may switch it.
2. Under **Add a start frame**, press **History** and choose your picture. Leave the end frame empty. Don't add the character pictures here, because this model takes only the start frame.
3. Clear any sample text, then paste the video prompt for the length you picked.
4. Open **Output**: set **that same length** and **480p**. OpenArt starts on 10 seconds and 1080p, so change both.
5. Read the price on the button, then press Generate.

There is no 16:9 setting here. The video takes its shape from the picture.

### 3. Check, then upgrade

Go through the short checklist in the pack. If you like the draft, upgrade **that draft** to 1080p within 14 days. A fresh 1080p generation would be a different fight.

If something is off, tell Claude which length, what and when, for example: *"In the 30 second one, at 12 seconds the kick is a blur and the ending is too fast."* You get a corrected pack. Three rounds is normal.

**Swords and other weapons are the weak spot.** AI video forgets who holds what. The skill now repeats it in every shot, but still watch each weapon once from start to finish before you upgrade: is it in the right hand, is it the same length, does what broke stay broken?

**Want more or less action?** Every pack shows its strike count at the top, normally 25 to 35 in 30 seconds and 38 to 55 in 45. Ask for "more action" or "slower, more tension" and the shot list changes. Keep the start frame you liked: it is what keeps the fighters looking the same.

If two takes each have a good half, upgrade both and cut them together. It is cheaper than waiting for a perfect one.

### 4. Finish and post

- Add subtitles by ear, including the closing question: many people watch without sound. The voice can start a second or two away from the plan.
- The prompt asks for no music, so add your own track quietly under the sound effects.
- Copy the title, description and tags from the pack, and follow the [upload checklist](../../../branding/upload-defaults.md).

## How the look is chosen

| Your matchup | The video looks like |
| --- | --- |
| Anime vs anime | Anime |
| Cartoon vs cartoon | A cartoon |
| Comic or game characters | A printed comic, or a 3D game cinematic |
| Real-world fighters, such as samurai vs janissary or karate vs Muay Thai | Realistic film |
| Named real people, such as Tyson vs Ali | Clearly stylized: comic art or clay. Never realistic |
| Book and film characters | Hand-painted 2D animated film |
| Mixed | One shared style. Anime wins over comic, then cartoon, then game. Anime vs cartoon is drawn as anime, and the cartoon fighter keeps its shape |

Want something else? Say so, for example "in claymation".

Named people are the exception because a realistic fake of someone in a fight they never had breaks OpenArt's terms, and they can ask YouTube to remove it.

## Where they fight

Every fight is set in a researched place, not a generic background. You don't need to ask for it.

| Your matchup | The world |
| --- | --- |
| Two characters whose fight is in the story, such as Fingolfin vs Morgoth | Exactly where and when it happened |
| Characters from one franchise who never fought | A place from that story, at the right moment in it. For Game of Thrones, the books come first |
| Characters from two franchises | One of the two worlds, with the other fighter as the visitor |
| Real-world fighters | A real place and period that fits them, such as a shore in Greece or Anatolia for janissary vs Spartan |
| Your own characters | An invented world made with the same care |

## When the fight is already in the story

For books, films, shows, comics and games, Claude first checks whether the fight really happened there.

- **It did, such as Fingolfin vs Morgoth:** the video retells it. The same events, in the same order, with the same winner. The 45 second version shows more of the story, not an invented twist.
- **It did not, such as Jaime Lannister vs Arthur Dayne:** Claude invents the fight, and builds it from what both can do in the source.

Step 4 of the pack lists every event with a link and the shot that shows it, and what was added or left out. Want a different ending? Say so, and it becomes a what-if.

If armies or creatures are there in the story, they are in the background too: the battle rages on while your two fighters stay in focus. If the story has no battle there, Claude doesn't add one.

Realistic fights such as ninja vs pirate work as before.

For every fight, step 4 also lists what is true to the source, with links, and what was made up, so you can answer comments. To choose the place yourself, just say it: `Gojo vs Kakashi, in Shibuya`.

## The models

| Job | Model | Why |
| --- | --- | --- |
| Start frame | **Nano Banana 3** | Follows long descriptions of two people; takes up to 14 reference pictures; 35 to 38 credits a picture at 2K |
| Every fight, by default | **Kling 4.5 Preview** | The model behind most of the tutorials. Up to 45 seconds in one go, long prompts, cheap 480p drafts |
| Faces keep changing | **Kling 4.0** | On OpenArt, 4.5 takes no character pictures and 4.0 does. Up to 30 seconds. Prompts are in the pack |

Other models can make fights too. These are the ones the pack is written for.

## What it costs

Prices from OpenArt on 27 December 2026. The number on the Generate button is the one that counts.

| Step | 30 seconds | 45 seconds |
| --- | --- | --- |
| Two start frames | 70, or 76 with reference pictures | the same |
| One 480p draft | 1,050 | 1,575 |
| 1080p made directly | 3,900 | 5,850 |
| Kling 4.0 backup, 720p | 2,250 | not possible |

I could not confirm the price of upgrading a draft to 1080p, because it only shows on a finished draft. Until you see it, plan for up to the "1080p made directly" price: about 5,000 credits for a finished 30 second fight with one draft.

## What you can ask for

| You type | You get |
| --- | --- |
| `Samurai vs Janissary` | 30 and 45 second versions, widescreen, realistic, Claude picks a clear winner |
| `Goku vs Superman, 45 seconds only` | Just the longer version |
| `Zeus vs Odin for Shorts` | Vertical 9:16 |
| `Bruce Lee vs a kangaroo, funny, claymation` | Your tone and look |
| `Naruto vs Luffy, Luffy wins, English lines` | Your winner and language |
| `Same fight, but with new characters` | A version with invented fighters, for when OpenArt refuses a character |
| `What should I make next?` | Ideas that lead viewers from famous fights to your own |

## Asking viewers what to make next

Every video ends with an announcer asking which matchup people want next, in words that suit the fight. You don't have to add anything. The pack also puts the question in the subtitles, the description and the pinned comment.

Paste the top suggestions from your comments to Claude when you want the next fight.

## Growing your original fights

Famous fights bring people in. Your own fights are what they should stay for. So every pack with famous fighters names a **next bout**: an original fight that asks the same question. Gojo vs Kakashi, about hitting someone nobody can reach, leads to [Karate vs Muay Thai](../../../fights/karate-vs-muay-thai/).

The pack puts the next bout in the description and pinned comment, and tells you how to link it: an end screen for widescreen videos, or a related video for Shorts. Post the original fight first, then the famous one, so the link has somewhere to go.

## What is in a pack

| File | What it is |
| --- | --- |
| `fight-pack.html` | The page you use. Everything below is on it |
| `prompts/1-start-frame.txt` | The start frame prompt, for both lengths |
| `prompts/2-video-30s.txt`, `prompts/2-video-45s.txt` | The video prompt for each length. Use one |
| `prompts/1-start-frame-with-pictures.txt` | The start frame prompt to use when you upload character pictures |
| `prompts/stand-in-...` | Only if you asked for it: the same fight with newly invented characters |
| `prompts/backup-model-...` | The Kling 4.0 version. That model stops at 30 seconds, so there is no 45 second backup |
| `youtube.txt` | Title, description, tags, thumbnail idea, pinned comment |
| `fight.json` | Claude's working file. Keep it: fixes are made from it |

## Know before you post

- **Copyright strikes hit the whole channel,** including your original fights: [three within 90 days can end it](https://support.google.com/youtube/answer/2814000?hl=en). A Content ID claim usually is not a strike. If you get a strike, pause fights from that franchise.
- **Named real people** are always drawn or sculpted, never realistic, and never given invented quotes.
- **If OpenArt refuses a prompt,** ask for the same fight with new characters, or pick another matchup. Do not try to trick the filter; that breaks its terms.
- **Every generation costs credits, including bad ones.** Always draft at 480p first.

## Where the method comes from

Six tutorials, broken down with timestamps in [tutorial-notes.md](references/tutorial-notes.md), including what was left out and why.

When OpenArt changes a model or price, ask Claude to refresh the skill. Those facts are all in `assets/openart.json`.
