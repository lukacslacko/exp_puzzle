# Open frames with 6 mm stations

Four plates on a stand give a 1,335-step puzzle in the ideal fit. Each interface makes the plate below change ends **eight times** during a repeat traversal. There are three interfaces, so the bottom plate alone must make at least 8 × 8 × 8 = 512 full strokes. Each change of ends is visible.

![Four equal plates with open wings and square windows](docs/img/scale.png)

## What changes with size

Let k count interfaces. There are k+1 moving plates and **N = k+2 total pieces**. Choose m = 2^k + 1 sections per plate. Each size uses two shapes including the stand. All copies within a puzzle are identical. The stand and the plate both change dimensions across sizes. This family deliberately relaxes the fixed-catalogue requirement.

|k|Plates|m|Stroke|Stand span|Steps|Estimated PLA|Estimated time|
|---:|---:|---:|---:|---:|---:|---:|---:|
|1|2|3|18 mm|75 mm|7|40 g|1 h 58|
|2|3|5|30 mm|99 mm|53|83 g|4 h 08|
|3|4|9|54 mm|147 mm|1,335|206 g|10 h 04|
|4|5|17|102 mm|243 mm|149,129|626 g|29 h 26|
|5|6|33|198 mm|435 mm|71,508,299|—|—|

The fifth row is an extrapolation. Estimates sum separate offline slices on the A1 with a 0.4 mm nozzle, 0.16 mm layers, 15% infill, support enabled and a 4 mm brim. No physical print has been tested. The largest base had to be centred manually on a 256 mm bed. Check the entire brim in your slicer.

## Printing and assembly

1. Print one stand and k+1 copies of the matching plate, in the supplied orientations. The base sits flat. The plate stands on its solid end, with the channel mouth up. Remove support from the central pin and clear all tracks and windows. The [small rail test](https://lukacslacko.github.io/exp_puzzle/files/fit.zip) has the same rail section. Try size 2 first.
2. Number plates from the bottom. The exit direction runs along each plate's rails from the open mouth of the underside channel toward the solid end. The central pin faces up. The first plate uses the lower rails on the stand. Either exit direction along them works.
3. Insert plate 1 mouth first. Leave its centre half a stroke toward its exit from the centre of the base. This is station m. The offset is 9, 15, 27 or 51 mm respectively. Choose one size throughout.
4. Turn each following plate 90° counterclockwise relative to the preceding plate as seen from above. Its feet straddle that plate and slide on the tracks two levels down. Insert it mouth first over the preceding pin, stopping at its own station m. The final insertion in the assembly list continues inward through the last short section.
5. Follow the assembly list to station 0 on all plates. Each station is 6 mm toward the exit from the previous one. The bottom plate can cross the whole stroke at once. A square window above each short section shows the pin in transit. The lists count each complete removal or insertion as a single move including the contiguous final slide. Never force a blocked plate.

The STLs add 0.20 mm of horizontal rail allowance per flank and below the key, plus 0.40 mm per side of the pin. Bending over long spans, fit, friction, support removal and possible shortcuts in a print are untested. The exact counts use rigid bodies and zero play.

## Why the exponent is quadratic

The [crossed plate proof](CROSS.md) applies with three geometric changes. The guide half-length is now 3m+6, giving at least 12 mm of engagement. The outboard legs still clear the intervening plate by 2.5 mm. Removing excess material leaves the full rails, the pin and every channel wall intact. The observation windows only pierce the roof above already empty channel space. With the guides engaged there is no vertical motion. The initial local freedom, the first possible exit and the forced sequence of alternating ends are unchanged.

Write b = m−1 = 2^k. A repeat stroke of level j, starting with all lower levels positive, costs R(j) steps. The first trip from all home also has to prepare those lower levels. Including all removals, the exact count is

    R(1) = 1
    R(j+1) = b R(j) + b+1
    T(k) = k + R(1) + … + R(k+1).

Summing gives R(j) = b^(j−1) + (b+1)(b^(j−1)−1)/(b−1). Thus b^(j−1) ≤ R(j) ≤ 4 b^(j−1) for b ≥ 2. In particular

    T(k) = Θ(2^(k²)) = Θ(2^((N−2)²)),     T(k) / 2^(k²) → 2.

This grows faster than any fixed base to the power N and faster than N factorial. The two-piece offset matters for exact comparisons. Holding the plate and stand fixed while adding more copies gives ordinary exponential growth. The larger sizes buy extra states with a stroke of 6(2^k+1) mm, a span of 12(2^k+1)+39 mm and exponentially more channel segments.

![Undersides of the four sizes rendered at the same scale](docs/img/tracks.png)

## Reproduce

Run `python -m puzzle.scale` to regenerate the STLs, verify each as a single watertight volume and check continuous translation sweeps and blocked attempts in ideal and printable fits. The interaction only depends on the two preceding layers. Use `python -c "from puzzle.moves import count; print(count(5,17))"` for the fourth row. Offline slicing is optional and uses [tests/slice.py](tests/slice.py).
