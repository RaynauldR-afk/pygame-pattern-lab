# Pygame Pattern Lab — 20 Python animations

A collection of 20 independent, interactive generative-art experiments built with Pygame.

## Requirements
- Python 3.10+
- Pygame

## Windows setup (PowerShell)
```powershell
cd path\to\pygame_pattern_lab
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python patterns\01_starfield.py
```

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Run any animation
Each file in `patterns/` is a standalone program. For example:
```powershell
python patterns\13_fireworks.py
```
Close a window with the window close button. Some experiments respond to input:
- `08_cellular_automaton.py`: press Space to randomize the grid.
- `13_fireworks.py`: click anywhere to launch fireworks.
- `20_mouse_trail.py`: hold the left mouse button and move the mouse.

## The 20 experiments
1. Starfield — perspective motion and depth.
2. Bouncing balls — velocity and boundary collision.
3. Spirograph — parametric curves.
4. Plasma — animated trigonometric colour fields.
5. Particle fountain — particle systems and gravity.
6. Snowfall — random motion and particle reset.
7. Rain — streaks and constant-velocity motion.
8. Cellular automaton — Conway-style Game of Life.
9. Lissajous curve — ratios of sine waves.
10. Fractal tree — recursion and branching.
11. Recursive squares — recursive geometry.
12. Wave interference — superposition of two wave sources.
13. Fireworks — mouse-triggered particle explosions.
14. Pendulum — periodic motion.
15. Ripple effect — animated concentric rings.
16. Kaleidoscope — rotational symmetry.
17. Orbiting particles — circular motion and orbital paths.
18. Spiral galaxy — procedural distribution and rotation.
19. Moving sine waves — layered wave functions.
20. Mouse trail — interactive particle trail.

## Suggested learning path
Start with 01, 02, 06, and 07 to learn the Pygame loop and coordinates. Then study 03, 09, 12, and 19 for trigonometry. Move to 05 and 13 for particle systems, then 10 and 11 for recursion.

## Notes
- Every script opens its own Pygame window.
- Press Ctrl+C in the terminal if you need to stop a window that does not close normally.
- The examples are intentionally compact so you can modify constants, colours, speeds, and counts.
