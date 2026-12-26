# Clearances of the nested and selectable tracks

The one-piece counts in [Nested tracks](BANDS.md) and [the selectable plate](SELECTOR.md) survive the supplied play **under a small-rotation assumption**. In particular, off-axis translations alone do not let an ideal rigid print skip a turn. This test extends the [open-frame check](PLAY.md) to narrow rectangular pins and several channels on one piece.

Use the CAD dimensions before STL rounding. Fix the stand and start at nominal home. Allow arbitrary translations. Until the first final-section midpoint of the top plate, require that each orientation differ from nominal by an angle θ with

    400 sin(|θ|/2) ≤ 0.05 mm,

where 400 has units of mm. This bounds the motion of any vector of length at most 200 mm by 0.05 mm. It permits about 0.014°. This is a conservative sufficient condition. The rails have not been proved to enforce it. Real print and material errors are outside the calculation.

For the nested model use any depth listed in its table. For the selector use any one of the printed settings at every interface, with two through five moving plates. Write [Lᵢ,Hᵢ] for each plate's nominal interval and dᵢ for the section pitch at which it is driven by the plate below. At every driven level dᵢ ≥ 2.75 mm. Plate 1 moves freely between its ends when the next plate is home.

## 1. Hold the guides in range

Use the centre of each plate's top deck as its reference, resolved along its original axial, transverse and vertical directions. Write uᵢ for axial displacement. For each plate relative to its guiding plate two levels down or the stand, let t be the difference of transverse shifts and s the difference of vertical shifts, ignoring the nominal level spacing. Work until the top reaches Hₙ−dₙ/2. Provisionally assume

    Lᵢ−2 ≤ uᵢ ≤ Hᵢ+2,      |t| ≤ 0.7,       |s| ≤ 0.9.

Throughout these ranges, any sample below and its nominal image under pure relative translation have lengths below 200 mm in their respective frames. Changing both rotations to nominal introduces at most 0.10 mm of error in relative position. For instance, first undo the rotation of the source piece. Then undo the receiving rotation on the nominal point. The first difference is preserved in length by the receiving rotation.

There are at least 8 mm of nominal overlap between paired guides. Sample the two outer bottom corners of a single male rail halfway along the overlap. In the receiving frame their transverse coordinates relative to the socket are t ± 3.2 and their heights are −3+s, up to 0.10 mm. They stay inside the 11 mm strip, below the top face, above the bottom face and away from the open ends. The rail material at these samples is solid except in the female profile. Boundary samples can equivalently be taken as limits of interior points.

The floor at −3.2 gives s ≥ −0.30. The maximum socket half width of 3.4 gives |t| ≤ 0.30. The socket half width at height z is 1.9−(15/32)z for −3.2 ≤ z ≤ 0. One sample is at transverse distance at least 3.1, and its height is at least −3.1+s. Therefore

    3.1 ≤ 1.9 + (15/32)(3.1−s),        s ≤ 0.54.

In a stack of at most five plates the two guide chains have at most three and two links. Thus consecutive plates have relative height error |D| ≤ 3·0.54+2·0.30 = 2.22. The absolute transverse shift of any plate is at most 0.90. A plate with another above has at most two joints and transverse shift at most 0.60.

## 2. Stay in the chosen groove

In the upper plate's local plane the lower pin centre, ignoring rotations, is

    (−v+λ, −u+μ),       |λ| ≤ 0.60,       |μ| ≤ 0.90,

where u is the lower axial displacement and v is the upper one. Here λ comes from the lower plate's transverse shift and μ from the upper one's. The pin's half widths in this projection are x and y. Across all four files, 0.625 ≤ x ≤ 1.15 and 1 ≤ y ≤ 1.5. The cut increases both by 0.25.

Take a horizontal section of the pin at height p above its deck with 0.2 ≤ p ≤ 3.15 and 0.7 ≤ p+D ≤ 4.05. Such a p varies continuously, for example by clamping 2−D to [0.2,3.15]. Use D equal to lower minus upper height error. Even with the 0.10 rotation allowance the section is inside the slotted layer, which spans heights 0.5 to 4.25 in nominal registration.

