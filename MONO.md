# One shape, including the box

[Single STL](docs/files/mono.stl) · [Generator, solver and checks](puzzle/mono.py)

![Underside with a straight guide beside a short zigzag, and top with a single flared pin](docs/img/key.png)

Every copy can play every role. Offset the bottom copy 19 mm and its button runs in the **straight** track of the next. The higher buttons run through the **bent** track. Shortening one crossbar changes the exponential base from 2 to the golden ratio. This particular change has a close precedent in [Zigguphi](https://puzzles.schwandtner.info/compendium/printview.html#CR274). The offset stand and the geometry here were developed for this project.

## Assembly

Print the same file at least three times. Use a brim on the supplied end face. Check support under the button and the horizontal roofs of the slots. The 3.6 mm long engagement with the first guide is the most sensitive fit. Excess play there can tilt the entire first plate. This is an experimental design, not yet tested on a printer.

Think of the opening of the bent track as the tail. The opposite end points in the plate's positive direction. Put all buttons upward. Number copies 0 through n. Set 0 on its feet pointing east. The common centre of the puzzle is 19 mm west of its button. Each higher copy points 90° counterclockwise from the previous one. Thus 1 points north, 2 west, 3 south.

Use the animation backwards. For a hand check with three copies, slide 1 onto the button of 0 via the straight track. Put its button 3 mm north of the common centre (station 2). Slide 2 in from the west, tail first. Engage its two feet in the top grooves of 0 and the bent track over the button of 1. Put 2 at station 2. Bring 1 home, then 2 to station 1, then 1 to 3, then 2 home, then 1 home. Stations 0,1,2,3 are offsets −9,−3,+3,+9 mm from the common centre along each plate's own positive direction. In larger stacks the intermediate plates must be repositioned between insertions.

## What the offset does

In the ideal model the bottom button's trapezoid fits the underside of 1 as an exact prismatic joint. Its axis is north. The second plate runs on the two ordinary east-west rails of 0. Higher plates ride on the ones two below, as in [Crossed plates](CROSS.md). The minimum length of rail overlap is 44 − 19 − 9 = 16 mm. The button is fully engaged along its short length throughout the working stroke. The legs of 1 clear the end of 0 by 49 − 5.5 − 19 − 22 = 2.5 mm. The two underside tracks are disconnected. The button cannot switch tracks while captive. Its broadest cross section is the rectangle that reads the maze. In an exact slot swept by that rectangle the peg cannot round a right-angle bend.

For two or more moving copies, the two nonparallel guides prevent moving the bottom copy alone. Only plate 1 can slide locally at home. No lower plate can be pulled away until the button it carries can leave the track above. Even if an upper plate is left partly out, the constraints imposed from below still apply. The necessary station crossings in the following count occur before any rail can lose engagement. Consider the first visit to station 3 of an exposed plate as its exit. Further motion of that plate can only add constraints to those below and can be omitted from the lower bound. On the constructed route it continues straight out.

## Counting by forced visits

The three open intervals of a plate require the plate below at **3,0,2** in that order. At home the lower one can move from 0 to 3, at station 1 from 0 to 3, at station 2 only from 0 to 2. The last interval runs straight out. Starting at the top, make a list of mandatory trips, ending with removal. A visit to 3 underneath another plate is just a station, not an exit.

|From the top|Mandatory visits, starting at 0|Full trips a|Short trips b|Final 2→3 c|
|---|---|---:|---:|---:|
|0|0,3|1|0|0|
|1|0,3,0,2,3|2|1|1|
|2|0,3,0,2,0,3,0,2,3|4|3|1|

Here a counts 0↔3 and b counts 0↔2. To make the next row, for every interval traversed write down the lower station it requires. Delete adjacent duplicates, prepend home and append the final exit at 3. Each row begins with a 0→3 and, after the first row, ends in 0→2→3. All other turns are reversals. In particular:

* The first demand is 3. Each full or short trip switches once between 3 and 0, contributing another full trip below.
* Each full trip switches once between 0 and 2. The final join 0→2→3, if present, makes one additional switch from 0 to 2.
* Any reversal repeats the same gate, so no additional switch is needed. The last demand is 2. Only after the upper one has gone can this plate make its final 2→3.

Thus the next triple is **(1+a+b, a+c, 1)**. The homogeneous two-by-two matrix has rows (1,1) and (1,0), giving Θ(φⁿ) where φ = (1+√5)/2. Each row other than the bottom costs 3a+2b+c steps because successive intervals require different positions below. The bottom costs a+b+c, since there is no further gate and successive listed trips are separated by a move above. These visits are forced in chronological order by continuity, even with arbitrary partial moves. To attain them, bring the lower plate recursively to its required station before each interval. At every change the horizontal slot is precisely long enough for that change, and no movement through an extra station is required.

|Moving copies|2|3|4|5|6|7|8|9|10|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|Steps|7|20|45|90|167|296|509|858|1427|

`python -m puzzle.mono` checks the recurrence against breadth-first search, verifies each generated move against the neighbour generator, tests ideal and print sweeps, and writes the STL. The base is one further copy.
