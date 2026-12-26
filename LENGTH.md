# How much precision can a long solution really use?

**Proposed sharpening for a fixed catalogue of semialgebraic solids.** In this class a small uniform inset of size ε gives an upper bound proportional to **1/ε**, with a factor exponential in the number of bodies. The exponent of 1/ε stays at one even if the fine positions are distributed among many pieces.

A semialgebraic solid is given by a finite Boolean combination of polynomial equalities and inequalities with real coefficients. This covers finite unions of cuboids, arbitrary polyhedra, balls, circular cylinders, cones, many algebraic cams the [exact squaring gate](THEORY.md) and the [straight and parabolic cams](ORDER.md). No semialgebraic claim is made for the logarithmic profile in [Two shuttles](STRIDE.md) or an exact helical thread. For less restricted shapes see the [elementary but weaker bound](CLEARANCE.md).

## Result

Fix a finite catalogue of bounded compact semialgebraic solids with nonempty interiors. Choose a marker at the centre of an interior ball on each type, and rescale once so each body lies in a radius-one ball about its marker. Let r > 0 be a common radius of the interior balls. Include the housing among the N pieces. At most one piece is required to stay fixed. Identical mobile copies can be interchanged for separation.

If there is any continuous disassembly, even with simultaneous moves, then there is one reaching pairwise marker distances at least 5 in the maximum coordinate norm, with **path length ≤ C^N**. Measure length in the combined Euclidean vector of marker coordinates and rotation matrix entries. C depends only on the catalogue. This length bound stops at finite separation. Arbitrarily distant parking can follow.

There are two step-count consequences, for 0 < ε ≤ 1.

