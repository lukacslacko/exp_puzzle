# A fixed catalogue with doubly exponential step count

[Compare repeated squaring with the square exponent](https://lukacslacko.github.io/exp_puzzle/order.html#powers). The [two-profile proof](ORDER.md) obtains both rates in one housing by changing only the order of the cams.

**Construction for exact solids.** This uses the one-moving-piece metric. It exploits contact precision and would make a terrible large physical puzzle. It is independent of the printable crossed plates. This is a proposed proof, open to checking. No historical priority claim.

For every k ≥ 2 use k+1 slides Q₀,…,Qₖ, a fixed housing H and two shuttles A and B. Thus **N = k+4** pieces. Only the multiplicities of two slide shapes depend on k. All dimensions below are constants. The goal is complete separation. There is a stepwise path, and every such path needs at least

    1/(2δ) = 2^(2^(N−4) − 1) steps,    δ = (1/2)^(2^k).

Even continuously curved paths within a single step count only once. The argument bounds what can change between the ends of that step.

## 1. The input stack

First consider guides as exact. A realization follows below. The slides have orthogonal alternating horizontal axes. Write uᵢ for the signed travel of Qᵢ. Up to the first release impose

    −1 ≤ uᵢ ≤ 1/2
    uᵢ₊₁ ≤ f(uᵢ)
    f(u) = −1          for u ≤ −1/2
            2u          for −1/2 ≤ u ≤ 0
            u²          for 0 ≤ u ≤ 1/2.

Continue f monotonically past 1/2 for the small width of a pin, e.g. by a constant. Start at u₀ = −3/4, all other uᵢ = −1. The flat interval freezes the rest locally. Set u₀ to 1/2, then successively set each slide to its largest possible value. Induction gives uₖ ≤ δ everywhere and equality here.

The top slide runs along Y. It carries a vertical post on which A rides. Write g(u)=max(0,u), extended constantly beyond 1/2. With the post engaged the available sideways displacement of A is at most g(δ)=δ.

## 2. Two shuttles

A can translate sideways (x) and vertically (z). B is on an exact vertical prismatic guide, with displacement b. In the untilted poses the working constraints are

    0 ≤ x ≤ g(uₖ),        b ≤ z ≤ b+x.

In the initial neighbourhood an extra lip on Qₖ holds A down. The pair is frozen. Only Q₀ moves. After setting the slides, move A sideways by δ, then lift A by δ, B by δ, A by δ, B by δ, and so on. B cannot make a long jump because A is stationary during every step of B. If simultaneous motion were allowed both could simply rise together.

Here are concrete dimensions to address rotation, engagement and exit. Use X,Y,Z for world coordinates. Coordinates in a part refer to its pose at zero travel.

* A is the brick [0,12] × [−4,4] × [0,20]. H sandwiches its broad faces exactly between parallel vertical cheeks at Y=±4, with strips of contact on both faces. This leaves only motion in the XZ plane, including a possible tilt θ about Y. A wall at X=0 supports its left edge. A short shelf under X in [1,2] at Z=0 stops descent. All guides extend high enough for the first two units of travel, and end above, say at Z=36. Leave the top open.
* Cut a through window parallel to Z in A, with −1 ≤ Y ≤ 3/4 and **5−g(Y) ≤ X ≤ 7**. The post of Qₖ has footprint [5,6] × [uₖ,uₖ+1/4] and extends from Z=−1 to 18. The Y walls bound uₖ. In an aligned pose the post's left edge at its smallest Y gives x ≤ g(uₖ). The opposite side has ample room.
* Put a tongue on A at X from 12 to 15, Y from −0.4 to 0.4, Z from 0 to 1. The extra lip of Qₖ at X from 13 to 14 covers Y from uₖ+0.8 to uₖ+2.25, Z from 1 to 1.5, on a stem occupying the last 0.25 of that Y range down to the slide. It overlaps the tongue at home and clears as uₖ increases. No support is required at the right end of the tongue.
* B carries a rectangular tooth into the front face of A. In XZ it occupies [9,10] × [10+b,10.5+b]. Mill the front face of A from Y=−4 to −2.5. The open slot is **0 ≤ X ≤ 10.5, X ≤ Z ≤ 10.5** in A's own coordinates. It opens through the left edge. This void misses the post window. The tooth reaches Y=−3. Its top edge and bottom-right corner give exactly b ≤ z ≤ b+x without tilt. Mount the vertical guide of B outside the front face, beside the tooth's path. B is free to slide out upward once clear.
* Leave a clear corridor at X in [5,6] through the front cheek for post withdrawal toward −Y. For example put opposed cheek strips at X in [0.5,2] and [7.5,8.5]. The lip at X in [13,14] also has a clear path. Connect fixed structures from the rear and outside. No crossbar above the moving pieces is needed.

## 3. Tilt cannot defeat the bound

Use a first-exit argument. Up to b=1, first restrict attention to |b|<2, |z|<3, |x|<1 and |θ|<0.05 radians, where (x,z) is the world position of the local XZ origin of A. These bounds ensure the shelf, opposed face patches, post, tooth and initial rails are still engaged. The following stricter estimates will keep the motion in this neighbourhood. Exact opposed face patches prevent out-of-plane motion locally by nonpenetration on the same open patch on both sides. By continuation this holds throughout.

Let a(h) be the world X coordinate of A's left edge at world height h. At every h from 4 to 16 the left edge is present at the wall (use Y=2) and the post passes through the window. Their horizontal separation gives

    0 ≤ a(h) ≤ 5 − (5−g(uₖ))/cos θ ≤ δ.

In fact the line at X=5 on the post must be at local X ≥ 5−g(uₖ). Taking limits from inside the post justifies using its boundary. Hence |tan θ| ≤ δ/12 and |x| ≤ 2δ by linear extrapolation. For a point on the right edge of B's tooth, at height h in [4,16], its local coordinate in A is

    X' = (10−a(h)) cos θ,    10−2δ ≤ X' ≤ 10.

The bottom-right corner must have local Z' ≥ X' ≥ 10−2δ. The top-right must have Z' ≤ 10.5. Thus for **any fixed A**, the range of b has length at most

    (0.5+2δ)/cos θ − 0.5.

More sharply 10−X' ≤ δ + 10(1−cos θ) ≤ 1.1δ, so that range is < 2δ for δ ≤ 1/16. Also |z−b| < 3δ by the same two corners (the rotation contributes at most 11δ/12 and the cosine error less than 0.1δ). The shelf implies z ≥ −3δ, so b ≥ −6δ. This closes the first-exit argument. In the initial neighbourhood g=0, forcing θ=x=0, the lip and shelf give z=0 and the tooth gives b=0.

Before b reaches 1 no piece can escape. Only steps of B change b. Even moving the housing alone cannot help since it engages two nonparallel guides. A continuous path to separation therefore requires at least 1/(2δ) steps of B alone.

## 4. Building the stack and taking it apart

This detail matters because a different length of case for every k would change the question.

Put the top of Qₖ at Z=−1 and each next deck 8 lower. Each deck is 5 thick. Local coordinates (r,s) are the travel direction and the other horizontal direction, always using the **positive** world axes. Use r in [−10,10], s in [−10,23]. There are two reflected versions. Only the uppermost Y slide has the long post and lip. All others have a short vertical pin on the top at r and s in [0,1/4], rising 4 units. In the underside of the slide above, make a recess of depth 2 with

    −1 ≤ s ≤ 3/4,       −f(s) ≤ r ≤ 10.

The pin in this frame has rectangle [−v,−v+1/4] × [u,u+1/4] for lower and upper displacements u,v. Monotonicity gives v ≤ f(u) exactly. The right edge is open so the **upper** slide can withdraw in its negative direction when no longer restrained by the next one above. Each lower pin stays bounded in s until that happens.

Use a single exact longitudinal dovetail on the **positive transverse side only**, centred at s=20. Each deck has an underside socket there, open at both ends. An upright on its upper face at s in [18,22] reaches past the next deck and carries a matching male guide in the socket two levels above. For example use a neck of width 2 increasing to 3 over depth 1.5, with a 2-wide stem in the last unit before the socket. Use full length in r. An exact keyed prism with positive engagement permits axial translation alone. The stand H supplies the sockets for the top two slides at the same locations they would have in the continuation. These beams sit beyond the short dimensions of the intervening decks. Join them at their positive ends around the outside to the rear of the shuttle guides. Keep connections outside the negative withdrawal corridors. The plate tops, the beams, and the post and lip occupy disjoint areas except at the indicated contacts.

Starting with H and following each parity chain down, every slide is guided. Overlap is at least 18.5 until a bound is exceeded. The window bounds the top slide. Induction down the engaged recesses bounds each lower slide, so no first loss of a rail can precede escape of the head. All pieces have path-connected interiors.

For disassembly climb to z=b=40 (smaller last increments are fine). The hole slides off the post, and the lip is clear. Above the housing move A toward +X until B's tooth leaves through the open left edge, then remove both. Take the slides in descending index order, straight toward negative travel. A remaining upright is always on the far **positive** side, clear of the departing piece. A lower pin simply runs out through the open end. Loss of guidance of a lower slide at this point does not matter: it can stay still until its turn. All motions reverse. This also supplies a finite upper bound of order 1/δ + k.

## 5. What can and cannot be bounded this way

Replace the positive branch u² by any continuous nondecreasing function h with 0 < h(u) ≤ u for u>0 and h(0)=0. Leave the top gate linear. The same proof uses δ=h iterated k times at 1/2, with a constant extension after 1/2. For example h(u)=2^(−1/u) gives a tower of twos on taking reciprocals. More generally choose a strictly decreasing positive sequence starting at 1/2, tending to zero, and interpolate linearly from each value to its successor. This can outgrow any prescribed step-count sequence with a **single fixed profile for that sequence**. Such an infinite profile is outside any finite feature or manufacturing assumption. Even without it, the quadratic example uses fixed piecewise polynomial surfaces of degree at most two.

The key resource is shrinking clearance. At k=5 a unit of 10 mm leaves about 0.0023 nanometres of travel. These results concern exact regions. They give no way to manufacture an arbitrarily large example at a fixed tolerance. Nor do they prove an upper bound for exact polyhedra or a factorial construction with robust, discrete macroscopic strokes.

## 6. A check with explicit solids

Run `python -m puzzle.gate` after installing the requirements. [The model](puzzle/gate.py) specifies the connections and gaps of the housing, including the open corridor for the post. It checks a six-piece stack, first at rest, then with attempted wrong moves and finally along the disassembly route. Sweeps are continuous triangle prisms, with numerical boolean intersections. Identical repeated lifts are checked once in relative coordinates. The test approximates the parabola with chords through the required operating points. It checks fit and a feasible route for that size. The lower bound above uses the exact parabola at every size.

For this witness the climb is 40 units, so at k=2 the explicit path takes 640 pairs of lifts. The lower bound only counts the first unit and allows for possible tilt. No claim is made that the exhibited path is shortest.
