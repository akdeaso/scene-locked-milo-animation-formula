# Scene-Locked: The Milo Animation Formula

[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/akdeaso/scene-locked-milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/akdeaso/scene-locked-milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the [Scene-Locked: The Milo Animation Formula](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) bounty on [make.fun](https://make.fun).

## The entry

> FORMULA: Milo the Orange Cat and the Rain Lantern.
>
> CHARACTER LOCK (paste verbatim into every scene prompt): 'Milo, small orange tabby, white chest, green eyes, big head, cel-shaded 3D, amber fur, red scarf.' Same reference image + seed 42.
>
> PROMPT TEMPLATE: [CHARACTER LOCK] + [scene action] + [camera: dolly-in] + [light: cool blue rain, warm lantern glow] + [style: Ghibli-like, 24fps, 16:9].
>
> WORKFLOW: 1) storyboard 6 scenes; 2) keyframes Midjourney v6 (--ar 16:9 --style raw); 3) animate Runway Gen-4 (camera lock, motion 5); 4) Topaz 4K upscale; 5) CapCut edit, 24fps.
>
> SOUND (same mix every scene): rain loop -18dB, lantern hum 220Hz -30dB, piano motif, no dialogue.
>
> SCENES: 1) rainy street, Milo under awning; 2) finds glowing lantern; 3) light fills his face; 4) rain slows, glow spreads; 5) carries lantern home; 6) warm window glow, rain fades.
>
> CHECK: same seed, lock and grade (teal shadows, amber highlights) every scene - if one drifts, regenerate the scene, never the lock.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` uses only the Python standard library. It validates the text
(1-1000 characters, no forbidden control characters) and writes it plus a
trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

## License

MIT — see [LICENSE](LICENSE).

Built for the bounty at [make.fun](https://make.fun).
