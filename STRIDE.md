# Two shuttles with an adjustable stride

A proposed fixed-catalogue construction. The number of single-piece steps to disassemble the **ideal** puzzle is Θ(2^(k²)) with **N = k+4 pieces**. Six shapes suffice across all sizes, including the housing. The [CAD](puzzle/stride.py) also produces a printable approximation. At four cams a solution exploiting its play is already much shorter than the ideal lower bound.

![The red tooth rides in the yellow slot. The distances between the lower slides are enlarged and the housing is omitted.](docs/img/stride-open.png)

## Start with the two shuttles

Look straight down. A (yellow) has a slot with a straight side and a sloping side. B (red) has a 4 mm square tooth in that slot. B can slide to the right. A can slide to the right and a short distance across. The further across A goes, the more room the tooth has. Let a and b be rightward displacements, y the crosswise displacement of A, and q the position of two green stops on the last slide.

In aligned poses during the working stroke, the constraints include

    y ≤ q,       0 ≤ b − a ≤ max(0,y).

Set y = q = 4 mm. B can go 4 mm. To go further it must wait for A to catch up. From a = b = 0 to a = b = 96 that takes 24 pairs of turns if the pair stays engaged and aligned throughout. At 1 mm it takes 96 pairs. Moving both together would cover the whole distance in one continuous motion. This is why the definition of a step matters.

The full puzzle can lose contact before 96 mm. The route below deliberately keeps going straight. The lower bound only uses the first 8 mm and allows rotation. No optimality claim is made for the route.

## A single profile at every level

Use an input Q₀ and k successive slides Q₁,…,Qₖ. Qₖ is the green head with the stops. The others have square pins. Displacements uᵢ alternate along positive X and Y, ending in Y. Put q = uₖ. Each interface makes uᵢ₊₁ ≤ f(uᵢ). Each pin below the head is confined to −8 ≤ uᵢ ≤ 12. Dimensions in this note are in mm.

Use straight segments through the following input-output pairs outside the interval (0,1).

    (−8,−8), (−4,−8), (0,0), (1,1/128), (4,1), (8,4), (12,8), (16,8)

On 0 < t ≤ 1 put

    f(t) = t · 2^[−1 − 2√(9 + log₂(1/t))].

This is continuous, nondecreasing and uses one curved arc. To see the point of that arc, write t = 2^(9−j²). The square root is j, so the output is 2^(9−(j+1)²). Equivalently, the extra exponents are consecutive odd numbers. No tiny teeth have to be counted.

Set the input to 12, then advance each slide as far as the preceding one allows. Monotonicity makes these positions upper bounds under **any** order of moves while the stack is engaged. They are attained in order.

|k|Maximum after k cams|Pairs on the 96 mm route|Pairs on a shorter STL route|
|---:|---:|---:|---:|
|1|8 mm|12|11|
|2|4 mm|24|19|
|3|1 mm|96|41|
|4|1/128 mm|12,288|84|
|5|1/65,536 mm|6,291,456|107|
|6|1/134,217,728 mm|12,884,901,888|107|

For k ≥ 3 the allowance is δ = 2^(9−k²) mm. The small sizes show how it works. The asymptotic result depends on exact geometry.

## Geometry and engagement

Here are the details needed to check the three-dimensional claim. All coordinates refer to the unshifted parts. Expert readers can also inspect the dimensions in [stride.py](puzzle/stride.py). Set both clearance parameters to zero and use the exact f for the theorem.

* A occupies [−36,36] × [−36,0] × [0,6]. Its through slot opens at the back. In local coordinates X′,Y′ the void has Y′ ≤ −6 and 0 ≤ X′ ≤ 4 + max(0,−16−Y′). The right edge of the opening at Y′ = −36 is X′ = 24. Solid material joins both arms above the slot.
* B is on an exact X dovetail above A. Its tooth occupies [0,4] × [−20,−16] × [2,9]. Its body is [−26,26] × [−25,−7] × [8,13.4]. A housing stop at X = −26 prevents b < 0. Open the rail toward positive X.
* The head has two vertical posts on X intervals [−19,−15] and [15,19], with Y in [q,q+4] and reaching Z = 6. A separate latch across X in [26,30], Y in [q−4,q+4] and Z in [9,12] blocks B at q = −8. Its support is on the positive Y side. It clears B once q ≥ 0.
* H has cheeks touching the faces of A at Z = 0 and 6, including a patch around (X,Y) = (−8,−22). A rear wall lies at Y = −44 across X in [−12,−5]. All these fixed strips miss the withdrawal paths of the posts. The cheeks fix out-of-plane motion locally. On a common open patch, a small tilt would increase the vertical thickness above 6. Vertical translation alone is also trapped. Continue this constraint as long as that patch stays covered.
* Decks run at 12 mm pitch with the top of the head at Z = −12. In coordinates (r,s) along and across travel, each deck covers [−20,20] × [−22,46] and is 8 thick. In the underside cut a 4-deep recess with −8 ≤ s ≤ 16 and −f(s) ≤ r ≤ 20. The pin below rises 7 above its deck and occupies [0,4]² in its own coordinates. In the recess it covers [−v,4−v] × [u,u+4] for consecutive displacements u,v. The bottom left corner gives v ≤ f(u). Monotonicity makes it sufficient. The two sides in s bound u. The open r end lets the upper slide withdraw toward negative travel.
* A positive-side upright at s in [34.5,45.5] carries a longitudinal dovetail into the underside of the deck two levels above. Its centre is s = 40. The head has a shorter upright. H supplies both top sockets. The section has a 5-wide neck and an 8-wide end at depth 3. Positive length of exact engagement confines the relative movement to axial translation. Two nearby interior cross sections cannot tilt in an equal keyed socket, and the taper prevents lifting out. The same argument applies to B. The two perpendicular guides of H prevent H itself moving alone.
* Start with u₀ = −6 and all remaining uᵢ = −8, y = −8, a = b = 0, with A square to its guides. The rear wall and both posts fix its angle and y when q = −8. The latch and stop fix B. The tooth then fixes a. The flat part of f holds every level above Q₀ locally. Only Q₀ moves, on a two-sided open interval. All pieces have connected interiors. The CAD specifies the outside connections of H, away from the three exit corridors.

