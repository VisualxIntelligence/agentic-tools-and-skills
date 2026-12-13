# text-to-cad — notes

**Source:** [earthtojake/text-to-cad](https://github.com/earthtojake/text-to-cad) @ `644b13f` (11 December 2026), plugin version 0.11.25. MIT, © earthtojake. Read 13 December 2026. **Nothing copied:** install from its marketplace.

## What it adds

A plugin of nine skills (plus a local MCP server and app) for designing physical parts with an agent, generating STEP, GLB, STL or 3MF files locally.

| Skill | Does |
|---|---|
| `cad` | Parametric parts, assemblies, mechanisms and 2D cut profiles written as build123d Python, shown live in the text-to-cad viewer; measure, export, convert |
| `engineering-drawing` | A PDF drawing projected from the 3D model: dimensioned views, hole callouts, notes, title block |
| `fea` | Linear static stress check of a part or bonded assembly under its loads |
| `implicits` | Signed-distance (SDF) models with live sliders, only when asked for explicitly |
| `pcb` | KiCad boards and schematics: placement, routing, ERC/DRC, review before ordering from JLCPCB or PCBWay |
| `print3d` | Slices STL/3MF/OBJ to G-code with OrcaSlicer; hands Bambu Lab jobs to Bambu's app |
| `render` | Photoreal stills, turntables and motion films of a model in Blender |
| `robot-simulation` | URDF, SRDF and MJCF robot and world descriptions for ROS, MoveIt and MuJoCo |
| `sendcutsend` | Checks DXF and STEP files against SendCutSend's ordering guide, catalogue and specs before you order |

## When to use it

- Making a printable or machinable part from a description or a photo of a broken one (the vault this came from sells exactly that).
- Simple parametric props and enclosures; product renders (Blender); circuit boards in KiCad.
- **Not** structural engineering. FEA here is a check for prototypes, not sign-off; see the safety line in motion-tools-and-skills' `engineering/` notes.

## Install

```text
/plugin marketplace add earthtojake/text-to-cad
/plugin install text-to-cad@earthtojake
```

## What to check

- `sendcutsend` and `pcb` prepare files for paid fabrication services; placing the order stays with you.
- The local toolchain (Python CAD packages, slicers) installs on first use; check what it pulls.

**Not tested here.** Tree and plugin files read; nothing installed.
