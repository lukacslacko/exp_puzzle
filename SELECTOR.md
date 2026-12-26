# Choosing a groove during assembly

Print one stand and several copies of **one plate**. Choose a groove and use that same groove at every interface. With the larger set, two plates on the first setting need 7 steps, three on the second need 53, four on the third need 1,335 and five on the fourth need 149,129. You can also keep the plate count fixed and change the groove.

![Underside of the smaller plate. The 3, 5 and 9 section tracks are coloured teal, orange and purple.](docs/img/selector-tracks.png)

## Choose a print set

|Set|Stand|Per plate|Four plates and stand|Station pitch|
|---|---:|---:|---:|---:|
|157 mm, 3 settings|34.0 g · 66 min|45.2 g · 136 min|215 g · 10 h 10|3 mm|
|245 mm, 4 settings|55.1 g · 102 min|99.2 g · 288 min|452 g · 20 h 54|2.75 mm|

Estimates from offline slicing with a Bambu A1 profile, 0.4 mm nozzle, 0.16 mm layers, 15% infill, support and a 4 mm brim. A fifth plate on the large set brings it to 551 g and about 25 h 42. The smaller plate has a 1.5 × 2.5 mm pin. The larger one has a 1.25 × 2 mm pin. Both have 1 mm ribs. The rail allowance is 0.20 mm and the clearance on each side of a pin is 0.25 mm.

Start with the 157 mm set and two plates. Use the supplied print orientation. Check supports under the pin, in the slots and in the dovetails. Remove the brim and clear the channels before assembly. For the 245 mm set, manually centre the parts on a 256 mm bed, checking the brim. No physical print has been tested. Warping, rough surfaces, fragile walls and the possibility of jumping the tracks remain open. The [small rail sample](FIT.md) uses the same dovetail profile.

## Assembly

Pick one row and one size. The images use colour to distinguish grooves. All the grooves are cut in every moving piece of the chosen set. The arrows give signed offsets **along each plate's own exit axis**, relative to the stand centre.

|Setting|Sections|157 mm home → far|245 mm home → far|
|---:|---:|---:|---:|
|1|3|−30 → −21|−52 → −43.75|
|2|5|−16.5 → −1.5|−40.25 → −26.5|
|3|9|3 → 30|−23 → 1.75|
|4|17|—|5.25 → 52|

![The large plate also has a red fourth groove](docs/img/selector-four.png)

1. Hold the stand with the two pairs of rails facing up. All pins point up. On a plate the exit direction runs along its rails, from the channel mouths towards the closed end. The first plate uses the lower rails of the stand. Each next plate is turned 90° counterclockwise as seen from above.
2. Start with the first plate. Feed each one in, channel mouths first. Stop when its centre is at **far** in the selected row. This puts the pin in line with the chosen mouth of the next plate. Negative offsets place the centre behind the stand centre in the direction opposite to exit.
3. On the final insertion, continue to the station immediately before far, in the same move. Follow the assembly CSV to bring all plates to home. Use the list for your setting and number of moving plates, numbered from the bottom. Station zero means home. Millimetre coordinates are measured from the stand centre, independent of station numbering.
4. To take it apart, follow the disassembly list. The last stroke of the top plate continues straight out. The remaining plates each leave in one stroke. To change setting, take the stack apart first. A blocked pin should never be forced past a ridge.

## Counts for ideal fits

|Moving plates|3 sections|5 sections|9 sections|17 sections|
|---:|---:|---:|---:|---:|
|2|7|11|19|35|
|3|21|53|165|581|
|4|51|223|1,335|9,319|
|5|113|905|10,697|149,129|

Each setting implements the [crossed-plate recursion](CROSS.md#counting-steps-without-assuming-detents). The pin below projects to (−v,−u) in the plate above, where u and v are the two signed offsets. If both offsets are in the same row of the table, both run over the same interval [L,H]. There is one full horizontal run for each of the m sections, followed by a short vertical move at alternating ends. The final section runs straight out at u = H. The swept rectangular pin has a positive rib between runs. Its exact position is constrained to the centreline by the [pin argument](BANDS.md#why-the-product-has-a-square-exponent). The other grooves are separated even at the open edge.

Before the first removal every nominal offset has magnitude at most 30 or 52 mm respectively. The rail half lengths are 36 or 58 mm. At least 12 mm of dovetail overlap remains on both chains. Their inner leg edges are at 67.5 and 111.5 mm, clear of the intervening plate reaching 66 and 110 mm. The prismatic contact argument in [RELIEF.md](RELIEF.md#3-how-sensitive-is-the-result) applies. In particular there is one local degree of freedom at home. If desired, choose a point just inside the first bottom slide for motion in both directions. The stand engages perpendicular guides and cannot move alone while both first plates are held.

The [clearance check](TRACK-PLAY.md) extends the counts to off-axis translation with the supplied allowances and a small rotation bound. This is a sufficient condition. It does not show that unconstrained physical copies enforce that bound.

The 3- and 4-setting sets each have a finite menu. At any one setting adding plates produces ordinary exponential growth. The [ideal infinite menu](POSITIONS.md) gives a single fixed pair of shapes with the square exponent and almost the fewest possible distinct working stops.

## Reproduce

Run `python -m puzzle.selector` for the two CAD sets, continuous sweep checks, blocked moves and station searches. Run `python -m puzzle.selector_pack` for the archives. The number of sections is m = 2^j + 1 in setting j.
