# Cantilever staircase

[Stand](docs/files/stair-stand.stl) · [X slider](docs/files/stair-x.stl) · [Y slider](docs/files/stair-y.stl) · [Dimensioned generator](puzzle/stair.py)

![Two orientations of the staircase parts](docs/img/stair-pair.png)

Every layer rises 8 mm and shifts 6 mm along each horizontal axis. A single hook supports each layer on the one two below. Each slider is a **union of 12 cuboids**. The reflected version uses the same dimensions. The fixed stand uses eight. This counts positive blocks with overlaps allowed, with no subtractions. It is an upper bound on shape complexity, not a claim of minimality.

## Print and build

* Print one stand, then alternate X and Y, starting with X. Try one of each first. To make five sliders use three X and two Y. Files are in mm and the slider files stand on the closed ends of the tracks. Use a brim. Check support under the little peg, the slot roofs and the overhanging rail on the stand. Keep all faces of the hook free of support residue. Try a finer layer height around 0.16 mm.
* This prototype has no physical test. The clearance is 0.20 mm on the hook contact faces and 0.40 mm per side of the pin. The stack leans outward. Hold the stand down and support taller versions, especially with several sliders extended.
* Orient the base with the taller block to the right, running front to back. Its top guide opens toward you and the low guide runs left to right with its overhang toward the rear stop. Each plate has a square peg up and a hook down. Insert X from the left on the low guide, then Y from the front on the high one. Lead with the open mouth of the maze. On the first two plates, let the near end of the hook stick out 9 mm past the insertion end of its stand guide.
* Each further hook goes onto the same type of slider two levels below. Feed the neighbouring peg into the open mouth as the hook engages. These upper sliders, in their exit-ready positions, have their near ends **12 mm inside** the insertion end of the receiving guide. All are now at station 3. Run the solution backwards from immediately before the first removal. In the home state the first two hooks are 9 mm inside the corresponding stand guides.
* The four stations are 6 mm apart. A rising station number means pulling X left or Y toward you. After the first release each exposed plate can be pulled straight out.

## Why twelve suffice

List the local axes as r (direction along the rail), s (across it), and z (up). Reflection across x=y exchanges the X and Y versions. The positive cuboids are specified individually in `Stair.boxes`.

|Cuboids|Function|
|---|---|
|1|Thin roof, connecting everything|
|2–4|Two walls and a closed end|
|5–7|Alternating teeth leaving the three gates|
|8|Peg centred at (6,6)|
|9|Hook lip|
|10|One continuous vertical bar, both the lower hook stem and the upper guide post|
|11–12|Overhang and side stop|

The 12 mm shift between like layers lines up the two jobs of cuboid 10. The entire shape can be scaled by 10 to give integer grid coordinates. The bounding dimensions of a slider are 42 × 73 × 21.8 mm with clearance.

## Contact argument

In the exact model the returning lip is trapped above a floor and below a matching overhang. Over a rectangle of positive area the two horizontal contacts force zero vertical velocity and zero pitch and roll. The two opposed transverse faces along an interval then fix lateral motion and yaw. This leaves only translation along r. Equivalently, choose a smaller patch in the overlap and apply the same inequalities to any normalized infinitesimal displacement, after removing axial sliding. Thus the constraint applies to arbitrary continuous paths. The least possible axial overlap during play is 42−12−18 = 12 mm.

For slider i at station q the level origin is (6i,6i,8i), displaced by 9−6q along its own r. In the following slider the peg centre is therefore (v,−u), where u and v are the lower and upper station coordinates rescaled to [−9,9]. The upper plate can pass each of three successive intervals exactly when the lower is at +9,−9,+9 respectively. A full-size square in a rectangular turn cannot cut the corner. The same [forced-crossing argument](CROSS.md#counting-steps-without-assuming-detents) applies. For n moving pieces the full count is **2^(n+2) − 2n − 5**. The top departure is toward negative r through the open track end, away from the adjacent guide. The positive end of the frame cannot be used to bypass a gate. With at least two sliders, moving the stand alone cannot change their relative poses.

Run `python -m puzzle.stair` to test continuous linear segments against the stand, the intervening slider and the rail-carrying slider. Layers three apart have at least 2 mm of vertical separation. Deliberately misplaced pegs are also tested. Use `python -m puzzle.moves` for the common three-section path and count.
