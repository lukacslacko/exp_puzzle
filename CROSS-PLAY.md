# Can a tilted plate skip a turn?

With **two through six marked plates**, tilting cannot reduce the minimum number of steps in the rigid model. The [print designs](puzzle/cross.py) include 0.2 mm of guide allowance and 0.4 mm on each side of the pin. Start in the specified centred home position, hold the stand fixed, and allow arbitrary translations and rotations of one piece per step. The exact dimensions before STL rounding give the following minima.

|Moving plates|Three sections|Five sections|
|---:|---:|---:|
|2|7|11|
|3|21|53|
|4|51|223|
|5|113|905|
|6|239|3,635|

Small free motions exist in the gaps. This claim concerns full disassembly, with the reverse path giving assembly. The [reader](https://lukacslacko.github.io/exp_puzzle/#reader) shows ideal strokes between centred ticks. Off-centre states, flex, shrinkage, friction, wear and manufacturing error are outside that reader model. No physical print has been tested here.

## The reason a gate costs a step

There are two different positions to track. One is a plate's displacement along its nominal axis. It changes only when **that plate** moves. The other is where the lower pin sits in that plate's groove. Either piece can change it.

In the four-plate example below, a pin has to cross more than 4.97 mm of one gate. While staying inside that gate it can change this coordinate by less than 0.57 mm if the upper plate stays put. Thus some motion of the upper plate is necessary inside the gate. During that motion its lower neighbour must be at the requested end. The same comparison, with different numbers, works up and down these stacks.

![The middle crossing needs 4.97 mm of progress, while moving the lower pin alone can contribute at most 0.57 mm there](docs/img/cross-play.svg)

The diagram uses separate horizontal and vertical scales. The two comparison bars share the horizontal scale.

The rest gives a proof and a [rational arithmetic check](tests/cross_play.py). The constants in the checker are proposed bounds. Each is improved strictly from contact constraints, so a first departure is impossible. No external bound on the allowed rotation is assumed.

## Coordinates and first departure

Use mm. Let m be 3 or 5, a = 3m, l = a+9 and r = 6m+17. A plate has half length l, guide centres at ±r and overall half span r+5.5. In the nominal frame of plate i, X is its sliding direction, Y points along the next slide and Z points up. Its deck height is Hᵢ = 8i. The stand supplies the two lowest sockets. Every higher socket is on plate p = i−2 with both horizontal axes reversed. Use p = 0 for the stand.

Define uᵢ to be the actual X coordinate of the body point (0,0,−4) relative to the centre of its own deck, projected onto the original X axis through the stand centre. This may be a virtual point in a slot. Its nominal world position is (uᵢ,0,Hᵢ−4). Let Fᵢ map the plate in this nominal translated position to the actual one, Rᵢ its rotation and Vᵢ(q) = Fᵢ(q)−q. Thus Vᵢ has zero X component at this reference point. Use the identity for the stand. All maps act on world points and can be expressed in any of the nominal frames.

For the joint to p use

    D(q) = Fₚ⁻¹(Fᵢ(q)) − q,    U = Rₚᵀ Rᵢ
    Vᵢ(q) = Vₚ(q) + Rₚ D(q),    D(q+h) = D(q) + (U−I)h.

The origin for sampling this joint is o = (0,0,Hᵢ−19) at the height of the two male bottoms. Up to the first time uₙ = a, assume provisionally at each joint

    |uᵢ| ≤ Aᵢ,    ‖U−I‖₂ ≤ b,    |Uzy| ≤ 0.007,
    |Dx(o)| ≤ T,    |Dy(o)|, |Dz(o)| ≤ 0.5.

The arrays NORMAL and TOP in the checker specify Aᵢ, b and T, with A₀ = 0. All bounds hold strictly at home. The stand, bounded displacements and bounded joint errors keep every piece in a bounded region, so separation requires reaching the stopping event if these bounds hold.

## What the rails enforce

Write η = b²/2. The diagonal losses of U are at most η. For distinct indices the absolute sum of transposed entries is also at most η. Both statements follow from the rotation formula with unit axis w, since 1−cos θ ≤ η and 2|wᵢwⱼ| ≤ 1.

The male bottom has half width d = 3.2. Use its four corner lines y = ±r ± d at height Hᵢ−19. For a given rail y = s r, s = ±1, we can sample all x satisfying

    |x − uᵢ| ≤ l,    |x + uₚ + s r Uxy| ≤ l − M,
    M = T + d b + (l+Aᵢ)η + 0.002.

Take u₀ = 0. This keeps the transformed corners inside the socket's axial limits. Both intervals contain [−S,S], where S = min(l−Aᵢ, l−Aₚ−M−r b) > 0. On at least one rail the intersection has length at least

    W = 2l − max(2M, Aᵢ+Aₚ+M).

Indeed the two possible separations of interval centres are |uᵢ+uₚ ± r Uxy|. The smaller is at most max(Aᵢ+Aₚ, rb) = Aᵢ+Aₚ.

At each sampled x put B = Dy(x,s r,Hᵢ−19) and C = Dz(x,s r,Hᵢ−19). At x = 0 all corner probes are within the rail housing. The 0.6 mm engravings leave at least 4.9 mm of half width there, with 1.7 mm beyond a nominal bottom corner. The strip extends at least 3 mm above and below the bottom level. The provisional errors at x = 0 are smaller than these distances. Taking limits from the male interior requires its corners to lie in the socket, including its boundary.

The socket floor is 0.2 below the nominal bottom. Its half width at height z relative to that bottom is d+β−αz, with f = 0.2, α = 15/32 and β = f(1−α). The two outer corners therefore give

    C ≥ −f + d |Uzy|,
    |B + α d Uzy| + α C ≤ β + d(1−Uyy).

In particular |B| ≤ Y = f+dη and −f ≤ C ≤ Z = (β+dη)/α. These stronger bounds keep both corners strictly inside the housing envelope. By continuity in x the same reasoning extends from zero to every point of the sampled interval. This argument uses the solid strip behind the engravings. Nothing is inferred about the rail from a point outside its length.

Across the two rails at x = 0 this yields |Uzy| ≤ γ = (Z+f)/(2r+d). Averaging gives |Dy(o)| ≤ Y and |Dz(o)| ≤ Z. Along the longer sample interval, (B,C) lies in a triangle of base 2Y and height Z+f, with apex over the base midpoint. Its horizontal shift −αd Uzy is constant. Differencing the endpoints gives

    |Uyx| ≤ s = 2Y/W,    |Uzx| ≤ t = (Z+f)/W,
    Uyx² + Uzx² ≤ max(4Y², Y²+(Z+f)²) / W².

The squared sine of the angle is the sum of the squares of the three independent entries of (U−Uᵀ)/2. Replacing the entries by Uyx, Uzx, Uzy costs at most η/2 each in absolute value. The checker bounds the squared sine strictly below b²(1−b²/4). Since it also equals h²(1−h²/4) for h = ‖U−I‖₂ ≤ b < 1, this improves the rotation bound.

## Carrying errors through the stack

Use the following entrywise absolute majorant for U. Multiply it on the left by the parent rotation majorant to get Pᵢ, a majorant for Rᵢ. Reversing the horizontal axes changes only signs. Let cᵢ be the sum of b along this chain of joints and δᵢ = (cᵢ)²/2. Telescoping the product of rotations bounds ‖Rᵢ−I‖₂ by cᵢ, and hence diagonal losses by δᵢ.

    1        s+η      t+η
    s        1        γ+η
    t        γ        1

For Dx(o) use the X component of Vᵢ = Vₚ + Rₚ D. Relative to the X references of child and parent, o differs in height by −15 and +1 respectively. The parent of a bottom joint is fixed. Hence

    (1−δₚ) |Dx(o)| ≤ Aᵢ δᵢ + 15 Pᵢ[x,z] + Aₚ δₚ + Pₚ[x,z]
                       + Y Pₚ[x,y] + Z Pₚ[x,z].

This is strictly below (1−δₚ) T in each case.

Now bound Vᵢ(q) for points with |x| ≤ X, |y| ≤ L < r and |x−uᵢ| ≤ J. For each ancestor joint j including i, let h be the absolute height difference from that joint's test origin and e = max(0,X−S). In particular, at height Hᵢ+4 the difference is **23+8(i−j)**. The three components of Dⱼ(q) are bounded by

    T + η X + (s+η)L + (t+η)h
    Y + s e + η(L+h) + min(max(0,h−αr)γ, ηr + max(0,h−2αr)γ)
    Z + t e + η h.

For Z interpolate between the rails at x clipped into [−S,S], then extend with the X and Z derivatives. For the second row, let g = |Uzy|. On the higher of the two rails C ≥ −f+(d+2r)g. The flank inequality gives |B| ≤ Y−2αrg there and |B| ≤ Y on the other rail. At y = 0 averaging gives ≤ Y−αrg. Coming from just the higher rail gives the second bound Y+ηr−2αrg. Extending by the height costs at most (g+η)h, so using g ≤ γ gives the displayed minimum.

Multiply each such vector by the majorant of its parent rotation and sum over the chain. For X we use the plate's own reference instead, giving δᵢ J + Pᵢ[x,y] L + Pᵢ[x,z] |z−Hᵢ+4|. The function `displacement` implements these bounds.

## Keeping the pin inside its slot

At interface i use a square section of the lower pin at local height 4, half side 1.6. For a nominal sample q, the error of its coordinates as seen by the upper plate is exactly

    Rᵢ₊₁ᵀ (Vᵢ(q) − Vᵢ₊₁(q)).

The nominal axes are a quarter turn apart, so the lower horizontal bounds swap places when used in the upper frame. In `error` we use both the whole square and its centre. For a square of half side d′ the arguments (X,L,height relative to deck,J) are

    lower     (Aᵢ+d′, d′, 4, d′)
    upper     (d′, Aᵢ+d′, −4, Aᵢ₊₁+d′).

For the whole square the checked height error is less than 3.5. The samples are therefore strictly between the bottom and top surfaces of the upper deck wherever there is solid web. They are transversely inside the central web and cannot reach the open end at local X = −l. For the top, use uₙ ≤ a toward that end. The opposite end is closed. By continuity from home no sample can reach X = +l through the wall beyond a+2. Consequently the entire projected square stays in the slot footprint.

Write (−v′,−u′) for its actual centre in upper coordinates. Let xᵢ, yᵢ be the checked centre errors, so |v′−uᵢ₊₁| ≤ xᵢ and |u′−uᵢ| ≤ yᵢ. Put τ = cᵢ+cᵢ₊₁. The projected section contains an axis-aligned square about its centre of half side

    h₀ = 1.6 (1−(τ)²/2) / (1+τ).

After absorbing the nominal quarter turn, the planar projection is the horizontal block of a rotation within τ of identity. Its determinant is the vertical diagonal entry, at least 1−(τ)²/2. Each row sum in absolute value of the adjugate is at most 1+τ. Applying the inverse to the smaller square proves inclusion.

Define εᵢ = 2−h₀, Kᵢ = xᵢ+εᵢ and Bᵢ = yᵢ+εᵢ. The overall slot limits now give |uᵢ| ≤ a+Bᵢ for i < n and uₙ ≥ −a−Kₙ₋₁. The checker verifies strict improvements on all provisional limits. This completes the first-departure argument.

## Charging gates to the right piece

Let λⱼ = −a+6j and Bₙ = 0. For v′ in the open interval

    λⱼ + εᵢ < v′ < λⱼ₊₁ − εᵢ

the inscribed square intersects the strip between two long slot runs. There the only available passage is the short gate. More precisely, the two edges at u′±h₀ each have a point strictly inside the strip, so both must fit its width. This forces |u′−a| ≤ εᵢ for even j or |u′+a| ≤ εᵢ for odd j. Call the resulting conditions on uᵢ **high** (uᵢ ≥ a−Bᵢ) and **low** (uᵢ ≤ −a+Bᵢ). They are disjoint.

If plate i+1 stays fixed in such a gate, how much can v′ change? Denote the lower pin centre's world displacement bounds by Lx, Ly, Lz relative to its nominal translated position, and temporarily write R = Rᵢ₊₁. In the upper nominal axes the centre can change by at most 2Ly in world X and 2Lz in world Z, since the lower nominal slide is parallel to world Y in these axes. Its change in local Y is at most 2εᵢ. Eliminate the unknown local height change from the X and Z rows of R. The two remaining coefficients are the minors Ryy and −Ryx. Hence

    |Δv′| ≤ 2Gᵢ,    Gᵢ = (Ly + Pᵢ₊₁[x,z] Lz + Pᵢ₊₁[y,x] εᵢ) / (1−δᵢ₊₁).

Two strict comparisons suffice.

* **Gᵢ + εᵢ < 3.** Each full crossing of the open gate interval has width 6−2εᵢ > 2Gᵢ. Some motion of plate i+1 must occur in it. Choose an instant interior to such a one-piece step. The lower plate is at the required end then.
* **Kᵢ + Bᵢ₊₁ < 6.** In any low-to-high traversal by plate i+1, v′ starts strictly before λ₁−εᵢ and finishes strictly past λₘ₋₁+εᵢ. The reverse holds for a return. Thus every middle gate is crossed in full and the two outside gates are visited. An ascent beginning at nominal home crosses the first gate in full too.

For clarity, pick the gate visits in order, using last departure from one edge before first arrival at the opposite edge for a full crossing. Between visits to successive gates the lower plate changes ends, so the selected moves in the middle gates are distinct. The first and last outside visits may be partial on a return. They still cost one upper move apiece, as follows.

Between the first two visits there is an instant with uᵢ = 0 and v′ within εᵢ of their common station. Indeed take the interval from the last time at the first chosen v′ value to the first time at the next. Between those values uᵢ cannot be zero in either open gate. At that instant uᵢ₊₁ is within Kᵢ of the common station. The second strict comparison separates this from the starting end. Thus the upper plate must move before that instant. It cannot be the same step as the chosen middle-gate step, since the lower plate is zero at the intervening instant and high or low during that step. The argument at the last two visits is identical in reverse. There is at least one middle gate.

Consequently each traversal of plate k costs m moves of that plate and m−1 disjoint end-to-end traversals of the prefix ending at k−1. No lower step is charged to two of these traversals, since the chosen interior upper moves separate them. For a first ascent from nominal home there is also a first ascent of the prefix, separated by the first full gate's upper move. For k = 1 an end change costs at least one move. This proves [the same recurrence](CROSS.md#counting-steps-without-assuming-detents) up to the top's first arrival at a. All n−1 other pieces still need a move to escape. The centred path attains the bound with the given clearances.

## Short-return plates

The [short variant](SHORT.md) shares the same rails, pins, pitch and outer limits. The odd gates now request −a+3 rather than −a. A sample in such a gate gives |uᵢ+a−3| ≤ Bᵢ. Thus the low condition is now uᵢ ≤ −a+3+Bᵢ. The checker also verifies Bᵢ < a−3. The two projected positions compared within a single gate still differ along the second axis by at most 2εᵢ. For i+1 below the top, the reach comparison becomes Kᵢ+Bᵢ₊₁ < 3, since that plate can turn around 3 mm closer to station 1. For the top keep 6. This certifies the same minimum counts for two to four plates with the short grooves. The assertion about exactly two choices at a turn concerns exact fits.

## Which plates can actually slide from a centred stop?

Here is a local result with **no stack height limit** for either groove. Start at any legal exact tick configuration, including the half tick of the short return. The parts have the designed play, but start centred and unrotated. Hold the stand and every other plate fixed. Measure the chosen plate's axial motion at its centre reference, 4 mm below its deck.

* A plate that can start an ideal slide can move at least 3 mm in that direction. The nominal centred path does this.
* A plate blocked in both directions can move its reference **at most 1.15 mm** axially, even if tilted. The two ends can disagree due to yaw. For the original tick over the stand, average its top-edge displacements at the two opposite ends, taking signs along the same physical axis. The magnitude of that mean stays **below 1.28 mm** for a blocked plate.

So from a centred turn, counting slides that reach 1.5 mm gives precisely the ideal choices. For the [short return](SHORT.md) this means exactly the previous and next plates. This test concerns one attempted move with all neighbours held centred. It does not assume a real stack automatically recentres after a sequence of moves.

### One moving guide

Stop the analysis if the magnitude of the axial displacement reaches 1.5 mm. Use the same guide argument above with a stationary parent. Set A = a+1.5 for the moving plate, Aₚ = a, b = 0.04 and T = 0.6. For both spans we can take M = 0.8, S = 6.3 and W = 15.7. Valid upper bounds are

    η = 0.0008,    Y = 0.203,    Z = 0.233,
    s = 0.026,     t = 0.0276,  γ = 0.006.

These constants strictly improve the assumed bounds, including T. The displacement calculation now has just one term. For the moving plate as the lower one, use X = A+1.6, L = 1.6, J = 1.6 and h = 23. As the upper one, use X = 1.6, L = a+1.6, J = A+1.6 and h = 15, then apply the inverse rotation bound. Either way each coordinate error on the pin section is below **0.68 mm**. The whole section remains inside the deck envelope. The inscribed square has half side at least 1.53 mm.

### A 3 mm grid separates blocked directions

The projection of the pin centre must be within 2−1.53 = 0.47 mm, in maximum coordinate distance, of the exact track. To see this, first take centres within 0.47 of a long run's axial coordinate. The line through the centre parallel to that run has only its own allowed span plus the 2 mm at each end. The two opposite points of the inscribed square along this line give the claimed bound. Elsewhere the square reaches the strip between the runs, forcing the short gate as above. At the last gate the track continues as an open ray.

Consequently the nominal pair coordinates stay within 0.68+0.47 = 1.15 mm of the exact track on **each** adjacent interface. If a direction is blocked, some adjacent track has no segment leaving the starting point in that direction. This follows from the straight guides and the pair constraints. All segment ends are on a 3 mm grid, extending the last gate as a ray. For travel of magnitude d ≤ 1.5 in that direction the maximum-coordinate distance to the track is exactly d. The starting point gives the upper bound and any other line or endpoint is at least 3−d away unless it already contains the starting point. Thus a blocked plate cannot reach the first 1.5 mm event. The 1.15 mm bound holds throughout.

Finally, averaging corresponding top-edge marks at opposite ends cancels the Y term of the rotation. Their local X coordinate has magnitude at most a. The remaining error from the reference is bounded by aη+4(t+η). Even at a = 15 this keeps the mean displacement below 1.28 mm. Run [the local arithmetic check](tests/single_slide.py) with `python tests/single_slide.py`.

## Reproduce

Run `python tests/cross_play.py` from the repository root. The columns are minima over the interfaces of 3.5 minus the full-section height error, 3−εᵢ−Gᵢ and 6−Kᵢ−Bᵢ₊₁, in mm. They are slacks in separate proof inequalities. They cannot be used as extra printable clearance. The smallest values for six plates and five sections are 0.2916, 0.3526 and 0.3568 mm, rounded. The minimum step count for taller stacks with play remains open. The local result above only tests one plate at a time from a centred stop.
