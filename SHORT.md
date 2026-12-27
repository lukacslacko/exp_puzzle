# Crossed plates with a short return

With exact fits, **at every change of plate before the first removal, exactly two plates can start a move**. One advances, the other undoes the last slide. Between turns only the sliding plate can move. The stack uses one stand and identical copies of one plate. The three-section version still takes 51 steps for four plates, 113 for five and 239 for six.

Compare [the original after step 12](https://lukacslacko.github.io/exp_puzzle/?step=12&view=ends#motion) with [the short return at the same step](https://lukacslacko.github.io/exp_puzzle/short.html?step=12&view=ends#motion). The new turn puts plate 2 halfway through its first gap. Its groove therefore holds plate 1 at the large dot. The third choice is gone.

![Plate 2 stopped at the small triangle in its upper edge](docs/img/short-choice.png)

## What to print

|Sections|Stand|Plate|Three plates|Five plates|Pack|
|---|---|---|---:|---:|---|
|3|cross-stand, 81 mm|short-3-plate|21|113|[ZIP](https://lukacslacko.github.io/exp_puzzle/files/short-3.zip)|
|5|five-stand, 105 mm|short-5-plate|53|905|[ZIP](https://lukacslacko.github.io/exp_puzzle/files/short-5.zip)|

Reuse the matching original stand if you have one. Print at least two identical short-return plates of that size. Only these plates have a triangular notch on each outer face. Keep the plate types separate within each stack.

Print the stand flat. The plate is oriented with the groove exit up and the solid end on the bed. Inspect supports under the projecting pin and in the grooves. Clear away the brim and any support remnants. Do not force the slides. The illustrations show paint in the 0.6 mm recesses. A contrasting paint fill is optional. Keep it out of the guideways.

The [offline slicer settings](PRINTING.md) gave 16.5 g and 50 min per three-section plate, 26.5 g and 74 min per five-section plate. The [rail sample](https://lukacslacko.github.io/exp_puzzle/files/fit.zip) uses the same profiles. Try two plates first. Physical prints have yet to be tested.

## Assembly and end marks

1. Number the plates from the bottom. Feed the first plate open end first into the lower stand rails, pin up. Stop at its large dot, directly over the stripe on the stand.
2. Turn the next plate a quarter turn counterclockwise as seen from above. Let the lower pin enter the groove mouth as the feet engage their rails. Continue like this up the stack. On the last insertion go straight past the dot to the first ordinary tick.
3. Read two adjacent sides to see the entire stack. The top row on each end gives positions. The lower row gives instructions for the plate below.

|Position|Meaning|
|---|---|
|Tall +|Home, station 0. All tall lines align with the stand when closed.|
|▼ on the upper edge|Short return, station 0.5. It is 3 mm from home, halfway to tick 1.|
|Large ●|Far end, station 3 or 5.|

**To open**, aim the top plate for its dot and continue out. **To close**, aim the highest plate still away from home for its plus.

Read the small symbol in the next gap toward your target. Match it with the **upper edge** mark on the plate below. If that mark is already over its stand stripe, move the first plate across the gap. Otherwise aim the lower plate for the requested mark and repeat down the stack. The bottom plate slides straight to its target. Stop at a triangle only when asked for one. Pass the triangle when going home. Start again at the top after each slide.

In the [position reader](https://lukacslacko.github.io/exp_puzzle/short.html#reader) enter the ticks bottom first. Use **T** for the triangle. At **3T10** opening moves plate 3 to tick 2 and closing moves plate 2 to tick 1. In the CSV files the triangle is written as 0.5. Positions in mm are signed offsets from the middle along each plate's own exit axis.

## The whole path

Use the same nominal axes, pin and [exact dovetail argument](CROSS.md#why-nothing-can-sneak-out) as for the original. Denote two successive coordinates in station units by u below and v above. Write m for the odd number of sections and h = 1/2. In the ideal channel their relation is

* at v = 0 the entire range 0 ≤ u ≤ m is open,
* at the interior integer stations v = 1 through m−1 only h ≤ u ≤ m is open,
* between j and j+1, u must be m for even j and h for odd j,
* continuing through v = m toward the exit requires u = m.

![Original above, short return below. The branch on the left of the lower track ends 3 mm earlier.](docs/img/short-tracks.png)

The first long run still reaches home. All later runs stop 3 mm short of it. Compare the [slot coordinates](puzzle/cross.py). The square pin still has to follow the centreline of its own track in exact geometry. In particular, h is strictly inside the very first gap. **A plate at either h or m forces every plate below it to m.**

Induct on the height of the stack, restricting all plates to the working stroke. With one plate there is one straight interval. Assume the shorter stack has a single path along which its top coordinate is nondecreasing. Add a new plate.

* At its station 0, the whole previous path is available.
* Through its first gap the prefix is fixed at all dots. This segment starts exactly at the endpoint of the previous path.
* At each interior tick we attach the part of the previous path between top coordinates h and m. This is a single subarc by monotonicity. Both of its endpoints are unique by the pinning observation above.
* The adjoining gaps meet different ends of this subarc, since the required ends alternate. Through each gap only the new plate moves.

So the whole space up to the exit is again a single path with nondecreasing highest coordinate. No other configurations are omitted, since each possible value of the last coordinate has been covered. Each join changes the moving plate. That proves the two-choice assertion at turns, including for a continuous configuration space. Home itself has only one possible plate. Loose pieces and the release motion beyond the last gate are outside the claim.

## Counting and checks

Travel between h and m still crosses all m open gaps. Shortening the first gap by half a pitch preserves its cost of one slide. Thus R(1) = F(1) = 1, R(k) = m + (m−1)R(k−1) and F(k) = F(k−1)+R(k). The final stroke can continue straight out. All remaining plates are at their dots. The total is F(n)+n−1 including removals. For m = 3 this equals **2^(n+2) − 2n − 5**. For m = 5 it grows as 4^n. The moving plate numbers are identical to the original sequence.

[The graph check](tests/short.py) works directly from the coordinates of the channel. It samples at every half tick, counts all legal tuples separately and walks from home to the final dot, checking for branches, missing components and the sequence of turns. Across both sizes with two to eight plates it visited **354,290** positions. The continuous proof above handles positions between samples.

The printable solids have play. Small extra motions are expected. At any stack height, starting from a centred turn with all other plates fixed, only the same two plates can shift their centres as much as 1.5 mm. See the [single-slide bound](CROSS-PLAY.md#which-plates-can-actually-slide-from-a-centred-stop). The [free-rotation count argument](CROSS-PLAY.md) covers the short-return minima for **two to four plates** with a fixed stand, including the specified clearance, as checked by [exact arithmetic](tests/cross_play.py). In the odd gates replace the required lower end −a by −a+3. The pin and rail error bounds still apply. The low end of an inner traversal is now 3 mm closer to the first interior station, so the reach test becomes Kᵢ+Bᵢ₊₁ < 3 for i+1 below the top. For the top, which starts at home, keep 6. This is a result on step count. The exact two-choice statement uses zero play.

To reproduce from the repository root use the Python dependencies in requirements.txt, then run

    python -m puzzle.cross
    python -m puzzle.check
    python tests/cross_play.py
    python -m puzzle.packs

With Playwright Chromium and the local docs server running on port 8751, use `python tests/short.py` for the graph, motion, reader, list and archive checks.
