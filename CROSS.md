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
3. Use the closing rule below to return every plate to the negative offset. This is the fully assembled puzzle. For disassembly follow the list forwards. Never force a blocked slide.

The empty stand has two possible initial directions related by a half turn. The physical guideways have play which may accumulate in tall stacks. Start with two plates, then three.

## How to read the ends

Every end has the same two **large** marks. The tall **+** is home, station 0. The large **●** is the far end, station m. Count the ticks from the plus toward the dot. The stand stripe is your reference. Read two adjacent faces of the stack, since each side shows alternate plates. At home all the long stripes through the pluses line up vertically over the stand.

* **To open**, aim the top plate for its large dot and continue out.
* **To close**, skip any plates already home at the top. Aim the first remaining plate for its tall plus.
* Read the **small symbol in the next gap** toward that target. If the plate immediately below already has that large mark on its own stand stripe, cross one gap. Otherwise use the requested mark as your new target one plate down. Repeat until a match or the bottom. The bottom slides straight to its target.
* Start again from the top after every move. A mirror image follows the same rule. Think of bringing the next tick to the stripe. The end face moves the opposite way from your eye as you read along it.

For loose pieces follow the insertion instructions above. Continue the last insertion from the dot directly to the adjacent tick to save a step. If the stack is already partway through a slide, read the small symbol in the gap straddling the stripe.

The recesses are 0.6 mm deep. The nearest socket wall still has at least 1.5 mm of material behind a recess in the supplied print. For contrast you can fill them with paint and wipe the surrounding surface. Keep paint out of the sliding joints. On earlier flat-ended copies use [the A4 labels](docs/files/end-marks.pdf) at 100% scale. The tick pitch is 6 mm. Check the 50 mm reference line first.

## Are only two plates free?

