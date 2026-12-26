# Uniform clearance gives an exponential upper bound

**Proposed result.** With a fixed catalogue, unlimited empty space does not by itself buy more than exponential complexity if a solution has a fixed positive clearance. The argument allows rotations, disconnected groups and rearrangement of many pieces at once in the original solution. No claim of historical priority is intended.

An important version for puzzles that start in exact contact follows immediately. **Any puzzle solvable at nominal size admits a singly exponential one-piece solution after a uniform positive inset of its pieces**, for fixed size, inset and number of types. This does not bound the step count at nominal size.

For a fixed catalogue described by polynomial equalities and inequalities, [the path-length refinement](LENGTH.md) improves the dependence on 1/ε from a power growing with N to the first power. The argument here allows arbitrary compact shapes.

## Statement

Take N bounded compact rigid bodies of at most K types, each inside a ball of radius R about a chosen reference point. At most one body is fixed. Other copies of the same type can be interchanged in the goal. The goal is full separation in otherwise empty three-dimensional space. Let 0 < ε ≤ R.

Suppose a continuous motion from the specified start to arbitrarily far separation maintains **Euclidean distance at least ε between every pair of solids at every time**, including the initial state. It may move any number of bodies at a time. Then a disassembly exists moving just one body per step, with clearance at least ε/2, in at most

    O(N⁴) (C K)^N (R/ε)^(6N+1)

steps for an absolute constant C. This deliberately loose estimate has no workspace parameter. In particular it is exponential in N at fixed K and R/ε. It applies even to different catalogues at different sizes if these bounds are uniform.

**Inset corollary.** Start instead with a solvable interlocking puzzle allowing boundary contacts. For each original solid P use a smaller solid contained in

    { x : the closed ball of radius ε about x lies inside P }.

Use the same placement coordinates and choose the replacement consistently by type. The original motion gives the replacements at least 2ε clearance because the open balls about two replacement points lie in disjoint interiors. The theorem applies. If a regular closed housing is kept full size, just the moving bodies need an inset and the clearance is still at least ε. For the replacements themselves to qualify as puzzle pieces choose ones with connected nonempty interiors. An offset may destroy thin features. The statement concerns the cost from the corresponding placement, which can gain extra local freedom when material is removed.

For example, to retain a lower bound 2^(αN²) even after such an inset, with K fixed and α > 0, the estimate forces

    log₂(R/ε) ≥ (α/6) N − O(1).

A nominal printer tolerance does not imply the theorem's clearance hypothesis. Manufacturing errors can add material, and even a loose object can be touching a wall. The corollary tests robustness against a specific uniform loss of material. It also explains why a proof of superexponential cost for a whole fixed-width tolerance band would need to avoid this case.

## The proof in four operations

### 1. Take small turns

Choose a root, the fixed piece if there is one. When all are movable we can still fix a chosen root by applying the inverse of its motion to the entire simultaneous witness. Only relative distances matter. Do this before constructing a one-piece path. It also works separately on a subset when the other pieces have been deleted.

If each point of every solid travels at most ε/4 from its initial position during a short stretch of a motion, execute the individual motions on that stretch one at a time. The distance between two pieces can decrease from its initial value by at most ε/2. Uniform continuity gives a finite subdivision of any compact time interval with this property. The number of intervals might be enormous. The counting argument below removes that dependence.

The same observation lets us translate a group rigidly along a segment of length L, provided the intended simultaneous translation has clearance ε. Subdivide the translation into lengths at most ε/4. Move each group member in turn by that vector, then repeat. This costs at most N⌈4L/ε⌉ steps. Each subdivision ends at an exact group translate, so errors never accumulate.

### 2. Bring nearby groups together for counting

Use the maximum coordinate norm for reference points. Set D = 5R. Join two points when their distance in this norm is at most D. Centres farther apart than D guarantee ample clearance. Call a configuration compact here if its span in each coordinate is at most D(N−1).

Given any compact ε-clear configuration, keep the root still. If the graph is disconnected, choose a component not containing the root and a point p in it. Aim to translate this whole component so p would reach the root point. **Stop the first time any cross-component distance reaches D.** There is such a time by continuity. Until then all outside bodies are safely distant. Inside the component the simultaneous translation preserves every clearance. Implement the translation by operation 1. The endpoint again has clearance ε and at least two components have joined.

