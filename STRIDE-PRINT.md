# Two shuttles · Prototype instructions

[Interactive assembly and tooth detail](https://lukacslacko.github.io/exp_puzzle/stride.html) · [Geometry and proof](https://github.com/lukacslacko/exp_puzzle/blob/main/STRIDE.md)

Try **k = 1** first. Print A, B, case, head and X once each. Keep all five for the next size. Add Y for k = 2 and a second X for k = 3. Every further addition alternates Y, X. The case stays the same. Contrast between A and B helps.

|k|X copies|Y copies|Total pieces|PLA|Time|Ideal route|STL shortcut|
|---:|---:|---:|---:|---:|---:|---:|---:|
|1|1|0|5|69 g|4 h 07|30|28|
|2|1|1|6|84 g|4 h 48|56|46|
|3|2|1|7|98 g|5 h 30|202|92|
|4|2|2|8|113 g|6 h 11|24,588|180|

Counts are steps in example disassemblies, not optima. Offline estimates sum separate slices on a Bambu Lab A1 with a 0.4 mm nozzle, 0.16 mm layers, 15% infill, support enabled and a 4 mm brim. No physical print has been tested. Warping, cleaning the case, retaining the lower slides by hand and manipulating the shuttles independently may be difficult. Try the small size before committing more material.

## Print checks

Use the supplied millimetre orientations. A lies flat. The case prints on its long side. Preview support access, especially in the case. Remove brim, strands and support from all recesses, the latch, dovetail throats, posts and tooth. The guides have 0.20 mm of added allowance and the cam and slot have 0.30 mm of horizontal allowance on the cut faces. Test B sliding in the long upper socket before assembling. Keep each slide straight and unload the rails if a part binds.

## Which way is up?

Hold the case with its long B socket above the yellow plate, open end pointing to the right (+X). The two thin shelves that sandwich A are toward you (−Y). The green head slides away from you (+Y). X and Y in filenames name the axis of travel. These parts are mirror images. Their flat square pins point up. Their tall projecting rails are on the far side of the crossing deck, toward +Y on X and +X on Y.

Number slides from Q0 at the bottom to Qk at the head. Immediately below the head is X, then Y, then X, and so on. The drawing in the viewer can be rotated. Hide the case to see the posts and the teeth.

## First assembly

1. Use the viewer in **Assemble** mode. In the case frame, line up the bottom slide, then each one above it. The X slides enter from the left and the Y slides from the front. Lead with the open mouth of the underside recess. Each square pin feeds into the next recess. The tall dovetail fits two decks higher. The case supplies the sockets for the head and the X directly under it. A loose deck may need hand support until its matching socket is present.
2. Start the slides at their open settings. In the ideal demonstration the values from Q0 upwards are 12, 8, 4 and 1 mm, stopping when you reach the head. A value measures the slide's centre offset along its own axis. For example, the 40 mm ends of the X deck at +12 are at −8 and +32 relative to the centre of its 40 mm socket. For the STL route, the corresponding values are 12, 8.30, 4.60 and 1.75 mm. Use the lists as a guide to which part moves. Real play determines where the stops are.
3. At the right side of the case, put the square tooth of B into the open edge of the slot of A. The dovetail of B points up. With both shuttles still outside, the tooth can enter through the wide end. Align the rear edge of A with the two green stops as shown. Slide the pair leftward, catching the key of B in the overhead socket and A between the thin shelves. Once engaged, alternate A and B. For an easier setup you can push them together. That uses simultaneous motion outside the one-piece rule.
4. Seat B at its left stop. Bring A toward you against the rear stop. Slide the head toward you until its latch stands in front of B. Return the slides below it in order down to the bottom. The head and all intermediate slides start at −8. Leave Q0 at −6, halfway along its initial 4 mm of free travel.

## Disassemble

Keep the case still. Take Q0 to the opposite end, then advance Q1 and so on up to the head. Shift A away from you, up to the two green stops. Slide B right until the tooth hits the slope. Hold B still and slide A right until the tooth hits the straight edge. Repeat. If both go together the effect disappears. A real copy may admit additional shortcuts from tilt or play.

Once clear of the case and posts, shift A away from you to free the tooth through the open edge. Remove B. Pull the head toward you, then X to the left, Y toward you and so on. Support the remaining decks as each guide goes away. The route in the viewer keeps the shuttles aligned for a full 96 mm so the same motion is easy to compare at all sizes.

## Reading the lists

Each CSV row moves one piece. The X and Y columns give its final displacement in millimetres from its zero pose. A blank coordinate with an out action means full removal. For A the reference is the middle of its straight 72 mm edge at the two green posts. For B it is the centre of the 52 mm body along X. In assembly A enters through the slot mouth at the right and then makes its first catch-up in the same step. The ideal and STL routes are separate. At k ≥ 4, extra play is larger than the exact stride. Use the STL route for a physical copy.
