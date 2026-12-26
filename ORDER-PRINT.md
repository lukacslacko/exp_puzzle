# Straight and parabolic cams · Print guide

[Simulator](https://lukacslacko.github.io/exp_puzzle/order.html) · [Count and geometry](https://github.com/lukacslacko/exp_puzzle/blob/main/ORDER.md)

These are alternate slides for the two shuttles. Keep the case, A and B. Use only the **order** slides and heads in this set. L means a linear wall, P a parabolic wall made from 0.25 mm chords. The housing and shuttles are included. Every cam uses a 0.30 mm allowance, the tooth has 0.30 mm on each side and the guides have 0.20 mm of added allowance. These are demonstrations of how clearance changes the answer. They do not enforce the ideal counts.

## Choose a stack

The letters run **bottom to top**, starting just above the input. Q0 always uses the L underside. It has no lower pin so its wall is inactive. All the other slides, including the head, supply one letter each. Use the head only at the top. X and Y in filenames denote the direction of travel. They are mirror images. The XYZ coordinates follow the same convention as the enclosed shuttle guide.

Print one each of stride-case, stride-A and stride-B. Add the slides in one row. Each entry in the slide list needs one copy of the corresponding order file. For example X-P means order-X-P.stl. A repeated entry needs two copies.

|Word|Q0 … head|Total pieces|PLA|STL route|Ideal route|
|---|---|---:|---:|---:|---:|
|P|X-L, head-P|5|69 g|34|38|
|PL|Y-L, X-P, head-L|6|84 g|122|264|
|LLL|X-L, Y-L, X-L, head-L|7|98 g|210|8,202|
|LLPL|Y-L, X-L, Y-L, X-P, head-L|8|113 g|218|1,048,588|

Start with P. For another short comparison, use LP with Y-L, X-L and head-P. The LP ideal stride is 0.09375 mm, while PL gives 0.75 mm. Use the actual list for each order. The counts above refer to an aligned 96 mm route including withdrawal. They are upper bounds. The [LLPL proof](https://github.com/lukacslacko/exp_puzzle/blob/main/ORDER.md) gives a separate lower bound of 43,551 for the exact mechanism.

## Assemble and use

Read the included shuttle guide for part orientation, support removal, insertion directions and the final withdrawal. Its table, cam counts and numerical settings are for the six-shape version. For this set use **parts.csv** and **moves/** instead. Every order of length one to four has its own row in parts.csv, with the full filename for each slide, set points and step count for the printed route.

* The stops above the input rise to the values in parts.csv. Offsets measure the centre of a slide relative to its socket along X or Y. L passes one eighth of its input, P follows the sampled parabola, and both add the cam allowance.
* Follow moves/WORD-assemble.csv towards home. The fixed case has its B socket on top, open to the right. Insert the slides from the bottom up, with all square pins raised. Insert A and B on the right, one at a time as in the simulator. The loose lower slides may need hand support.
* From home use moves/WORD-disassemble.csv. Each row moves one piece. The active shuttles take turns until clear of the case. The final catch-up of A continues into its withdrawal. Moving both together bypasses the intended effect.

The files are in millimetres and oriented for printing. Retain the supplied orientations, check supports and clear the dovetails and pin passages. Slicer estimates use the A1, 0.4 mm nozzle, 0.16 mm layers, 15% infill, support enabled and 4 mm brim. A slide takes about 41 minutes and a head 44 minutes. All nine meshes passed offline slicing. There has been no physical print test. Rail clearance, tilt, wear and the ability to hold the pieces still during a turn need testing.