To justify using the rails throughout, start at H and propagate the guides down both parity chains. Before a first loss of engagement the rear wall and posts give q ≥ −8 as shown below. The head cannot go past 12 because the pin below blocks its recess first. In this range the pin stays within the deck along r, so the sides in s confine the next lower displacement. Continue downward. The rails retain at least 40−20 = 20 mm of overlap, and each projecting upright clears the crossing deck, whose reach is at most 32. Thus a first loss of engagement cannot occur within these bounds. At home the same local argument applies for every k.

## A bound that survives tilt

Take k ≥ 4, so δ ≤ 1/128. Work up to the first b = 8. As a bootstrap suppose the origin of A is (a,y) with −3 < a < 11, −10 < y < 1 and its in-plane angle satisfies |θ| < 0.08 radians. This contains the start. We derive stricter bounds throughout the motion, ruling out a first departure.

Write c = cos θ and let d(X) = y + (X−a) tan θ be the world Y of the front edge of A at world X. The posts and rear wall give

    d(−18), d(18) ≤ q ≤ δ,       d(−8) − 36/c ≥ −44.

The relevant edges stay present. The front contact positions have |X′| < 30 and Y′ = 0. The rear contact at X = −8 is on the solid left arm with X′ < 0. A post cannot pass through an edge by continuity. In particular d(−8) ≥ −8 and q ≥ −8. Interpolation gives y ≤ δ and extrapolation from −8 gives y ≥ −8−19 tan(0.08) > −9.53. The cheek patch around (−8,−22) stays inside solid A.

The tooth spans X in [b,b+4] ⊂ [0,12]. Both ends are at least 6 mm from the nearer post measurement. Consequently

    d(X) ≤ δ − t,       t = 6 |tan θ| < 0.49.

At each end of the tooth look at just the strip Y = −16−s with 0 ≤ s ≤ t. Its local Y′ = (Y−d(X))c satisfies

    −16−Y′ = (16+s+d(X))c−16 ≤ δ.

These points remain within the outline of A. Indeed d(X) ≥ −8−20 tan(0.08), so −21 < Y′ < −6, and |X′| < 18. Hence all four corners of that strip must fit between local X′ = 0 and X′ = 4+δ. Their projected width is

    4c + t |sin θ| = 4c + 6 sin²θ / c ≥ 4 + 3 sin²θ.

It follows that |θ| < 0.052. At Y = −16, the left end has 0 ≤ X′ ≤ 4+δ−4c, where X′ = (b−a)c + (−16−y)sin θ. Thus |a−b| < 2, closing the bootstrap. This also verifies that the left and rear contacts used above remain well inside their strips.

When A is stationary, θ and t are fixed. Moving B by Δb shifts the entire projected strip by c Δb. Its width is at least 4, leaving a range of at most δ/c for b. This applies to arbitrary continuous motion in one step even if it reverses. B is still guided and every other piece is captured until b reaches 8. Only moves of B change b. Therefore at least

    8 cos(0.08) / δ > 7 / δ

steps are necessary. In particular at k = 4 the exact model needs **at least 1,021 steps** by rounding the first expression up. This counts only the initial portion of the path.

## Complete separation

Set Q₀,…,Qₖ in order to their maxima. Shift A toward positive Y to y = δ. Advance B by δ and then A by δ. Repeat until a = b = 96, keeping both straight even when guides have run out. The trailing edge of A is now at X = 60, past all of H and the latch. Take A toward positive Y so the tooth leaves through the open back. Take B out toward positive X. Withdraw Qₖ,…,Q₀ in that order, each toward its negative axis. The square pin below runs out through the open end. Extend each withdrawal sufficiently far, parking the first piece on each ray furthest away. All these moves reverse.

Combining the last catch-up and the withdrawal of A gives 2⌈96/δ⌉ + 2k + 4 steps. Together the bounds give Θ(2^(k²)) or Θ(2^((N−4)²)) with N total pieces. In particular log₂ of the minimum is N²−8N+O(1). The shift in the exponent matters when comparing finite counts.

## What the STLs actually do

The six files use 0.20 mm of guide allowance and 0.30 mm of horizontal allowance per tooth flank. The printed cam replaces the arc through (1,1/128) by a flat up to (1,0) followed by a line to (4,1). Above 4 it keeps the same profile. This is the same finite profile at all sizes. Call it F.

There is an explicit shortcut in these solids. Keep the nominal rail axes. Start at v₀ = 12 and set vᵢ₊₁ = F(vᵢ)+0.30. The head can reach 8.30, 4.60, 1.75, 0.55 and then 0.30 mm. Start A with a 0.30 mm lead. The tooth has 0.30 mm extra on each side so the stride becomes vₖ+0.60. With a shorter last stride this gives the last column of the table. At k = 4 this is just **180 total steps**, versus at least 1,021 for the exact puzzle. Further cams leave the stride at 0.90 mm. There is no superexponential guarantee for the STLs. Even a perfectly faithful print would have the designed-in play.

Run `python -m puzzle.stride` for the solid checks. They use continuous swept triangle prisms, with identical relative steps checked once. The ideal numerical witnesses use chords through the required operating points. The proof uses the exact arc. Neither the sweeps nor slicing certify a physical fit.
