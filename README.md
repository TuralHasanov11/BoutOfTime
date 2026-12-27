# Bout of Time

Files for the Bout of Time YouTube channel: the fights history never let happen.

## Making a fight video

Type a matchup, such as "Gojo vs Kakashi", and the [Fight Video Director skill](.claude/skills/fight-video-director/) writes everything you paste into OpenArt.

- [How to use it](.claude/skills/fight-video-director/README.md): steps, models, settings and costs
- [What the tutorials teach](.claude/skills/fight-video-director/references/tutorial-notes.md): timestamped notes and decisions
- [`fights/`](fights/): finished packs

## Branding

Everything is in [`branding/`](branding/).

![Channel preview](branding/channel-preview.png)

| File | Use |
| --- | --- |
| `profile-picture.png` | Channel profile picture |
| `banner.png` | Channel banner, 2560 x 1440 |
| `video-watermark.png` | Video watermark |
| `bout-of-time-logo.svg` | Scalable logo |
| `channel-text.md` | Description, keywords and handle |
| `upload-defaults.md` | YouTube Studio upload defaults and per-video checklist |
| `channel-preview.png` | Mock-up of the channel page |

To change the artwork, edit the files in `branding/source/`, then run:

```sh
cd branding/source
npm install
npx playwright install chromium
npm run build
```

This overwrites the images in `branding/`. To write them somewhere else, use `npm run build -- <folder>`.
The banner font is League Gothic, installed from `@fontsource/league-gothic`.