The translation lengths remain bounded. Initially every centre is in the cube of radius D(N−1) about the root. At the hypothetical full translation the chosen component would lie in this cube too, by following its paths of edges of length at most D from p. Convexity keeps every intermediate centre inside the cube. This argument repeats after every merge. The motion costs O(N³ R/ε) steps in total. The resulting connected configuration can also be taken back to the original one by reversing the moves.

This is a way to compare two switch states. The original solution need never actually bring its groups together.

### 3. Count connected descriptions and skip loops

Bin positions on a single grid relative to the root, of mesh ε/32, and orientations finely enough for the following property. Two poses of one type in the same bins can be interpolated with every point moving less than ε/4 from its start. The grid contributes less than ε/8. For rotations, use three Euler angles covering all orientations and subdivide each angle into intervals of length at most ε/(32R). Interpolate the three chosen representatives. The three angular contributions to point displacement sum to at most 3ε/32. A continuous global choice of angles is unnecessary. There are O((R/ε)³) orientation bins.

Encode a compacted configuration by a rooted ordered spanning tree. Record the tree by its depth-first down and up bits, each type and orientation bin, and each child's **integer grid-index difference** from its parent. There are at most 4^N tree words and O((R/ε)³) choices of difference per edge, because all edges have length at most D. Integer indices reconstruct exactly by addition down the tree. Rounding independent relative displacements instead would accumulate error. Thus the number of codes is at most

    M = (C₀ K (R/ε)⁶)^N.

Equal codes match the root and give a matching between copies of each type. Connect the two compacted configurations by moving matched pieces in turn between their nearby poses. Operation 1 gives clearance at least ε/2. Then reverse the second compaction, relabelling identical copies throughout the suffix. This connects the original two configurations at O(N³ R/ε) cost.

Consider any stretch of the simultaneous witness consisting of compact configurations. Subdivide as in operation 1. Assign each endpoint a code by operation 2. From the current endpoint jump to the **last** endpoint with that code, then perform the following short interval in at most N steps. Repeat until the end. Each chosen code is used once, so the cost is O(M N³ R/ε). Every centre stays within the cube of radius D(N−1) about the fixed root. The sampled configurations at the start of each jump still have their full ε buffer.

### 4. Cut at the first large empty slab

For an induction on n ≤ N, require only pairwise centre distances of at least D in the maximum norm as the intermediate separation goal. Track how far centres might stray outside the initial axis-aligned bounding box of the centres. A sufficient padding on each side is

    L₁ = 0,     Lₙ = D n + 3Lₙ₋₁.

For a group of n > 1, use the compact threshold D(n−1). If the start is compact, follow the simultaneous witness to the first instant some coordinate span reaches this threshold. Such an instant exists by far separation. Shorten this prefix by operations 1–3. If the start is already at or above the threshold, the prefix is empty.

Sort the n coordinates along the long axis. One gap is at least D by averaging. This splits the group into two nonempty subsets separated by a slab. Deleting the other subset from the witness suffix proves that **each subset alone** is solvable with the full ε buffer. The projected suffix is needed only for existence.

Translate the subset without the fixed root away along the gap axis by 2Lₙ₋₁, using small turns. The two subsets can now follow their respective inductive solutions one after the other. The padded boxes still have a gap of at least D throughout. Each subset ends internally separated, and the gap gives the cross separations. The prefix uses padding at most Dn. Translation and both child paths together add at most 3Lₙ₋₁, as claimed. For a singleton no action is needed.

This recursion has at most 2N−1 nodes. Its padding is O(R 3^N). The extra translation cost per split is O(N 3^N R/ε), absorbed by increasing C in the stated bound. Each compact prefix satisfies the estimate from operation 3. At the end, balls of radius 2R+ε/2 about stationary centres have disjoint interiors. A moving centre can pass through their connected exterior to a distant parking spot, avoiding every other body with clearance ε/2. Pick the spots widely separated from all old and new centres. At most N further steps suffice.

## Scope

The proof uses empty ambient space, a separation goal, a finite type alphabet and a uniform clearance witness. It gives no claim about arbitrary labelled destinations, external obstacles that are not counted as pieces, or exact-contact routes with no admissible buffer. The [fixed-shape shuttles](STRIDE.md) exploit precisely that last distinction. The [open frames](SCALE.md) pay for a fixed station pitch with exponentially increasing R.
