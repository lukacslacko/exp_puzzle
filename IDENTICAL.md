# One shape for the stand and all the plates

Print **identical.stl** several times. Use one copy as the fixed piece. Its crossbar fits a straight socket in plate 1. Each higher plate is guided by the rails two layers down and reads the small pin on the plate one layer down.

![An underside with three zigzag grooves and one straight red guide, beside the top of the very same part](docs/img/identical-pair.png)

The three grooves on the underside are coloured by section count in the illustration. The straight socket is red. Every physical plate can be printed in a single colour.

## Before printing a full set

The optional **sample-bar.stl** and **sample-socket.stl** isolate the first joint. Print one of each. Feed the flared bar lengthwise into the straight slot. Its pin runs in the central recess. Clear support and brim residue before testing. The bar should slide the full length without pulling free across the slot. The [outer rails](FIT.md) have a separate sample. Neither sample is used in the puzzle.

![Bar with central pin aligned with the straight socket](docs/img/sample-bar.png)

All supplied orientations are print orientations. The 195 × 84 mm plate stands on its end for printing with a 195 × 26.5 mm footprint. Check supports below the crossbar and pin and inside the grooves. Use a brim. The 1 mm ribs, 1.5 × 2.5 mm pin and long rails need careful cleanup. The nominal allowance is 0.20 mm on the guides and 0.25 mm per channel side.

Offline estimates are for a Bambu A1 profile with 0.4 mm nozzle, 0.16 mm layers, 15% infill, support and a 4 mm brim. A full plate uses about 60 g of PLA and takes 2 h 58. The bar and socket together use 5.7 g and take 43 minutes. Sliced without warnings. No physical print has been tested. Warping, wear, a loose fit or excessive tilt could affect the result.

## How to put it together

The fixed copy is **0**, not counted in the move lists. The lowest moving plate is **1**. A plate points along its sliding direction towards the exit, from the end where the three channels open towards the opposite end. All pins face up.

1. Place copy 0 pointing east, with the three mouths facing west. The **midpoint of its west edge** is the origin of the entire stack. This puts its central pin 42 mm east of the origin.
2. Choose a row below. Plate 1 points north. Feed its straight socket onto the crossbar of 0 from the north, mouths first. Stop when its centre is at the row's far offset along the north axis. This may be south of the origin.
3. Plate 2 points west. Slide its feet into the two rails of copy 0 from the west. Its chosen groove must accept plate 1's pin. Each further plate turns another 90° counterclockwise as seen from above. Its feet engage the rails two layers down. Use the same row for every plate.
4. Insert each plate to **far** along its own exit axis. On the final insertion continue in the same step to **far minus 3 mm**. Follow the assembly list for that setting and number of moving plates. Station 0 is home. The stand is offset, so measure all signed stops from the common origin, **not** from the base pin.
5. For disassembly run the reverse list. The last stroke of the top piece continues straight out. Support the offset base and any departing plate. Avoid flexing or forcing the thin parts. To change setting, take the stack apart first.

|Setting|Sections|Home|Far|2 moving|3 moving|4 moving|5 moving|
|---:|---:|---:|---:|---:|---:|---:|---:|
|1|3|−30 mm|−21 mm|7|21|51|113|
|2|5|−16.5 mm|−1.5 mm|11|53|223|905|
|3|9|3 mm|30 mm|19|165|1,335|10,697|

![First three copies in a spread view. Plate 1 takes the crossbar of 0 and the feet of plate 2 take both rails of 0.](docs/img/identical-start.png)

## What changes in the proof

In the [selectable plate](SELECTOR.md) the two initial guide pairs live in a separate stand. Here one copy replaces both. Each plate has half length 42, rail centres at transverse ±92, half span 97.5 and pitch 9 mm. The three working intervals are as above. The guide between copy 0 and plate 1 runs along the entire underside of 1 at transverse −42. It is disjoint from the working channels. The corresponding male part has half length 18 along the guiding direction. Every other plate's bar has room under the central recess in the plate above. Only the pin reaches up into a working track.

**Straight guide.** Use exact fits in [the CAD](puzzle/identical.py). In transverse coordinates y,z relative to the centre of the socket and the top of the lower deck, the two male flanks satisfy ±y−z = 1.5, for 0.5 ≤ z ≤ 2.5. The shoulders touch a horizontal ceiling at 2.5. Let x run along the slot. For a first-order rigid velocity write

    U_y = t_y + ω_z x − ω_x z,         U_z = t_z + ω_x y − ω_y x.