**No.** At [step 12 of the four-plate solution](https://lukacslacko.github.io/exp_puzzle/?n=4&m=3&step=12#motion), the stations from the bottom are **3, 0, 1, 0**. Three different plates can start a slide in exact geometry.

|Plate|Legal slide|Effect|
|---|---|---|
|3|1 to 2|Open. Plate 4 asks for a dot on 3. The next gap on 3 asks for a plus on 2, which is already there.|
|2|0 to 1|Close. Plate 4 is home. Plate 3 asks for a dot on 2. Its first gap needs a dot on 1, already there.|
|1|3 to 0|Detour. Plate 2 at home leaves the bottom free.|

Even **halfway** through that move of plate 3, plate 1 can still slide. This is a genuine branch, independent of manufacturing play. With the specified allowances and all other pieces held centred, a blocked plate can shift its centre at most 1.15 mm along its slide. See the [local bound](CROSS-PLAY.md#which-plates-can-actually-slide-from-a-centred-stop). The three choices occur after steps 12, 13, 26, 27, 33, 34, 40 and 41 of this solution before the first removal.

At marked stops before removal, all the large dots on the stripe form a bottom block, possibly empty. Only its highest plate can move within that block. The first plate above it is also free, or the bottom plate if the block is empty. Higher still, an extra move is possible precisely at a nonzero station immediately above a zero. Such a gap on the track requires the plus below. The first gap at station zero itself requires a dot below.

There is at most one such extra choice along the displayed shortest route. Each recursive return starts with all dots, moves through the interior ticks of its highest plate and ends with just that plate at zero. Its smaller recursive returns take place while the highest plate is at an interior tick. Inductively the order from the bottom is a block of dots, at most one zero, a block of interior ticks, then any untouched plates at home. Away from the route, more branches are possible. For example **3, 0, 1, 0, 1** allows a move of plate 1, 2, 3 or 5.

For a version with just the two adjoining slides at every turn, try the [short-return plate](SHORT.md). It uses the same stand. [Compare the same position](https://lukacslacko.github.io/exp_puzzle/short.html?step=12&view=ends#motion).

## How often does a third choice appear?

Use **Next 3-way stop** in the [player](https://lukacslacko.github.io/exp_puzzle/#motion). [End views](https://lukacslacko.github.io/exp_puzzle/?step=12&view=ends#motion) shows the two faces straight on. This table counts the stops before the first removal in the displayed shortest solution, including both ends of a gate if both allow a detour.

|Moving plates|3 sections|5 sections|
|---:|---:|---:|
|2|0|0|
|3|2|4|
|4|8|24|
|5|22|108|
|6|52|448|
|7|114|1,812|
|8|240|7,272|

Put b = m−1. Let C(k) count three-way stops on a return of plate k from all dots to its plus, ending with all lower plates at dots. There are none with two plates. For k ≥ 3 the plate makes b pauses on its interior ticks, each lasting an entire return or reverse return of k−1. Each pause inherits C(k−1) three-way stops. There is one more at the end of that smaller traversal where plate k−1 is at its plus. This frees k, k−1 and k−2. The other end has only dots below k. Thus C(k) = b(C(k−1)+1).

The initial route builds up the all-dot prefix one plate at a time. The joins have no third option. Summing the C(k) gives

    b (b^(n−1) − (n−1)b + n−2) / (b−1)².

For three sections this is **2^n − 2n**. As n grows, the proportion of stops with a third choice tends to one quarter. For five sections it tends to one eighth.

On a detour, the maximum number of movable plates at a tick position with all n plates engaged is **2 + floor((n−1)/2)** for n ≥ 2. Once the initial dots and the first plate above them are accounted for, each extra option consumes a disjoint pair of a zero followed by an interior tick. With no initial dots there is just one always-free bottom plate and at most floor(n/2) such pairs. To attain the bound use one dot followed by 0, 1, 0, 1, … . These positions can be reached by setting the upper ticks first, since every stationary upper tick short of a dot leaves the prefix free.

## Why the symbols suffice

Number a gap by the smaller of its two station numbers. The next gap always reads the lower plate's required end, a dot for even gaps and a plus for odd gaps. Both travel directions through that gap have the same requirement. At a tick short of the dot the upper plate permits the entire stroke below. Thus any missing prerequisite can be met by working down the stack, and every requested move is legal once the first matching end is found. The rule uses only current positions, even after a detour.

For a shortest route from any legal tick position, consider the highest plate still needed. It must cross its remaining gaps in order. It can wait at its current tick while we set up the first one. A detour of this plate cannot give the prefix more freedom. If the first gap needs the dot below, the entire prefix must reach its dots. If it needs the plus below, reaching that plus from elsewhere also forces dots on every deeper plate at arrival. If that plus was already there, we can cross right away. Any preparations deeper down can instead be made at the next tick with the same freedom. The last gap going home or out always needs dots, since m is odd. This proves the recursive choice by induction on the number of plates. A bottom stroke needs only one move. An exit continues through the last tick. At home, leaving a top plate in place imposes no restriction on the next one.

## Checking an unfamiliar position

In the [end reader](https://lukacslacko.github.io/exp_puzzle/#reader), choose **Enter your position**. Enter one digit per plate from the bottom, counting from the plus. Use a dash for a removed plate. The rings show which gaps to read. To compare the two goals without moving a piece, switch between **Open** and **Close**. In the 3D player use **Reverse here** to keep the same position. **Read these marks** loads the last complete stop.

At **3010** the reader gives 39 steps to open and 12 to close. Try the bottom plate to reach **0010**. The two counts become 40 and 13. Either restoring the bottom dot immediately or sliding plate 3 first is optimal for opening from there. A detour need not be undone immediately.

The reader computes both distances by building up prefixes. Keep the cost to bring the highest plate of each prefix to each end, the cost to close the whole prefix, and the full return cost R defined below. The last gap always requires the dot. With an odd number g of gaps left, first prepare the dot below, then pay for g gap crossings and g−1 full returns. With even positive g, prepare the plus and then the dot below, then pay for g gap crossings and g−2 full returns. If the plus below was already there, preparing the dot uses the actual positions of all deeper plates. Otherwise that second preparation costs one full return. Once the top reaches home from elsewhere the deeper plates are all at their dots. This gives the total closing cost too.

[Independent graph searches](tests/marks.py) checked the recommended move, the movable plates and both distances across 625,094 legal tick positions for 2 to 8 plates in both families. These distances count one-piece motions on the ideal tracks, including taking every plate off. A partly removed stack in the reader assumes the loose plates are available to reinsert. Clearances can allow small extra motions in plastic.

## Why nothing can sneak out

For the mathematical version set fit and play to zero and keep the 0.5 mm gap between decks. Consider n ≥ 2. At each end of the wide plate there is a longitudinal dovetail. A positive length of exact engagement fixes all relative motions except translation along the track. For instance, take two interior transverse sections in the overlap. In a sufficiently small neighbourhood the male prism fills the female cross section. A tilt would require a larger oblique section, and the trapezoid has no continuous in-plane symmetry. The two flanks and floor alone already trap the key in the narrowing socket.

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

The [proof with clearance](CROSS-PLAY.md) gives the same minima for two to six plates using the marked CAD dimensions, including free rotation and a fixed stand. It uses a separate calculation. Slicing alone cannot establish what happens with real manufacturing errors.

## Reproduce

From the repository root, using Python 3.11 in a virtual environment:

    python -m pip install -r requirements.txt
    python -m puzzle.moves
    python -m puzzle.cross
    python -m puzzle.check
    python -m puzzle.labels
    python -c "from puzzle.moves import solution; print([(i+1, t) for i,t in solution(3)])"

Station 0 is home. Each unit is 6 mm toward the exit. The test in puzzle.check uses numerical boolean intersections with the prisms swept by forward-facing triangles. It also checks blocked attempts and ideal fits. The breadth-first search in puzzle.moves is an independent check on the recurrence for small instances.

Related mechanisms include [Ziggurat](https://puzzles.schwandtner.info/compendium/printview.html#CR234), [Rainbow Drawers](https://puzzles.schwandtner.info/compendium/printview.html#CR270) and Zigguflat by Bram Cohen and collaborators. Their results motivated the comparison. The solids here were constructed from the pair relation above. No priority claim is intended.
