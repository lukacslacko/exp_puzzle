# Crossed plates

Use a single stand and **n copies of the same plate**. Pick one family. The sizes do not mix.

|Family|Print once|Print n times|3 plates|4 plates|5 plates|
|---|---|---|---:|---:|---:|
|Three sections|[stand](docs/files/cross-stand.stl)|[plate](docs/files/cross-plate.stl)|21|51|113|
|Five sections|[stand](docs/files/five-stand.stl)|[plate](docs/files/five-plate.stl)|53|223|905|

The column counts include taking every piece out. Frame plus two plates makes a short seven-step fit test for the first family.

## Handling

STL units are mm. Print the stand flat as supplied. The plate stands on its solid end, groove exit up. Try a brim, a fine layer height such as 0.16 mm and local supports where needed under the projecting square pin and the groove roofs. Check overhangs in your slicer. Keep all traces of brim and support out of the tracks. No physical print has been tested. The default clearance adds 0.20 mm horizontally per rail flank and below the key, and 0.40 mm per side of the pin. This is horizontal allowance, not normal distance to the sloping flanks.

Number the plates from the bottom. Each points in its **exit direction**, from the open mouth of the zigzag toward the solid end. The central pin faces up. The first uses the low rails. Choose either direction along them, then turn each next plate 90° counterclockwise as seen from above. Its feet straddle the preceding plate and engage the tracks two levels down.

1. Insert the first plate mouth first. Leave its centre 9 mm toward the exit from the centre of the base (15 mm in the five-section version).
2. Insert the next plate from its own exit side, leading with the open mouth. Feed the lower pin into that mouth. Stop with the new plate at the same positive offset on its own axis. Repeat to build the stack.
3. Reverse the move list from the first exit to return every plate to the negative offset. This is the fully assembled puzzle. For disassembly follow the list forwards. Never force a blocked slide.

The empty stand has two possible initial directions related by a half turn. The physical guideways have play which may accumulate in tall stacks. Start with two plates, then three.

## Why nothing can sneak out

For the mathematical version set fit and play to zero and keep the 0.5 mm gap between decks. Consider n ≥ 2. At each end of the wide plate there is a longitudinal dovetail. A positive length of exact engagement fixes all relative motions except translation along the track. For instance, take two interior transverse sections in the overlap. In a sufficiently small neighbourhood the male prism fills the female cross section. A tilt would require a larger oblique section, and the trapezoid has no continuous in-plane symmetry. Equivalently, on the four planes of the dovetail, including the shoulders **only where present**, the contact normals and opposed flanks constrain the relative pose. The two flanks and floor alone already trap the key in the narrowing socket.

The stand provides the first two axes. Induction up each of the two chains now fixes every axis in the stand frame. While a plate is in its normal stroke its offset is in [−a,a], where a = 3m mm and m is the number of sections. With half-length a + 9, even plates displaced oppositely still engage over at least 18 mm. Thus an escape by losing a rail would first require leaving the stroke. If the box is allowed to be the moving piece, both perpendicular initial guides together prevent any such step while the first two plates remain.

Write u and v for consecutive offsets, lower first. In the upper frame the centre of the square pin below is **(−v, −u)**. The slot is exactly the union of the rectangles swept out by the square along the path in [cross.py](puzzle/cross.py). Parallel runs are separated by a positive rib. A full-size square can only follow the centreline. At an elbow its inside corner cannot cut across the uncut quadrant. The slot never reaches a side edge except for the mouth in the direction of increasing v. It therefore bounds u on both ends and v on its negative end. Only the top plate can be the first to pass its positive end. At home the first vertical run of every slot is inaccessible, so locally only the first plate slides. A small positive offset into that first move also gives a two-sided neighbourhood if desired.

Decks have a gap, outboard legs start 2.5 mm beyond the intervening plate's full travel, and parts three layers apart miss even at the pin and foot. On exit the upper legs pass outside the intervening plate and the rails run open to the end. There is a reverse insertion for every exit.

## Counting steps without assuming detents

The upper plate has m successive intervals. On each open interval the lower plate must be at the positive, negative, positive, … end in alternation. Only at an intervening station or at home can the lower one cross. At the positive end the lower one is pinned positive, so by induction the entire prefix below it is positive.

Let R(k) be the cost of a return from all positive until plate k first reaches home, with lower plates left positive. Reversing this trip drives it forward starting with all lower plates positive. R(1)=1. Each of the m open intervals costs a move, with a forced complete traversal of k−1 between neighbours. When k−1 is home, its own lower plates were positive on arrival and must be positive on departure. Optional changes while there can only add moves. The interval crossings are disjoint in time. Reversals or stops inside an interval cannot remove any of these obligations. Hence

    R(k) = m + (m−1) R(k−1)
    F(1) = 1
    F(k) = F(k−1) + R(k)

Here F starts all at home. The first open interval requires a positive prefix for the first time. At each subsequent gate we simply execute the required return or its reverse. This attains the lower bound. Continue the last stroke straight out, leaving the other plates positive and ready for removal in one step each. The total is F(n)+n−1. For m=3 it is **2^(n+2) − 2n − 5**. For m=5 it grows as 4^n. Compared with n moving plates the total piece count is n+1.

The zero-clearance argument is separate from tests of the STL. The latter certify neither tolerances nor absence of off-axis shortcuts.

## Reproduce

From the repository root, using Python 3.11 in a virtual environment:

    python -m pip install -r requirements.txt
    python -m puzzle.moves
    python -m puzzle.cross
    python -m puzzle.check
    python -c "from puzzle.moves import solution; print([(i+1, t) for i,t in solution(3)])"

Station 0 is home. Each unit is 6 mm toward the exit. The test in puzzle.check uses numerical boolean intersections with the prisms swept by forward-facing triangles. It also checks blocked attempts and ideal fits. The breadth-first search in puzzle.moves is an independent check on the recurrence for small instances.

Related mechanisms include [Ziggurat](https://puzzles.schwandtner.info/compendium/printview.html#CR234), [Rainbow Drawers](https://puzzles.schwandtner.info/compendium/printview.html#CR270) and Zigguflat by Bram Cohen and collaborators. Their results motivated the comparison. The solids here were constructed from the pair relation above. No priority claim is intended.
