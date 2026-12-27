# Exponential puzzles

[Interactive models and downloads](https://lukacslacko.github.io/exp_puzzle/#designs) · [Print settings](PRINTING.md) · [Prior art](REFERENCES.md) · [MIT](LICENSE)

How many steps does it take to separate a stack of rigid pieces? Count one continuous motion of a single piece as one step, however often it turns or changes direction. Play the path backwards to assemble. Each printable design has one local degree of freedom in its ideal assembled pose. The STLs add clearance. Some designs also have step bounds with clearance.

## Reading the crossed plates

The tall pluses align over the stand when assembled. Aim the top plate for its large dot to open, or the highest plate away from home for its plus to close. The small symbol in the next gap shows which mark to line up one plate below. [Enter your own tick positions](https://lukacslacko.github.io/exp_puzzle/#reader), [read the rule](CROSS.md#how-to-read-the-ends) or [try a three-way choice at step 12](https://lukacslacko.github.io/exp_puzzle/?n=4&m=3&step=12#motion).

[![Four plates at the first three-way choice. The small plus on plate 3 agrees with the plus on plate 2.](docs/img/cross-choice.png)](https://lukacslacko.github.io/exp_puzzle/#marks)

[Three sections](https://lukacslacko.github.io/exp_puzzle/files/cross.zip) · [Five sections](https://lukacslacko.github.io/exp_puzzle/files/five.zip) · [Labels for unmarked plates](https://lukacslacko.github.io/exp_puzzle/files/end-marks.pdf)

The [proof allowing tilt](CROSS-PLAY.md) covers two to six marked plates at the specified design clearances, with a fixed stand. The [position reader](https://lukacslacko.github.io/exp_puzzle/#reader) was checked against shortest-path searches for 625,094 ideal tick positions. Physical copies have yet to be tested.

## A stack with just two choices at each turn

In the [short-return plate](SHORT.md) an interior return stops at a triangle 3 mm before home. It keeps the next lower plate pinned. At each switch before the first removal, only the previous and next plates can move in the exact model. The count and order of the moving plates stay the same. Reuse the matching stand.

[Original at step 12](https://lukacslacko.github.io/exp_puzzle/?step=12&view=ends#motion) · [Short return at step 12](https://lukacslacko.github.io/exp_puzzle/short.html?step=12&view=ends#motion) · [3-section ZIP](https://lukacslacko.github.io/exp_puzzle/files/short-3.zip) · [5-section ZIP](https://lukacslacko.github.io/exp_puzzle/files/short-5.zip)

[![Original plate above the new plate, with the shorter middle turn visible in the lower track](docs/img/short-tracks.png)](https://lukacslacko.github.io/exp_puzzle/short.html)

## What a square exponent costs

Write N for the **total** number of pieces. In each ideal family log₂ of the minimum grows as N² + O(N). The proofs use either k = N−2 interfaces or k = N−4 active cams. This distinction matters for finite counts. With a [different cam order](ORDER.md#squaring-the-total-piece-count), the two-profile design also gives **Θ(2^(N²))** literally, with more than 2^(N²) single-piece moves for each N ≥ 13.

|Design|Shapes across all sizes|Where scale enters|What to try|
|---|---|---|---|
|[Identical copies](IDENTICAL.md)|1|Infinitely many grooves in the ideal surface|[One file, 3 mm stops](https://lukacslacko.github.io/exp_puzzle/selector.html?span=195&k=3#motion)|
|[Selectable grooves](POSITIONS.md)|2|One setting for the whole stack|[Map of working positions](https://lukacslacko.github.io/exp_puzzle/selector.html#positions)|
|[Nested tracks](RELIEF.md)|2|Each successive layer reads a finer groove|[Follow three pins](https://lukacslacko.github.io/exp_puzzle/bands.html?span=245&n=4#motion)|
|[Two wall profiles](ORDER.md)|9|A decreasing stride, using only planes and parabolic cylinders|[Swap L and P](https://lukacslacko.github.io/exp_puzzle/order.html#motion)|
|[A single cam profile](STRIDE.md)|6|A decreasing stride, using one special curve|[Watch the gap](https://lukacslacko.github.io/exp_puzzle/stride.html#motion)|
|[Open frames](SCALE.md)|2 per size, both change|A larger frame keeps a 6 mm pitch|[Four sizes](https://lukacslacko.github.io/exp_puzzle/scale.html#files)|

The first three rows have infinitely many features in the ideal construction. Their **finite prints** implement a few settings. The cam rows have fixed, finite descriptions but lose their fine strides under ordinary play. [Uniform clearance](CLEARANCE.md) and [the semialgebraic refinement](LENGTH.md) quantify the tradeoff. For the [simpler exponential designs](#five-fixed-size-print-packs) the same print files work at every depth.

## One shape with a quadratic exponent

Use the **same shape even for the base**. Offset one copy 42 mm. Its crossbar fits a straight socket in the next copy. The remaining pins read a zigzag. Print the same file three, four or five times for 7, 53 or 1,335 ideal steps by changing the groove at each size.

[One-shape ZIP](https://lukacslacko.github.io/exp_puzzle/files/identical.zip) · [5.7 g fit test](https://lukacslacko.github.io/exp_puzzle/files/sample-bar.zip) · [Setup diagram](https://lukacslacko.github.io/exp_puzzle/selector.html#offset) · [Watch five copies](https://lukacslacko.github.io/exp_puzzle/selector.html?span=195&k=3#motion) · [Guide and proof](IDENTICAL.md)

[![The same plate, with the three selectable tracks underneath and a crossbar on top](docs/img/identical-pair.png)](https://lukacslacko.github.io/exp_puzzle/selector.html#single)

The [ideal extension](IDENTICAL.md#one-fixed-shape-for-the-unlimited-construction) has N = k+2 copies of one fixed shape and takes asymptotically 2 · 2^(k²) steps. It needs a surface with **infinitely many grooves**. The printable version stops after three settings. It is an offline-sliced prototype, untested in plastic. Counts use ideal fits or a [stated small tilt condition](TRACK-PLAY.md#4-one-shape-including-the-base).

## Selectable difficulty with the same parts

Use one groove throughout the stack. The [157 mm set](https://lukacslacko.github.io/exp_puzzle/files/selector.zip) supports 7, 53 and 1,335 steps by choosing a new groove each time you add a plate. The [245 mm set](https://lukacslacko.github.io/exp_puzzle/files/selector-4.zip) adds a fourth setting with 149,129 steps. That version uses only 18 working stops per upper plate, 2.75 mm apart. [A tilt condition](TRACK-PLAY.md) suffices for the counts with the supplied play. These are sliced prototypes, untested in plastic.

[![Underside of one plate with the three selectable tracks highlighted](docs/img/selector-tracks.png)](https://lukacslacko.github.io/exp_puzzle/selector.html)

[Choose a groove](https://lukacslacko.github.io/exp_puzzle/selector.html#motion) · [Inspect the stop combinations](https://lukacslacko.github.io/exp_puzzle/selector.html#positions) · [Print and assembly guide](SELECTOR.md) · [Position-count proof](POSITIONS.md)

With an infinite relief on the same pair of shapes the working positions are close to the counting limit. For k interfaces each upper plate uses at most 2^k+2 stops and the solution uses an asymptotic fraction one of the combinations. A fixed finite menu only gives finitely many of the settings.

## One plate with multiple scales

[Nested tracks](BANDS.md) force **2 × 8 × 32 = 512** complete bottom strokes within a repeat of the top plate. The factors multiply down the stack, even with simultaneous motion. Each plate has all the grooves. Its position decides which one is used.

|Repeated plates plus one stand|Ideal minimum|Solution|Print pack|
|---|---:|---|---|
|3 plates, 113 mm|57|[Watch the two pins](https://lukacslacko.github.io/exp_puzzle/bands.html#motion)|[ZIP](https://lukacslacko.github.io/exp_puzzle/files/bands-small.zip)|
|4 plates, 245 mm|1,659|[Try all three tracks](https://lukacslacko.github.io/exp_puzzle/bands.html?span=245&n=4#motion)|[ZIP](https://lukacslacko.github.io/exp_puzzle/files/bands.zip)|

[![All three zigzag grooves on the underside of one plate](docs/img/bands-track.png)](https://lukacslacko.github.io/exp_puzzle/bands.html)

The [unlimited construction](RELIEF.md) has two fixed shapes. With k interfaces and N = k+2 pieces, the minimum is Θ(2^(k²)). Each interface forces the next odd power of two in full strokes. **The ideal plate has infinitely many features.** It needs relative precision exponential in k. The STLs use conventional rectangular slots for the first two or three interfaces only. Both sizes passed offline slicing. Clearances and wear remain untested in plastic.

[Compare counts and spacing](https://lukacslacko.github.io/exp_puzzle/bands.html#numbers) · [Try the pointed pin](https://lukacslacko.github.io/exp_puzzle/bands.html#relief) · [What precision is necessary?](LENGTH.md)

## Five fixed-size print packs

Each ZIP includes the required STLs, assembly instructions and move lists for two through five moving pieces. For longer solutions use the viewer and export CSV. Counts include taking out the last piece. **n excludes the fixed piece**, even when it is identical to the others.

|Design and proof|Shapes including stand|n=3|n=5|n=8|Model|Files|
|---|---:|---:|---:|---:|---|---|
|[Crossed plates](CROSS.md)|2|21|113|1,003|[Play](https://lukacslacko.github.io/exp_puzzle/#motion)|[ZIP](https://lukacslacko.github.io/exp_puzzle/files/cross.zip)|
|[Five sections](CROSS.md)|2|53|905|58,247|[Select 5 sections](https://lukacslacko.github.io/exp_puzzle/?m=5#motion)|[ZIP](https://lukacslacko.github.io/exp_puzzle/files/five.zip)|
|[Offset stack](MONO.md)|1|20|90|509|[Play](https://lukacslacko.github.io/exp_puzzle/mono.html)|[ZIP](https://lukacslacko.github.io/exp_puzzle/files/mono.zip)|
|[Two-centre fan](FAN.md)|2|21|113|1,003|[Play](https://lukacslacko.github.io/exp_puzzle/fan.html)|[ZIP](https://lukacslacko.github.io/exp_puzzle/files/fan.zip)|
|[Cantilever staircase](STAIR.md)|3|21|113|1,003|[Build in 12 blocks](https://lukacslacko.github.io/exp_puzzle/stair.html#blocks)|[ZIP](https://lukacslacko.github.io/exp_puzzle/files/stair.zip)|

**Start small.** The [rail sample ZIP](https://lukacslacko.github.io/exp_puzzle/files/fit.zip) uses about 3 g of PLA in the slicer estimate. Then try the crossed stand and two plates for a seven-step test. All ten STLs for these five packs and the rail test reopened as connected, watertight solids and passed offline slicing. None has been physically printed here. Play, friction, support removal and possible shortcuts in real copies still need testing.

|One shape in every position|Rotary tracks on two centres|
|---|---|
|[![Guide and button](docs/img/key.png)](MONO.md)|[![Two-centre fan](docs/img/fan.png)](FAN.md)|

## Two simple wall profiles

Start with 12 mm of travel and write the current allowance as 12 / 2^e mm. A straight cam L adds 3 to e. A parabolic cam P doubles e and adds 1. **LLPL** gives 0 → 3 → 6 → 13 → 16. The [ordering proof](ORDER.md) works for every k. Each stack uses k+4 pieces. For all P the reciprocal in units of 24 mm squares at each cam and gives a double exponential.

[![Undersides of linear and parabolic cams](docs/img/orders.png)](https://lukacslacko.github.io/exp_puzzle/order.html)

[Compare growth](https://lukacslacko.github.io/exp_puzzle/order.html#powers) · [Print pack](https://lukacslacko.github.io/exp_puzzle/files/order.zip) · [Assembly guide](ORDER-PRINT.md). The four-cam LLPL mechanism needs at least 43,551 steps in ideal geometry. The printed allowances already permit a 218-step route. The pack covers all 30 one- to four-cam orders.

## Quadratic exponent with a fixed catalogue

[Two shuttles](STRIDE.md) use the same six shapes across all sizes. With k cams and N = k+4 pieces the minimum for exact solids is Θ(2^(k²)). At k=4 the ideal puzzle takes **at least 1,021 steps**. With the extra clearance in the actual STL files I can exhibit a **180-step route**. This makes the loss from printing visible. The prototype is sliced, untested in plastic.

[Compare the two fits](https://lukacslacko.github.io/exp_puzzle/stride.html#motion) · [Print guide](STRIDE-PRINT.md) · [STLs and lists](https://lukacslacko.github.io/exp_puzzle/files/stride.zip) · [Counting poses](BOUNDS.md#do-many-states-force-small-moves)

[![Two shuttles on the fixed housing](docs/img/stride.png)](https://lukacslacko.github.io/exp_puzzle/stride.html)

## Printable growth with larger plates

[Open frames](SCALE.md) keep a 6 mm station pitch. Each size uses one repeated plate and a stand, both wider at larger sizes. With k interfaces and N = k+2 total pieces the ideal solution takes Θ(2^(k²)) steps. This relaxes the fixed-catalogue condition. [The clearance check](PLAY.md) extends the counts to off-axis translation and a stated small rotation envelope.

|Plates|Span|Ideal steps|Solution|Print pack|
|---:|---:|---:|---|---|
|2|75 mm|7|[Play](https://lukacslacko.github.io/exp_puzzle/scale.html?k=1#motion)|[ZIP](https://lukacslacko.github.io/exp_puzzle/files/scale-1.zip)|
|3|99 mm|53|[Play](https://lukacslacko.github.io/exp_puzzle/scale.html?k=2#motion)|[ZIP](https://lukacslacko.github.io/exp_puzzle/files/scale-2.zip)|
|4|147 mm|1,335|[Play](https://lukacslacko.github.io/exp_puzzle/scale.html?k=3#motion)|[ZIP](https://lukacslacko.github.io/exp_puzzle/files/scale-3.zip)|
|5|243 mm|149,129|[Play](https://lukacslacko.github.io/exp_puzzle/scale.html?k=4#motion)|[ZIP](https://lukacslacko.github.io/exp_puzzle/files/scale-4.zip)|

[![Open frames in the 147 mm size](docs/img/scale.png)](https://lukacslacko.github.io/exp_puzzle/scale.html)

## Can the shortest solution grow faster than factorial?

[The squaring gate](THEORY.md) is a proposed exact-geometry construction using a fixed catalogue, including the housing. With **N total pieces** it forces at least 2^(2^(N−4) − 1) steps. It uses rapidly shrinking clearances. The [six-piece animation](https://lukacslacko.github.io/exp_puzzle/gate.html) shows an explicit path, a magnified view of the tooth and the effect of adding levels. It is not a print recommendation.

[Uniform clearance](CLEARANCE.md) gives a proposed singly exponential upper bound with a fixed catalogue, arbitrary rotations and unlimited workspace, provided some solution has a fixed positive buffer. It applies to uniform insets of nominally solvable puzzles. [A path-length argument](LENGTH.md) sharpens the tolerance dependence for semialgebraic solids. [Try the spacing and group-motion diagrams](https://lukacslacko.github.io/exp_puzzle/clearance.html).

[Bounds](BOUNDS.md) covers grid translations, uniform tolerance, workspace size and far-away endpoints. [References](REFERENCES.md) distinguishes published tile-swap counts from one-body disassembly and identifies related mechanisms. No claim of historical priority is made.

## Reproduce

Python 3.11 in a virtual environment, from the repository root:

```sh
python -m pip install -r requirements.txt
python -m puzzle.moves
python -m puzzle.cross
python -m puzzle.check
python -m puzzle.labels
python -m puzzle.fit
python -m puzzle.mono
python -m puzzle.fan
python -m puzzle.fan_check
python -m puzzle.stair
python -m puzzle.gate
python -m puzzle.stride
python -m puzzle.stride_pack
python -m puzzle.order
python -m puzzle.order_pack
python -m puzzle.scale
python -m puzzle.bands
python -m puzzle.bands_pack
python -m puzzle.selector
python -m puzzle.selector_pack
python -m puzzle.identical
python -m puzzle.identical_pack
python -m puzzle.packs
python tests/check_files.py
python tests/end_faces.py
python tests/play.py
python tests/cross_play.py
python tests/single_slide.py
python tests/track_play.py
python -m http.server 8751 --bind 127.0.0.1 --directory docs
```

Open [the local viewer](http://127.0.0.1:8751/). In a second terminal, install Playwright and its Chromium shell, then run `python tests/marks.py`, `python tests/reader.py`, `python tests/short.py` and `python tests/site.py` followed by `python tests/clearance.py`, `python tests/stride.py`, `python tests/order.py`, `python tests/scale.py`, `python tests/bands.py`, `python tests/selector.py` and `python tests/directions.py`. The latter compares every browser schedule to the Python generator and exercises the CSV downloads. Optional [offline slicer check](tests/slice.py) uses the local Bambu Studio installation on macOS. No g-code, printer profiles or third-party assets are distributed.

The [Blender script](art/render.py) renders the original CAD meshes. Run `blender -b --factory-startup -P art/render.py` for the crossed plates. Append `-- short`, `-- fan`, `-- mono` `-- stair`, `-- stride`, `-- order`, `-- bands`, `-- selector`, `-- identical` or `-- scale` for the others. Technical illustrations use a small edge bevel for light, excluded from all contact calculations.
