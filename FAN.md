# Two-centre fan

[Rotate the model and play the solution](https://lukacslacko.github.io/exp_puzzle/fan.html#motion) · [Stand](docs/files/fan-stand.stl) · [Blade](docs/files/fan-blade.stl)

![Three layers separated for inspection](docs/img/open.png)

The pivots are empty space. A curved dovetail carries a blade on the one two levels down. The intervening blade turns on the opposite side. All blades are identical. Each has one round peg, one blind groove and a 104° arcuate guide. The five windows reduce weight and expose motion. For a solid sector set `vents=False` in the generator.

## Printing and assembly

1. Print one stand and start with two blades. STLs are in mm and already oriented. Leave the peg and curved foot pointing **up** on the bed. The slot on the bed face has short bridges. Check those bridges and the dovetail lips in the slicer, compensate for elephant foot, and clear all support and brim material. Nominal peg diameter 3.2 mm, slot 4 mm, rail opening widened 0.24 mm on each side. The print has not been physically tested. A long cantilever amplifies play at the hub.
2. Hold the stand with the low rail on the left. Turn each print over so the peg points down. Viewed from above, positive angles turn counterclockwise. For the left blade zero means the sector spans −59° to +45° about the line pointing right. For the right blade add 180° to both. The stand has these zero angles built in.
3. Insert the first blade into the left rail from its counterclockwise end. Begin at +130° relative to zero, then rotate clockwise until it is 12° counterclockwise of the stand rail. Engage the next blade in the right rail in the same way. Its peg enters the previous blade at the outer rim. On subsequent layers alternate sides, engaging the rail **two layers down**. Leave each at +12°. Reverse the preceding steps of the animation to bring all blades home to −12°. Stations 0,1,2,3 are −12°, −4°, +4°, +12° respectively.
4. To take it apart, turn the lowest blade first. At the final exit, keep turning the top blade counterclockwise to +130°, then lift it out. Do the same with each exposed blade. Turning and lifting the same blade count as a single step.

## Drawing an exact curved groove

Write u for the lower blade angle and v for the upper, in degrees. The hubs are 96 mm apart. A peg sits at (48,35) in its own blade. In the lower frame its complex coordinate is

    P(u,v) = exp(−iu) [96 − exp(iv)(48 + 35i)]

with angles converted to radians for exponentiation. The radius r(v) is independent of u. Sweep a disc of radius 1.6 along the image of these successive straight segments in angle space:

    (−12,−12) → (12,−12) → (12,−4) → (−12,−4)
              → (−12,4) → (12,4) → (12,22).

The resulting physical slot alternates arcs about two different centres. The last arc crosses the outer rim at radius 77. The CAD adds clearance and approximates the arcs with chords.

## Why the ideal version is exponential

Take exact smooth circular arcs, the unvented sector, zero flank and floor clearance in the dovetail, and a slot made by the exact disc sweep. Positive angular overlap of matching undercut rails leaves only rotation about the common axis. One way to see this is to take smaller interior arcs of the contact surfaces. At each azimuth the floor forbids downward velocity, and the two sloping sides together forbid upward motion of a fitting section. More precisely, for a rigid velocity, the two lower outer corners of the key have nonnegative vertical velocity at the floor. At these same corners the flanks require opposite radial velocities, each inward into the cross section by at least half the upward velocity. The radial component at constant azimuth and height is independent of radius. Thus both vertical velocities and the common radial velocity vanish on an open arc. This kills tilt and all translation, leaving axial rotation. The linearized condition also excludes a non-differentiable escape: cancel the allowed axial rotation, normalize a hypothetical sequence of nonzero displacements tending to zero, and take a converging subsequence to get a forbidden first-order velocity.

The two initial guides are on the stand. Induct up the two chains. While v is between −12° and +12°, r(v) increases strictly from 48.30 to 71.61. The initial slot is captive. A peg cannot pass below −12° because its innermost edge would go below the smallest cut radius. Its centre cannot escape through a side edge: the centreline stays between −51° and −18° (rounded outward), well within the sector, and reaches the outside only at the rim. While captive, the lower angle is also bounded. For instance the argument of P(0,v) is between −39° and −30° and the swept slot extends by less than 3° around the centreline. Thus |u| stays below 30° on the branch containing home. A blade other than the bottom one first reaching +12° must already have passed the gates below. Up to the **top** reaching +12°, if any intermediate v tries to go past +12°, its own upper interface still bounds it to |v| < 30° as long as that interface is captive. In this slightly larger interval r is still increasing. The first possible rim escape of a peg at v > 12° therefore needs a separate check.

For that check, start at the top and work down. While the upper angle v ≤ 12°, the exact slot actually gives **−12° ≤ u ≤ 12°**. In the working annulus sweep all allowed arcs inside the strip P([−12,12], [−12,22]). Its two lateral boundaries are circles of radius |48+35i| about 96 exp(∓12i). The strip is inside the disc about the −12° input centre and outside the disc about the +12° input centre, or vice versa according to the angle convention. To fix the signs, increasing u decreases the polar angle, increasing distance to the centre at +12° polar angle. Thus it is **outside** the disc centred at +12° and **inside** the disc centred at −12°. Thickening the strip by the peg radius expands the outer constraint and shrinks the inner one by that radius. A whole peg fitting there restores the original two inequalities. For r ≤ 71.61 the entire peg is inside the rim. Distances are strictly monotone on this local branch, so neither angular endpoint can be crossed. This rules out a first loss of a lower guide or premature escape. If the box itself is moved, two separated hub axes fix it while the initial pair is engaged.

At v = −8°, 0°, +8° the radii are 51.802, 59.405 and 67.483 mm. The three constant-v cross arcs have radii 48.303, 55.522 and 63.405. At each checkpoint **every other arc** is radially more than a peg diameter (3.2 mm) away. A complete disc fitting in the remaining exact-width circular channel has its centre on the centreline. Thus u must be +12°, −12°, +12° in order. At v = +12° the same final channel still forces u = +12°. Near home the first exact concentric arc forces v = −12° and only the bottom blade can turn. Even if a round peg can cut a corner slightly, it cannot skip a checkpoint.

Apply the [crossed plate recurrence](CROSS.md#counting-steps-without-assuming-detents) at these three crossings. Each complete traversal forces two complete traversals below it, separated by turns of the upper blade. The explicit path attains the bound of **2^(n+2) − 2n − 5** steps with n moving blades. Once the peg exits the rim its radius continues increasing to +130°. The guide then has at least 118° relative rotation against a 104° span, so the blade can lift vertically. The opposite hub ends at radius 17 and the blade at 77, with 96 between axes.

## Checks on the printable approximation

Run `python -m puzzle.fan` and `python -m puzzle.fan_check`. For each angular subinterval the latter compares the gap at its midpoint to a bound on the motion of every vertex, 77 times the half-angle in radians. A positive margin covers the entire subinterval subject to numerical distance accuracy. The rail check uses relative motion. Rotational symmetry and the vertical spacing reduce the stack to these local checks. The code separately tries blocked moves. These are tests of a feasible route. The proof of optimality applies to the ideal part.
