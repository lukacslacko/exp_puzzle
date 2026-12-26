# One plate with progressively finer tracks

A 113 mm version uses the 3- and 9-section grooves. A 245 mm version adds the 33-section groove. Pick one version. All the moving pieces in it are identical. In the solved pose a pin reads a different track at each level. The [infinite construction](RELIEF.md) keeps exactly two shapes across all sizes by using a pointed follower and a continuous surface with infinitely many features.

![Underside of the large version with three tracks side by side](docs/img/bands-track.png)

## Two printable prefixes

|Span|Plate copies|Including stand|Ideal minimum|Estimated PLA|Estimated time|
|---:|---:|---:|---:|---:|---:|
|113 mm|2|3|7|73 g|3 h 30|
|113 mm|3|4|57|98 g|4 h 51|
|245 mm|2|3|7|243 g|11 h 29|
|245 mm|3|4|57|337 g|16 h 24|
|245 mm|4|5|1,659|431 g|21 h 18|

Start with the 113 mm set. The large version has a 1.5 mm thick pin in one direction, 1 mm webs between channels and long spans. The two sets have different stands and plates. Each uses the indicated number of identical plates and one corresponding stand. The STL orientation is the intended print orientation. Use a brim on the upright plate and check local support below the pin and inside the tracks. Centre both large parts manually on a 256 mm bed, checking the brim. Clear all guide flanks and the underside slots before assembly.

Times and material are offline Bambu Studio estimates with an A1, 0.4 mm nozzle, 0.16 mm layers, 4 mm brim, supports enabled and 15% infill. There is 0.20 mm of added rail allowance and 0.25 mm per channel side. No physical print has been tested. Warping, fragile ribs, friction, angular play and jumping tracks need checking. The exact proof below uses the version with no play.

## Setup

Number the plates from the stand upwards. The pin faces up. The channels open at the back. The exit direction runs along the rails, from that open end toward the closed end. The first plate uses the low stand rails. Turn each following plate 90° counterclockwise as seen from above. Its feet straddle the preceding plate. Each plate's centre moves along its own exit axis. In the lists, zero millimetres is the centre of the stand. A negative coordinate is behind centre along that axis.

|Plate|113 mm home → far|245 mm home → far|Pin below follows|
|---:|---:|---:|---|
|1|−18 → −6|−40 → −28|Free slide|
|2|0 → 12|−22 → −10|3 sections|
|3|−18 → 18|−4 → 32|9 sections|
|4|—|−49.5 → 49.5|33 sections|

1. Choose one column. Feed the plates in from their exit sides, channel mouth first, starting at the bottom. Bring each one to its own far coordinate. Some far coordinates are negative.
2. The pin of plate 1 must enter the **shortest** groove of plate 2. That of plate 2 goes into the **middle** groove of plate 3 on the large version, or the remaining groove on the small version. The pin of plate 3 uses the finest groove of plate 4. Each pin stays in its groove until removal.
3. The last insertion continues straight to the penultimate station. Follow the assembly list to bring all plates home. The disassembly list runs in reverse. Each stop is measured from the centre of the stand along that plate's axis. Use the other hand to support the assembly, without moving a second plate. Never force a blocked part.

## Why the product has a square exponent

Let k count pin interfaces. There are k+1 moving plates, hence N = k+2 pieces. Interface i, starting at 1, has

    bᵢ = 2^(2i−1) changes of end,      mᵢ = bᵢ + 1 sections.

That gives 2, 8, 32, 128, … complete lower trips per repeat. In the three-track model the work multiplies to 2 × 8 × 32 = 512 bottom strokes within just one repeat of the top. In general the product is 2^(1+3+…+(2k−1)) = **2^(k²)**.

Let Iᵢ = [Lᵢ,Hᵢ] be the interval of plate i in the table. Use coordinates u,v for successive offsets, lower first. At its home end v = Lᵢ₊₁, plate i+1 allows u to travel between Lᵢ and Hᵢ. As v crosses its mᵢ equal sections it alternately requires u = Hᵢ, Lᵢ, Hᵢ, … . At all interior stations it allows u to cross the interval. At Hᵢ₊₁ the upper piece can keep going straight out with u = Hᵢ.

This is the [crossed-plate condition](CROSS.md) with a different number of sections at each level. The pin in upper coordinates has centre (−v,−u). The rectangular pin sweeps the two-dimensional path just described. Its full section fits only on the centreline. A positive rib separates neighbouring runs. To check a turn, a full pin entering one arm cannot round the missing inside quadrant while its opposite side still occupies the other arm. Equivalently, test the pin's two extreme X slices between consecutive long runs. In the interior of a short turn at least one slice lies in the connector alone, fixing Y. On a long run the side walls fix X. The rectangular sweeps of different tracks are disjoint, since their u intervals have 6 mm of separation and the pin spans 3 mm in that direction. There is material on both sides before each wing opening.

The zero-play dovetails keep each plate axial. During the working strokes the worst-case overlap is at least 14 mm on the small plate and 13 mm on the large. Outboard legs clear the intervening plate. All tracks leave by the same edge, through separate mouths. A lower plate cannot leave until the upper pin constraint is released, so the first plate that can go out is the top one. Locally at home only the first plate can move. A start a little way along that first move gives a two-sided interval of freedom. The stand has two perpendicular guides. Removing the top and then successively the lower plates leaves them all widely separated, with no simultaneous move.

Write R(j) for a repeat trip of plate j with lower plates initially far, and F(j) for reaching the far end of j from all home. The open intervals force distinct moves of j. Between them there must be complete trips of j−1 in alternating directions. Starting from all home requires an initial preparation of j−1. The usual recursion actually realizes these forced trips.

    R(1) = F(1) = 1
    R(i+1) = bᵢ R(i) + mᵢ
    F(i+1) = F(i) + R(i+1)
    T(k) = F(k+1) + k

The last stroke continues directly out. Then the k lower plates each leave in one step. The initial values of T are 7, 57, 1,659 and 206,717. Dividing R(k+1) by 2^(k²) gives 1 + the sum over i=1,…,k of 2^(−(i−1)²)+2^(−i²). This stays bounded, and adding earlier terms does too after the same division. Thus **T(k) = Θ(2^(k²))** for the infinite version.

## Reproduce

Run `python -m puzzle.bands`. It checks the count independently with breadth-first search, verifies each mesh as a single watertight solid, tests the swept paths at each interface with both fits and tries to cross blocked sections. The two STLs of a given version support only the listed depths. The printed grooves stop after the last row of the table.
