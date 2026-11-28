# Reels queue (Instagram)
One line per reel: file | account to publish | collaborator | label. Move a line to "Published" with date and media id after publishing.

**Music rule (Morteza, 28 Nov 2026):** every reel must have background music. All files in this folder now carry original synthesized music (social/music/synth.py, no copyright). For any NEW reel: generate with `python3 social/music/synth.py track.wav <seconds>` and mux with ffmpeg (`-map 0:v -map 1:a -c:v copy -c:a aac -shortest`) before publishing. Never use copyrighted songs.

## Queue
- reel-pharm.mp4 | like.servic | neolivis.ch | demo
- reel-goldgym.mp4 | neolivis.ch | like.servic | real project
- reel-clinic.mp4 | like.servic | neolivis.ch | demo
- reel-shop.mp4 | neolivis.ch | - | demo
- reel-beauty.mp4 | like.servic | neolivis.ch | demo
- reel-mob.mp4 | neolivis.ch | - | demo
- reel-med.mp4 | like.servic | - | demo
- reel-neolivis.mp4 | neolivis.ch | like.servic | own site

## Published
- 2026-11-28 reel-neoestate.mp4 | like.servic | tag neolivis.ch (video posts cannot be Collab via API) | media 17985394704067505
- 2026-11-28 reel-karun.mp4 | neolivis.ch | tag like.servic | media 18126049490516398
