# How few stops can a square exponent use?

**Proposed exact construction.** The same two shapes for every size, including the stand. With N = k+2 pieces, the minimum is Θ(2^(k²)) single-piece moves. Before the first removal a shortest schedule uses **only two stops on the bottom plate and at most 2^k+2 stops on each of the other k plates**. It visits an asymptotic fraction one of their Cartesian product. This is a way to distribute the work over all the pieces.

For fixed travel, the smallest spacing in this construction is Θ(2^(−k)/k²). The construction trades finite geometric complexity for this spacing. The [printable sets](SELECTOR.md) implement the first three or four settings. The infinite family has a Lipschitz surface with infinitely many features.

The [offset-copy version](IDENTICAL.md#one-fixed-shape-for-the-unlimited-construction) gives the same count and spacing order with **one** fixed shape, including the stand.

## The counting question

Delete any loop between equal complete configurations. At a minimum of S steps, all S+1 step boundaries are distinct, including the two endpoints. With n moving pieces and Bᵢ distinct poses per piece at those times,

    S+1 ≤ B₁ B₂ ⋯ Bₙ.

Thus some piece must visit at least (S+1)^(1/n) poses. For S ≥ 2^(n²) that is at least 2^n. Between B different stops on a straight stroke of length L the smallest gap is at most L/(B−1). The two closest stops might be visited a long time apart. For general rigid motions there are up to six coordinates to pack. See [the pose bounds](BOUNDS.md#do-many-states-force-small-moves).

For the particular stack here n = k+1, and all but the last k+1 steps take place before the first removal. Already that prefix needs some plate with Ω(2^k) working positions, since k²/(k+1) = k−1 + 1/(k+1). The upper bound below reaches the same order. No one plate has to distinguish 2^(k²) positions.

## One fixed surface

Use the 245 mm [selector geometry](puzzle/selector.py) with exact rails. The plate has half length 58, transverse rail centres at ±117, half span 122.5 and pitch 8 mm. Use the solid deck, pointed follower and distance ceiling in [the relief construction](RELIEF.md#1-encode-all-the-interfaces-on-the-same-pair-of-faces). Only the layout of the channel centrelines changes.

Put the first four intervals Iⱼ = [Lⱼ,Hⱼ] at the 245 mm coordinates in [the setup table](SELECTOR.md#assembly). For each j ≥ 5 add

    Lⱼ = −26 + 8/(j−1),       Hⱼ = Lⱼ + 4/[j(j−1)].

These disjoint intervals fit in the gap between settings 2 and 3. Their only limit is −26. In the plane of two consecutive offsets u,v, draw a track in **Iⱼ × Iⱼ**. Use m = 2^j+1 horizontal runs from Lⱼ to Hⱼ at the bottom of the m equal sections of v. Connect them at alternating right and left ends. Continue the last right-hand stroke to infinity. Include the limit ray u = −26, v ≥ −26. The union is closed, and all finite tracks are separated from one another by positive gaps in u.

Reflect this set by (X,Y) = (−v,−u). On each identical plate carve a ceiling at height 3.35 minus the distance in the maximum norm to that set, capped at 2.85 mm of drop. An upright square pyramid reaching 3.35 from the deck below fits precisely when its tip follows the reflected set. This uses one thickness graph and no countable stack of loose parts. The full deck layer above the graph keeps the interior path-connected.

## Choosing the size and counting steps

With k+1 plates above one stand choose setting **j = k on every plate**. Start all offsets at Lₖ. The physical arrangement is part of the specified solved state. The bottom plate alone has local freedom. The other tracks cannot be reached without first leaving the deck. No offsets can leave the working range before the final top stroke, by the separated-component and guide argument in [RELIEF.md](RELIEF.md#2-why-it-has-to-use-all-the-different-tracks). Here offsets are at most 52 in magnitude, the guides overlap by at least 12 mm and the intervening deck clears the leg by at least 1.5 mm. The same proof of exact contact applies with these larger margins.

Write b = 2^k and m = b+1. A full trip of a plate requires a sequence of m alternating end positions of its predecessor. Hence it forces b complete lower traversals, even with simultaneous motion. Iterating gives b^k = 2^(k²) bottom traversals. Reaching the final section and continuing out frees the remaining plates to leave one at a time. Counting the first preparation and the later repeats separately gives the [exact one-piece recursion](CROSS.md#counting-steps-without-assuming-detents)

    R₁ = 1,        Rᵢ₊₁ = b Rᵢ + b + 1,
    F = R₁ + ⋯ + Rₖ₊₁,           S = F + k.

The first removal occurs on step F. There are exactly F configurations at step boundaries from home up to and including the last one before that step. They are all distinct. On this schedule the first plate uses just the two ends of Iₖ. Each other plate uses at most m+1 stations. There are at most 2(m+1)^k combinations of these values, counting even the impossible ones.

Solving the recurrence gives Rₖ₊₁ = b^k + (b+1)(b^k−1)/(b−1) ≥ 2b^k. Consequently

    1 ≥ F / [2(m+1)^k] ≥ (1+2/b)^(−k) → 1.

In particular S ∼ 2 · 2^(k²). The finite examples give the following checks, obtained by enumerating the working poses and independently searching all single-plate runs.

|k|F|2(m+1)^k|S|
|---:|---:|---:|---:|
|1|6|8|7|
|2|51|72|53|
|3|1,332|2,000|1,335|
|4|149,125|209,952|149,129|

### Counting all pieces

For the same ideal shape with k interfaces, choosing setting j = k+4 instead of k gives b = 2^(k+4). The same ratio argument yields S ∼ 2 · 2^((k+4)k) = 2^(N²−3) for N = k+2 pieces, hence Θ(2^(N²)). Each upper plate still has only O(2^k) working positions. The [one-shape adaptation](IDENTICAL.md#one-fixed-shape-for-the-unlimited-construction) has the same option. This shifts the choice of solved component. The physical files stop well before those finer settings.

## Spacing and sensitivity

At j = k ≥ 5, adjacent working stations of an upper plate are separated by

    Δ = 4 / [k(k−1)(2^k+1)] mm.

The bottom plate travels at least 4 · 2^(k²)/[k(k−1)] mm. This distance lower bound uses the whole stroke between prescribed ends. It does not depend on a ban on simultaneous moves.

A uniform inset of the moving pieces by ε ≤ c Δ/N² still leaves Θ(2^(k²)) single-piece steps, for a sufficiently small catalogue constant c. Use [the fitted-guide and tip estimates](RELIEF.md#3-how-sensitive-is-the-result) with the 58 mm half length and bootstrap at |u| ≤ 52.5. The overlap is at least 11 mm and the intervening deck reaches 110.5, inside the leg at 111.5. The distance in u to the next tail interval is 8/[k(k−1)] − 4/[k(k+1)], larger than Δ. The other gaps are larger or bounded below by a positive constant. The accumulated error C N² ε is less than Δ/10. The alternating midpoint crossings still force full trips between disjoint end neighbourhoods and the centred route still works. This gives a sufficient resolution of order 2^(−k)/k⁴. No numerical value of c is claimed.

The surface is outside the [finite semialgebraic bound](LENGTH.md). A horizontal line v = 0 hits all the separated tail rays. At every finite print setting we have ordinary flat-faced solids and eventually only exponential growth if we continue adding plates without changing the setting.

## Why the choice of solved state matters

Even with just two moving plates and the stand, the exact infinite catalogue permits choosing any finite setting j. The minimum then equals 2m+1 = 2^(j+1)+3 steps. This is unbounded at **three pieces** if the solved component is unrestricted. In this example the choice among infinitely many increasingly fine tracks encodes an unbounded parameter. The square-exponent family uses the explicit rule j = k. In the [nested version](RELIEF.md) the interfaces themselves progress through the scales instead.