* If the original path has clearance ε throughout, one can retain ε/2 clearance in a one-body-at-a-time disassembly of at most **C₁^N/ε** steps.
* If the original path allows contact, the same step estimate holds from the corresponding placement after a uniform inward offset of ε, under the [inset conditions](CLEARANCE.md#statement). One may keep the regular closed housing unchanged.

In particular, retaining 2^(αN²) single-piece steps under such an inset would require

    ε ≤ 2^(−αN² + O(N)).

In physical units replace ε by the inset divided by the fixed outer radius. A requirement of N! steps gives ε ≤ C₁^N/N!. The constants can be large. These are asymptotic statements, not numerical limits for any individual printer. This strengthens the counting intuition for tolerance. Two nearby poses need not be consecutive, and many poses alone would only force a geometric-mean loss of spacing.

## 1. Legal motion in one set of coarse position boxes

Use a world grid of **closed unit cubes**. For the moment assign a specific cube to each labelled marker. Keep only assignments containing a legal pose. Orientations are unrestricted. Fix the root pose if applicable. Relative to the root, put the root marker at the origin.

**Local claim.** All legal configurations in this assignment are covered by at most A^N compact sets. Any two points in one such set can be joined in it by a path of length at most A^N. The path is allowed to move many bodies. A is independent of the assignment and of ε. Here legal can mean no interior overlap, or pair distances at least ε.

First observe that only O(N) pairs matter. Ignore any pair whose two cubes have minimum distance greater than 3. In a single legal configuration of this assignment the markers of every remaining neighbour of a given body are within a fixed distance of its marker, by the cube diameters. Their radius-r interior balls are disjoint. Volume comparison bounds their number by a catalogue constant. This observation avoids one variable for every pair in a dense graph.

**An elementary special case.** For polyhedra translating in fixed orientations with a finite type and orientation list, consider the no-overlap condition. Decompose each solid into finitely many convex polytopes. Each opposing pair of polytopes forbids the interior of a fixed convex difference polytope in relative translation space. Its exterior, including its boundary, is a union of finitely many closed half spaces. Choose one such half space for each constraint. There are at most a constant to the power N choices, since only O(N) pairs matter. Intersect with the cubes to obtain convex sets. A straight segment suffices within each. This already proves the local claim for the inset application to translating polyhedra.

**General case with rotations.** Use three local marker coordinates inside the assigned cube and nine entries of an orientation matrix per body, imposing orthogonality and determinant one. Pair legality is closed. Interior overlap is open in the poses, and distance between compact solids is continuous. The predicate is semialgebraic, by quantifying a common interior point or a pair of points violating the distance bound. Include the gap as a parameter in [0,1] and require no interior overlap also at zero. Cube-index differences for relevant pairs range over a fixed finite set.

By the projection and finiteness theorems, each pair predicate on the closed bounded parameter domain is a finite union of systems of polynomial equations and weak inequalities. The number of alternatives, degrees and coefficients are bounded by catalogue constants, uniformly in ε. See [Real Algebraic Geometry, Theorems 2.3 and 2.4](https://wwwold.mathematik.tu-dortmund.de/~dplauman/notes/rag-ihp.pdf#page=7). Choose one alternative for each relevant pair. There are at most a constant to the power N choices. For each choice there are only O(N) constraints of bounded degree.

Replace each g ≥ 0 by g = z² with its own real variable z. Combine all equations into **one** equation by summing their squared residuals. The degree stays bounded. The number of coordinates is O(N). Each original variable is bounded and each auxiliary variable is bounded too, since each g evaluates on a fixed compact domain of constant dimension. The resulting algebraic set lies in a ball of radius O(√N).

Two published results now suffice.

1. [Milnor, *On the Betti Numbers of Real Varieties*, Theorem 2](https://www.math.uchicago.edu/~shmuel/QuantCourse%20/Milnor%2C%20betti%20numbers%20of%20real%20varieties.pdf#page=1) bounds the number of components by d(2d−1)^(m−1) for equations of degree at most d in m real variables.
2. [D'Acunto and Kurdyka, *Bounds for Gradient Trajectories and Geodesic Diameter of Real Algebraic Sets*](https://doi.org/10.1112/S0024609306018911) bound intrinsic diameter within a bounded connected component of a polynomial zero set. At fixed degree the bound grows at most exponentially in ambient dimension, times the enclosing radius. See also [Coste and Moussa, introduction](https://arxiv.org/pdf/1009.0452#page=1).

Project each connected component back to the pose coordinates. The projection preserves compactness and cannot increase path length. Any two projected points have lifts in that component, so the intrinsic bound applies, with an inessential factor if an infimum is used. Take these projected components over every alternative. This proves the claim without requiring a continuous choice of a polynomial certificate along a path.

## 2. Counting only connected arrangements

Use the compact-prefix argument in [Uniform clearance](CLEARANCE.md). Here it is applied to **simultaneous** motion, so it needs no slack. Normalize the root by a common rigid motion of the witness if the group has no fixed body. Stop at the first time any coordinate span of the n markers reaches 5(n−1). If it already exceeds that value, the prefix is empty.

Every configuration in the prefix can be converted to one with connected proximity graph. Join markers at maximum-norm distance at most 5. Take a component away from the root and translate it toward the root, stopping at the first new cross edge. During the translation all cross distances are at least 5. Internal motions are rigid translations. Repeat. All markers stay within the cube of radius 5(n−1) about the root, since the intended full translation would place the chosen marker at the root and its entire component within that cube. There are at most n−1 translations of length O(n) per moving marker. Their combined pose-space length is polynomial in n.

For the resulting arrangement, describe a rooted ordered spanning tree, the types, and the integer differences of cube indices on tree edges. Use a fixed cube at the root. The tree has a two-bit-per-vertex traversal description. Each difference is bounded and determines the exact cube index from the parent. There are at most B^n descriptions. For each, use the local claim in traversal order and append the index of a covering set containing the converted pose. Thus only exponentially many codes occur. Equal codes let us connect two original poses by bringing their groups together, following a short path in that covering set, and reversing the second grouping. Relabel equal copies in the remaining suffix. The root stays fixed. Length is at most exponential and every marker stays within 5(n−1)+1 of the root.

There is a small continuity issue worth making explicit. The grouping operation need not vary continuously with the input. Cover the original compact prefix by all the local sets from §1, initially keeping the labels and allowing **all** assignments within the bounded cube. This cover is finite, though its size is irrelevant. The sets are compact. Those meeting the path have a connected intersection graph when intersected with the path image, since otherwise two disjoint finite unions of closed sets would separate that image. Choose a finite chain of overlapping sets between the endpoints. Record one pose of the original path in each successive intersection, with the two endpoints added. Consecutive recorded poses have a short connector by §1.

Assign the grouped codes to these recorded poses. From each current pose, jump to the last occurrence of its code, retain the connector to the following pose, and repeat. Each code is used at most once for such a jump. Both the number of retained connectors and the length per connector are at most exponential. Their product is still exponential. No continuity of code selection was used.

## 3. Separation and conversion to turns

At the span threshold some coordinate gap is at least 5. Project the original witness suffix onto each side separately. Both subsets are solvable. As in [the empty-slab argument](CLEARANCE.md#4-cut-at-the-first-large-empty-slab), allow padding L₁ = 0 and Lₙ = 6n + 3Lₙ₋₁ around the initial marker box. The shortened prefix fits the 6n term. Translate the side without the root away across the gap by 2Lₙ₋₁. The child solutions then fit with a marker gap of at least 5. Such translations have at most exponential length. There are fewer than 2N nodes in the splitting tree. This proves the simultaneous length bound with or without a prescribed ε gap.

A path segment of pose-space length at most ε/8 moves any material point by at most ε/4. The translation and the matrix variation applied to a vector of length at most one each contribute at most ε/8. After insetting the solids if necessary, the simultaneous path has clearance at least ε. Subdivide by length, then execute each subpath one body at a time. Every intermediate pose is within ε/4 per body of the subpath's start. At least ε/2 clearance survives. There are at most N(1+8 C^N/ε) steps before distant parking, which absorbs into C₁^N/ε. Beyond separation, one step per mobile body suffices for arbitrary parking.

This argument bounds a **short simultaneous route** and the **one-body count after allowing a buffer**. An exact rigid puzzle may still require arbitrarily many switches in a very short stretch. The length bound does not preclude the exact squaring construction.
