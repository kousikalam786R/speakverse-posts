# SpeakVerse Reels (Remotion)

`template/` is a Remotion project that renders branded "WHAT IS THIS?" vocabulary quiz Reels (1080x1920, 30 fps).

- Edit the quiz in `src/Root.tsx` (`defaultProps`) or pass `--props=quiz.json` when rendering.
- Object pictures live in `public/objects/` (Microsoft Fluent Emoji "Color" SVGs, MIT licence — see LICENSE-fluentui-emoji.txt).
  To add more: sparse-checkout `assets/<Name>/Color/*.svg` from https://github.com/microsoft/fluentui-emoji.
- Sound effects in `public/sfx/` are synthesised with ffmpeg (no third-party audio).
- Render: `cd template && npm ci && npx remotion render WhatIsThis out/reel.mp4 --props=quiz.json`
  (uses /usr/bin/google-chrome; override with REMOTION_CHROME).

Remotion is free for teams of up to 3 people; larger companies need a company licence (remotion.dev/license).
