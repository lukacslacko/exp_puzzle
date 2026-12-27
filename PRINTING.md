# Print notes

The [interactive site](https://lukacslacko.github.io/exp_puzzle/) can play in either direction and export station-by-station instructions. Select **Assemble** before downloading a CSV to start with loose parts. The print packs include both directions for two, three, four and five moving parts. One step can include the entire motion from far away to the first stop. The stand has no move number.

A [16 mm rail sample](FIT.md) checks the two mating profiles. [Download the sample ZIP](https://lukacslacko.github.io/exp_puzzle/files/fit.zip). The slicer estimated 2.04 g for one runner and 0.97 g for the socket, about 18 minutes total when sliced separately.

Start with the three-section crossed plates. Print one stand and two plates. A correct fit lets the lower plate traverse its full stroke freely at home. The upper one should advance only when the lower pin is at the correct end. If a part sticks, check for remaining support, first-layer expansion and rough faces before changing dimensions. Do not bend or lever the cantilevered parts.

## Short returns

The [triangle-marked plates](SHORT.md) use the matching stand in the table below. The three-section plate took 16.5 g and 50 min in the offline check, the five-section plate 26.5 g and 74 min. Use a single type of plate throughout a stack. Both profiles passed the same checks as the originals.

## Puzzles with a quadratic exponent

* [Identical copies](IDENTICAL.md) use a 195 mm plate with a straight starter socket. Try the [5.7 g sample pair](https://lukacslacko.github.io/exp_puzzle/files/sample-bar.zip) before printing full copies.
* [Selectable grooves](SELECTOR.md) use the same setting throughout the stack. Start with two plates and the 157 mm stand.
* [Nested tracks](BANDS.md) use the same rails as the sample. Choose the 113 mm set for 57 steps or 245 mm for 1,659. Each set has one plate file and one stand file.
* [Open frames](SCALE.md) use a different stand and plate for each size. Four pairs are available.
* [Straight and parabolic profiles](ORDER-PRINT.md) provide 30 short orders for the same case and shuttles.
* [Two shuttles](STRIDE-PRINT.md) use a separate set of parts and steeper clearance requirements. A shortcut is known with the nominal allowances in those files.

Follow the linked guides for estimates, print orientations and clearance assumptions. The figures for these families are separate from the table below.

## Slicer estimates per part

Offline Bambu Studio 02.09.01.70 on macOS, using the Bambu Lab A1 0.4 mm nozzle profile, 0.16 mm Optimal, Bambu PLA Basic, two walls, 15% infill, 0.20 mm first layer, automatic tree supports enabled and a 4 mm outside brim. Each STL was sliced separately in its supplied orientation. Estimates depend on profile and printer. No physical print has been tested. The table gives rounded material and time estimates, not measured performance.

|Design|Part|Quantity for n moving parts|PLA|Estimated time|
|---|---|---|---:|---:|
|[Crossed plates](CROSS.md)|cross-stand|1|23.1 g|38 min|
||cross-plate|n|16.6 g|50 min|
|[Five sections](CROSS.md)|five-stand|1|37.7 g|54 min|
||five-plate|n|26.9 g|76 min|
|[Two-centre fan](FAN.md)|fan-stand|1|16.9 g|31 min|
||fan-blade|n|21.1 g|50 min|
|[Offset stack](MONO.md)|mono|n+1|24.8 g|67 min|
|[Cantilever staircase](STAIR.md)|stair-stand|1|27.2 g|51 min|
||stair-x|ceil(n/2)|17.2 g|47 min|
||stair-y|floor(n/2)|17.1 g|47 min|

[Reproduce the slicing check](tests/slice.py) on a Mac with Bambu Studio installed at the default path. All ten full-size STLs and the two sample STLs were accepted, with empty per-plate warning fields. Automatic support was generated on all moving shapes and on the stair stand. Inspect support placement before printing. In particular, keep the sockets and blind grooves accessible for cleanup. The local check stores profiles and toolpaths only in an ignored directory. No machine code is distributed.

## Tolerances

The mathematical ideal uses exact fits to restrict motion to one dimension. The STL edition has independent play at every joint. Off-axis play can accumulate and defeat a lock even if each part is individually within tolerance. The small test is useful for detecting both binding and bypasses.

* Straight slides print on end. Check underside slot roofs and the peg. The fan blade prints groove down, with the peg pointing upward. The stand always prints flat.
* The units are millimetres. Use matching parts from a single row family. The 3- and 5-section plates use different stands. A constant scale factor changes clearances too.
* Use the material and support strategy you normally use for mating sliding parts. All settings above describe the offline check. They are not a printer-independent recipe.
* The exact [squaring gate](THEORY.md) is for analysis only. It has no print pack.
