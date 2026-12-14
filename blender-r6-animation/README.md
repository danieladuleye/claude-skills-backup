# blender-r6-animation - a Claude Code skill

Lets Claude hand-animate Roblox R6 characters in Blender (runs, walks, attacks), preview them as GIFs and export them
into a Roblox game.

## Install

1. Copy this `blender-r6-animation` folder to `~/.claude/skills/` (Windows: `C:\Users\<you>\.claude\skills\`).
2. Follow `references/setup.md`: Blender, the rig, Pillow, and a Blender add-on that serves the `anim.*` commands on
   `127.0.0.1:8765`. Claude can help write the add-on handlers from that table.

## Credits

- **R6 IK/FK Blender Rig v2.2.2 by aeresei** (Roblox DevForum). The rig is not included; download it from the author.