Every point of this section remains inside the **central web**. In X at most 2+0.60+1.15+0.10 = 3.85 mm beyond the nominal interval is needed. There are at least 6 mm to the edge. In Y the worst extension is 2+0.90+1.50+0.10 = 4.50 mm. The wing holes start 5 mm beyond the extreme transverse runs. The sight windows are within the projected channel footprints. Consequently the whole section must lie in a slot. The slots have disjoint transverse ranges, with at least 1 mm of solid web. Continuity keeps the section in its original slot.

The two extreme Y samples must lie within the slot's transverse limits, extended from the track by y+0.25. One X sample must remain on the inside of its closed end, extended by x+0.25. Subtracting the pin half widths gives

    Lᵢ−1.25 ≤ u ≤ Hᵢ+1.25,            v ≥ Lᵢ₊₁−0.95.

Every plate except the top has an upper neighbour. The top positive limit follows from stopping at the first final midpoint. These inequalities and the rail bounds strictly improve all the provisional bounds. By continuity no escape from them precedes the stopping event.

## 3. Count unavoidable stops

At a midpoint v = Lᵢ₊₁+(j+½)dᵢ₊₁, use the two pin samples with offsets (−λ,±y) in the nominal upper frame. They exist since x ≥ 0.625 > 0.60. Their X projections are within 0.10 of the midpoint. For each file dᵢ₊₁/2 > x+0.25+0.10, so neither point can be in a long horizontal run of the displacement diagram. Both must be in the short connecting run. In Y they force

    |u−Hᵢ| ≤ 1.25 for even j,         |u−Lᵢ| ≤ 1.25 for odd j.

These two end regions are disjoint and lie beyond every midpoint of the preceding driven level because 1.25 < 2.75/2. A complete upper traversal still needs alternating full lower trips. Only a move of the corresponding plate can change its axial coordinate. As in the [exact count](BANDS.md#why-the-product-has-a-square-exponent), each midpoint therefore costs its own upper step, with the forced intervening lower steps. Starting from home includes preparing the lower levels for the first high demand. All lower plates must move again after the top reaches its final midpoint. The centred route with the extra play attains this bound.

The numeric conditions are checked directly against the CAD classes by `python tests/track_play.py`. The finite checks do not substitute for the first-exit argument.

## 4. One shape including the base

For the [identical copies](IDENTICAL.md) the same result holds under the same 0.05 mm per-piece rotation allowance. The changes are as follows.

The first slide has the inverted bar at the 42 mm offset. Test the two top outer edges y = ±4 at the middle of the overlap, z = 2.5 before vertical shift. The provisional ranges still keep these points outside the central pin bypass and inside the outer envelope of the special guide, away from the adjacent open wing and shallow recess. The socket shoulder at 2.7 gives s ≤ 0.30. The maximum socket half width is 4.4, giving |t| ≤ 0.50. At heights up to 2.7 the local half width is 1.7+z for z ≥ 0.5. At least one sample has transverse magnitude 3.9 or greater, forcing 3.9 ≤ 1.7+2.5+s+0.10 and s ≥ −0.40.

All remaining guides obey §1. The extreme vertical shifts of plates 1 through 5 are bounded by [−0.40,0.30], [−0.30,0.54], [−0.70,0.84], [−0.60,1.08] and [−1.00,1.38]. Consecutive differences have magnitude at most 2.08. The transverse bounds are 0.50, 0.30, 0.80, 0.60 and 1.10. Thus |λ| ≤ 0.80 and |μ| ≤ 1.10.

The rectangular pin rises to 5.5. Take p by clamping 4−D to [2.65,5.35]. Then 2.95 ≤ p+D ≤ 5.7, inside the working cut from 2.75 to 5.9 even with rotation error. All samples stay in the middle web since 30+2+1.10+1.25+0.10 = 34.45 < 35. The same outer samples improve the axial bounds to 1.45 mm in the transverse track direction and 1.15 mm at the closed end.

For a midpoint, clamp −λ to the available range [−0.75,0.75] of X offsets. This leaves an error of at most 0.05+0.10. The long runs have half width 1 and pitch 3, so both samples still lie in the connector. Their Y offsets are ±1.25, forcing the lower coordinate within 1.10+0.10+0.25 = 1.45 of the required end. This is strictly less than the first midpoint distance of 1.5. The count follows as in §3.
