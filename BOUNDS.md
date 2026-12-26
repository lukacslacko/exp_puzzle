# Which resource is growing?

There are two distinct quantifiers. With a fixed number of types **per size**, a case with ever finer detail costs only one type. With a **fixed catalogue**, even the case must come from the same finite list at every size. The [open frames](SCALE.md) illustrate the first convention. Each of the original five print packs and the squaring gate uses the second. Count the case in N.

## Do many states force small moves?

[Selectable grooves](POSITIONS.md) give an explicit near-saturating example. The minimum grows like 2^(k²), while each of the k+1 moving pieces has at most 2^k+2 working stops in the exhibited optimal path.

Take a shortest solution of S steps in a fixed frame. Sample only the S+1 step boundaries. If any two complete poses coincide the intervening loop can be deleted. Temporarily label the n moving pieces. If piece i visits Bᵢ different poses at those samples, then

    S + 1 ≤ B₁ B₂ … Bₙ,     max Bᵢ ≥ (S+1)^(1/n).

For S ≥ 2^(n²) at least one piece takes over 2^n distinct poses. This is a geometric mean bound. The work need not be shared equally. Counting every instant along a path would tell us nothing since even a single slide visits a continuum. If the box itself can move use a common world frame and count all mobile bodies. Alternatively record relative configurations up to global rigid motion, which allows the same loop deletion.

A slider with B positions on a fixed straight stroke of length L has two at distance at most L/(B−1). Those two visits need not be consecutive. For a general rigid body in bounded space there are up to six continuous pose coordinates. A finite collection of bounded rotation charts and a translation grid give O(ε^−6) bins of pose diameter O(ε), so the analogous guarantee is only O(B^−1/6) in a fixed metric. One can use finitely many unit quaternion patches by selecting a component of absolute value at least 1/2, fixing its sign and gridding the other three. Recovering that component is Lipschitz on the patch.

This does **not** show that each increment is tiny or even that any one step has tiny net motion. It shows that the same piece must revisit two nearby poses if its available space stays bounded. Keeping a fixed spacing on an exponentially long guide is a direct escape, paid for in material and size. See [the four open frames](SCALE.md). A uniform ability to splice nearby **complete configurations** is a stronger hypothesis, considered below.

## No size-only maximum over different catalogues

The crossed plates accept any fixed odd number m of sections. With just two moving plates plus their stand, the exact count is **2m+1**. Thus even three pieces have no maximum over unrestricted choices of geometry. This by itself says nothing about growth for a single catalogue. The [squaring gate](THEORY.md) addresses that stronger problem.

## A singly exponential upper bound with a grid and a bounded workspace

Here is a restricted result with a useful feature. The *step endpoints* need not be postulated to be on the grid.

Assume fixed orientations, a fixed box and a finite catalogue of unions of axis-parallel unit grid cubes. Start at integer translations. Allow continuous translations of one piece at a time, on arbitrary curved paths. Suppose there is a disassembly in which, at switches, the still-active pieces use a workspace with at most C N possible integer anchor cells, allowing one cell of padding for rounding. A piece sent to infinity is parked out of play. A sufficient condition is an axis-aligned working box with padded volume O(N) and one-way final removals. Motion *during* a step need not be confined to that workspace.

**Rounding lemma.** Any finite such path can be replaced, without adding steps, by one with integer poses at switches. Take a final state so widely separated that rounding by less than one unit per coordinate preserves free separation. Among all coordinates of piece translations at all switches (including both ends), let r < 1 be the largest fractional part. Construct a continuous nondecreasing function F on [0,1] equal to 0 up to r and linear from (r,0) to (1,1). Extend it by F(t+j)=F(t)+j for integers j. Apply F to each scalar *translation*, leaving each rigid shape unchanged.

A pair of unit cubes with disjoint interiors has a separating coordinate with origin difference at least 1, in one order. The order and inequality survive F by monotonicity and integer equivariance. The separating coordinate can be different at each instant. The new path is continuous, keeps stationary pieces stationary, fixes the solved pose, and rounds every switch down. This also applies to fixed integer cuboids. It would be insufficient simply to floor an entire continuous path, because flooring introduces jumps.

**Count the states.** Choose an occupied anchor cube once per type. A cell can be empty or contain the anchor of one of K types, giving at most (K+1)^(C N) states. If several allowed fixed orientations are used, include the orientation in the type. Identical copies are interchangeable: in disassembly the separated endpoint is free, so a repeated state up to relabelling allows deletion of the loop and relabelling of its suffix. Removed copies can be parked arbitrarily far away, since the finite active trajectories are bounded. Hence some shortest path has at most exponentially many steps. Counting labelled permutations here would introduce a spurious factorial.

A second sufficient condition replaces the fixed workspace by a connected cluster at every switch. If each pair of neighbouring anchors in a connected spanning graph lies within a constant range R, rounding increases R by only a constant. Root at the box, encode a depth-first tour of a spanning tree by at most 2N bounded integer offsets, and record a type at each first visit. This uses O(N) bits even if the cluster is long and thin. More generally the same proof works with **total** Manhattan length O(N) of a connecting tree: encode unit directions and mark visits. This is a sufficient condition on one route. It has not been proved here that every puzzle has such a route.

## Uniform clearance in unlimited space

[A stronger argument](CLEARANCE.md) gives an exponential bound for a fixed catalogue whenever some simultaneous solution maintains a fixed positive distance between bodies. It allows rotation and removes the workspace and connected-cluster hypotheses. It also applies to the cost after a uniform inward offset of the moving pieces, by following the original solution with the smaller solids.

## A version for rotation and uniform tolerance

Inside a padded O(N)-cell workspace, suppose there is a common resolution such that two legal switch states falling in the same position and orientation bins, modulo permutations of equal pieces, can be connected in at most P(N) one-piece steps. Assume O(1) orientation bins per anchor and a bounded number of anchors per cell, as for fixed bounded solids with positive inradius. There are at most c^N bin patterns. Jump from the first to the last occurrence of each successive pattern, then keep the step to the next pattern. This gives at most (P(N)+1)c^N steps. The jump only needs to exist between poses on the given path.

A uniform positive clearance on the portion under discussion suffices for P(N)=N. Take bins so small that straight interpolation of translations and shortest small rotations move every point by less than one third of the clearance. Move one piece at a time. This hypothesis typically **fails** at a precise solved contact. One can count separately any known short entry and exit paths. A nominal printer tolerance alone is no proof of the hypothesis.

Neither counting argument rules out the exact construction. Its successive shuttles may occupy the same coarse bins billions of times while it is impossible to jump between those visits in a bounded number of steps. Path connectivity by simultaneous motion does not imply a small number of one-piece steps.

## Endpoints far away

For any finite collection of bounded pieces, enclose each in a ball of radius R about a chosen reference point. At separations greater than 4R a moving centre can avoid all stationary centres by 2R: the interiors of the forbidden balls are disjoint, and the exterior is path connected. Move each piece to a distinct temporary point very far from both layouts, then to its final distant pose. This connects any two sufficiently separated layouts in at most 2N single-piece moves, with free rotations. Keep the box fixed by aligning the two box poses first. Therefore choosing the *best* far layout changes the answer by at most an additive linear term under this convention. The exact counts for the explicit designs use the best layout, obtained by reversing their disassemblies.
