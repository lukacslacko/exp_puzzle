# Distributed positions on a single fixed surface

**Proposed family.** Two fixed shapes, a plate and a stand. N = k+2 pieces. The shortest solution has Θ(2^(k²)) steps. Even allowing simultaneous movement, the bottom plate has to cover Ω(2^(k²)) distance in the stand frame. There is a schedule with only O(4^k) working stations per plate. A sufficiently small uniform inward offset of order **8^(−k)/N²** preserves the order of growth. The constants in the offset result are existential.

This uses a continuous surface with **infinitely many grooves** getting finer toward one edge. The finite [print versions](BANDS.md) implement the first two or three tracks with a rectangular pin and conventional slots. The unlimited family uses a pyramid instead. It is not a finite mesh or a catalogue of semialgebraic solids. This distinction matters for the [path-length bound](LENGTH.md).

## 1. Encode all the interfaces on the same pair of faces

Take the 245 mm outer geometry from [bands.py](puzzle/bands.py). In particular the stand has two perpendicular pairs of guide rails. Successive plates repeat by a 90° turn at pitch 8 mm. Their long guides have half length 56, centres at transverse ±117, and strips 11 wide. Use the exact fit, a continuous deck with no viewing windows or wing holes, and the same outboard legs. Replace the pin and channel details as follows.

Use the intervals

|i|Lᵢ|Hᵢ|Number mᵢ of sections on the next plate|
|---:|---:|---:|---:|
|1|−40|−28|3|
|2|−22|−10|9|
|3|−4|32|33|
|4|−49.5|49.5|129|
|i ≥ 5|−53 + 2s|−53 + 3s|2^(2i−1)+1|