At symmetric side contacts ±U_y−U_z ≤ 0. Adding gives t_z−ω_y x ≥ 0. At opposite shoulders with y = ±3.5, U_z ≤ 0, forcing t_z−ω_y x ≤ −3.5|ω_x|. At two distinct interior x coordinates these conditions kill every non-axial velocity. As in [the rail argument](RELIEF.md#3-how-sensitive-is-the-result), normalize any putative transverse departures by their size, after removing axial translation. A limiting unit velocity would contradict these inequalities. This also gives an O(ε) error near alignment for uniform insets.

The shortest bar overlap with plate 1 is 42−30+18 = 30 mm. For the two outer rails the overlap of copy 0 and plate 2 is at least 84−42−30 = 12 mm. Later rail pairs retain at least 24 mm. Legs start at 86.5, outside the maximum intervening reach of 42+42 = 84. Three layers up even the lowest foot is at 6, above the pin at 5.5. The two perpendicular guides prevent moving copy 0 alone. The special slot stays engaged until after the first top exit stroke. Every lower pin stays in its selected groove by the same continuation argument as [the two-shape version](SELECTOR.md#counts-for-ideal-fits).

Only the bottom plate can start. Choosing a solved position just inside this first slide gives a two-sided local freedom. The zigzags impose exactly the same alternating end demands and the same minimum as the two-shape selector. The displayed counts include all removals to arbitrarily distant placements. At any one printed setting growth in the number of copies is exponential. The [clearance test](TRACK-PLAY.md#4-one-shape-including-the-base) states a sufficient angular condition for the supplied play.

## One fixed shape for the unlimited construction

This last variation uses infinitely fine detail. Keep the outside, the bar and the starter socket with exact fits. Remove the viewing holes. Replace the little rectangular pin on the bar with a square pyramid rising from z = 2.5 to 5.5, half width 3 at its base. The base fits on the bar of half width 4. In the straight socket, open the bypass above z = 2.5 to half width 3. The shoulder contacts at y = ±3.5 remain.

As in [the position count](POSITIONS.md), put track j in Iⱼ × Iⱼ with mⱼ = 2^j+1 sections. Use the first three intervals from the setup table. For j ≥ 4 put

    Lⱼ = −20 + 6/(j−1),       Hⱼ = Lⱼ + 3/[j(j−1)].

These disjoint intervals lie in the gap between the first two settings. Include the limiting exit ray at u = −20. Transfer the centreline set by (X,Y) = (−v,−u). For |Y| ≤ 35 use the underside height, in lower-deck coordinates,

    5.5 − min(2.75, distance in maximum norm to the transferred set).

Outside that strip keep the normal side regions and the straight socket. The pyramid fits precisely on the tracks by the [distance test](RELIEF.md#1-encode-all-the-interfaces-on-the-same-pair-of-faces). Every ordinary crossbar stays within |Y| ≤ 34 and below that ceiling. The pyramid stays within |Y| ≤ 33. At the starter the bar and pyramid instead use the straight socket. There is a connected full layer above the shaped recess, and all protrusions meet the rest of the plate across full faces.

Take **k+2 copies of this one shape**, designate one the base and use setting k at every active interface. The full count, pose-product ratio and recursion in [POSITIONS.md](POSITIONS.md#choosing-the-size-and-counting-steps) are unchanged. In particular S ∼ 2 · 2^(k²), including the k removals after the first. The smallest pitch for k ≥ 4 is 3/[k(k−1)(2^k+1)] mm. The [inset argument](RELIEF.md#3-how-sensitive-is-the-result) applies with the additional starter guide proved above, using a bootstrap of |u| ≤ 30.5 for moving plates. Thus ε ≤ c · 2^(−k)/k⁴ suffices to retain the order for some fixed positive c. This statement gives no numerical printer tolerance.

The one-shape infinite model uses infinitely many channels on a single continuous height graph. The three printed grooves are its finite, flat-pin demonstration. No finite STL implements the infinite surface.

## Reproduce

Run `python -m puzzle.identical` for the working plate and small joint test. The checks include full three-dimensional sweeps, the starter joint, blocked lifts and transverse pushes, open exits, both fits and mesh connectivity. Run `python -m puzzle.identical_pack` for the two archives.