Here s = 2^(5−i). Iᵢ denotes [Lᵢ,Hᵢ]. For **every** i ≥ 1 draw a path Cᵢ in the plane of consecutive plate displacements (u,v). Number the mᵢ equal sections of Iᵢ₊₁ starting at 0. Put a horizontal segment spanning Iᵢ at the bottom of each section. Connect to the top of the section at the right end for even sections and the left end for odd ones. Continue the final right-end stroke vertically to infinity. These are precisely the alternating constraints of [the finite versions](BANDS.md#why-the-product-has-a-square-exponent).

All paths are disjoint. The first three have disjoint u ranges. The fourth fits below them, with its outgoing ray to their right. All further paths and their rays lie in disjoint u bands to the left. Include the limit ray u = −53, v ≥ −53 to get a closed set C. Every finite-index path is separated by a positive distance from the rest. The extra ray cannot be reached from one of them.

Now turn the picture into one solid. In an upper plate's local deck coordinates the centre of the pin below is (X,Y) = (−v,−u). Transfer C by this same reflection and call its image G. Use maximum-norm distance in the plane.

* Give the lower plate an upward square pyramid at its centre, with height h = 3.35 above its deck and slope one. Its top surface at horizontal distance t from the tip axis has height h−t for 0 ≤ t ≤ h. Join its base to the deck.
* The underside height of the plate immediately above, measured from the lower deck's top plane, is h − min(h−0.5, dist((X,Y),G)). The deck is solid above this graph, with its top at 8. In the outboard rail strips leave the original sockets and legs. The height graph can cover all |Y| ≤ 100, since it is already flat away from the grooves.

If the tip is on G, the distance at every other point is at most its distance from the tip. The pyramid fits. If the tip is off G and inside the deck boundary, the ceiling above it is strictly too low. Nearby interior points of the pyramid penetrate. This proves the required relation exactly. The exit rays continue beyond the deck edge so a departing pyramid also clears the last part of the ceiling. The graph is 1-Lipschitz. The deck has a continuous thick interior layer above it. The rails, legs and pyramid attach by full faces. Each piece has path-connected interior.

## 2. Why it has to use all the different tracks

Put the first k+1 moving plates at the low ends of I₁,…,Iₖ₊₁. Plate 1 alone can start, since each next interval initially demands the high end of the previous one. There is one local degree of freedom. One can start a little inside the first slide for a two-sided neighbourhood.

The exact guides confine each plate to its own axis. For offsets of magnitude at most 54 the overlap along any rail is at least 112−108 = 4 mm. The intervening deck reaches at most 56+54 = 110, short of the leg at 111.5. Parts three levels apart miss in height. Up to the top plate reaching its final station, no offset can be the first to leave this range. Indeed each pair stays on its own component Cᵢ by continuity. The coordinate of each lower plate is bounded by the track above it, and the top plate is bounded below by the last track. A departing plate can run to the right once the one above is gone.

The proof and recurrence in [BANDS.md](BANDS.md#why-the-product-has-a-square-exponent) now give Θ(2^(k²)) steps including full separation. At each interface i a complete upper crossing forces bᵢ = 2^(2i−1) full traversals underneath. This uses only the alternating transverse lines met by the path. It holds even with simultaneous motion. Iterating forces at least 2^(k²) traversals of the 12 mm bottom stroke. This is a true lower bound on distance, unlike the [two shuttles](STRIDE.md), which can simply travel together if that rule is relaxed.

During the centred solution, each plate visits at most mₖ+1 working stations at step boundaries. The finest interval spacing is of order 8^(−k). Large-scale motion and small-scale resolution are both present. The same catalogue does **not** make a fixed positive tolerance suffice at arbitrarily large k.

## 3. How sensitive is the result?

Here is a stability argument for the ideal pointed design. Fix the stand. Inset each moving solid by ε, retaining its main connected core. Distances are in mm. There are catalogue constants c,C > 0 such that, if

    0 < ε ≤ c · 8^(−k) / N²,

the required bottom distance remains Ω(2^(k²)) and the minimum number of turns remains Θ(2^(k²)). This is an asymptotic tolerance statement. It supplies no calibrated value of c for a printer.

**Why a fitted guide has only O(ε) error.** Work in the parent guide's frame in a small neighbourhood of its aligned translations, with at least 3 mm overlap. In the cross section, z is vertical and y runs across a single guide. The male bottom is at z = −3, and the two exact side contacts have equations ±y + z/2 = 1.7. Restrict attention to patches a fixed positive distance from the face edges. The uncut normal gap at each such contact can be negative by at most O(ε) after insetting. Otherwise a point pushed just over ε into the original male surface would also be more than ε inside the female wall. Both inward points lie in the main cores. On these fixed flat patches the inward normal segments lead straight into the rail material.

For detail, suppose transverse displacement and rotation were arbitrarily large relative to ε in poses approaching alignment. Divide the non-axial error by its norm and take a converging subsequence, also taking a limit of the axial positions. The first-order velocity at two distinct interior axial coordinates x has components

    U_y = t_y + ω_z x − ω_x z,     U_z = t_z + ω_x y − ω_y x.

Use the guide centre as the transverse origin. The axial translation is factored out. The limit has unit norm in the five transverse and rotation coordinates. The floor at y = ±1 requires t_z−ω_y x ≥ |ω_x|. At symmetric side contacts of equal height the inequalities ±U_y + U_z/2 ≤ 0 add to t_z−ω_y x ≤ 0. Thus ω_x = 0 and t_z−ω_y x = 0. Two distinct x values force t_z = ω_y = 0. The sides now give t_y+ω_z x = 0 at both values, killing both remaining coordinates. This contradicts unit norm. Compactness of the axial overlap range makes the O(ε) bound uniform in a fixed neighbourhood. At ε = 0 the same argument gives the local prismatic constraint itself.

**Accumulated error.** Start in the nominal pose and continue while all axes and guides remain in those neighbourhoods and the axial coordinates are within ±54. Following each parity chain adds O(ε) rotation at each joint. Each relative translation has bounded length, so accumulated position error from drift of the axes is at most O(N² ε). Here uᵢ is each marker's actual displacement projected on its original axis. Orientations are within O(N ε) of nominal. In particular every intended relative contact differs from the aligned one at the projected offsets by at most E = C N² ε, increasing the fixed C when needed.

**Tip test with an inset.** Before escape the nominal pyramid centre projects within |X|,|Y| ≤ 54, with room inside the deck edge. A point on the axis 3ε below the nominal apex is more than ε inside the pyramid and is connected down the axis to the deck core. The graph above is 1-Lipschitz. If the projected distance to G exceeds a sufficiently large constant times E, the displaced test point lies more than ε inside the upper material. To see this, the relative X,Y and height errors are O(E) and across an ε-ball the graph changes by at most ε. The point is also far below the sockets. Within that central region the retained material connects vertically to the solid deck. This contradicts nonpenetration. Hence each (uᵢ,uᵢ₊₁) stays within E of C, absorbing the new constant.

**No switching components.** For i ≤ k the distance from Cᵢ to every other component is at least 8^(−k). For the first four use the half-millimetre separation or more. For i ≥ 5 the next u gap is s/2. Every section spacing |Iᵢ₊₁|/mᵢ is also at least 8^(−k). In the tail it is 2^(4−i)/(2^(2i−1)+1) ≥ 16 · 8^(−i). Choose c so E is less than a tenth of these bounds. Continuity now confines every pair to the tube about its own track. This improves the axial bootstrap to ±(53+E) until the top crosses its last midpoint. The guide overlap and orientation estimates also improve strictly, so there is no earlier loss of a guide.

At the midpoint of each section the preceding coordinate must be within E of the prescribed end, since all horizontal runs are farther away. Those end neighbourhoods lie outside the preceding track's first and last midpoints. A trip between them still crosses every midpoint in between. The same nested count forces at least 2^(k²) complete bottom traversals between its two end neighbourhoods. Each costs at least 12−2E mm. Under the one-piece rule the traversals have to be separated by motions of the next plate, so they also cost at least that many bottom moves. The original, centred disassembly remains legal after removing material. This proves both orders of growth.

## 4. Why fine geometry is essential here

The ordinary two- and three-track STLs have a finite number of flat faces. The ideal surface above has infinitely many straight runs and reversing turns. Intersecting its equal-height set with a suitable line already gives infinitely many separated points. A semialgebraic subset of a line is a finite union of intervals and points. The infinite surface falls outside the assumptions of [the stronger bound](LENGTH.md). It respects [the general clearance bound](CLEARANCE.md), which requires at least exponentially fine relative resolution to retain a quadratic exponent.

For instance the horizontal line v = 0 in the (u,v) diagram meets every tail exit at a different u and also the limiting ray. In the tail there are no other intersections with that line. The infinity of **separated features** is independent of how many connected surface patches one chooses to count.
