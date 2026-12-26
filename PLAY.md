# Clearance in the four open frames

For the four [open-frame designs](SCALE.md), the counts **7, 53, 1,335 and 149,129** still hold with the actual design clearances if the stand stays fixed and the moving plates translate freely, even off axis. The result extends to a small amount of rotation. The following is a sufficient condition. Whether the printed rails themselves enforce it is open.

## Assumptions

Use the pre-export solid dimensions, including 0.2 mm rail allowance and 0.4 mm per side of each pin. Ignore numerical STL rounding, deformation and manufacturing errors. Start at the prescribed nominal home positions. Let m be 3, 5, 9 or 17 and take 2, 3, 4 or 5 moving plates respectively. Put a = 3m, half length l = a+6 and half span w = 6m+19.5. Use the centre of each plate's top deck face as reference, at zero in its CAD coordinates. Its translation relative to the zero pose has axial component u, transverse component p and vertical error e, resolved along the original axes of that plate.

Before the top plate first reaches u = a−3, allow any rotation that displaces vectors of length at most

    ρ = √(l²+w²+20²)

by at most 0.10 mm, i.e. 2ρ sin(angle/2) ≤ 0.10. On the 147 mm model this permits about 0.069°. This bound on rotation alone is quite small. Translations are unrestricted.

When expressing a point on one plate in another's frame, the error from ignoring both rotations is at most 0.20 mm, provided the point and its nominal image are within the respective radius ρ. Indeed first compare the moving point with the one from pure translation. Then apply the inverse rotation of the receiving plate to that difference, preserving its norm. The inverse rotation also changes the nominal image by at most 0.10. All sample points below fit the stated balls.

## The guide error stays bounded

Work up to the first final-gate crossing. As a bootstrap assume |u| ≤ a+3 for every plate, a transverse difference of at most 0.7 mm across each engaged rail pair, and a vertical difference s between −0.6 and +1.2 mm. These bounds hold at the start. Strict improvements below rule out a first departure.

The nominal axial overlap of two mating guides is at least 2l−2(a+3) = 6 mm. Sample the two outer bottom corners of a single male dovetail at the midpoint of the overlap, far from the open ends. Their nominal heights relative to the receiving deck are −3+s. Their nominal transverse positions relative to the socket centre are the transverse offset plus or minus 3.2. These samples remain inside the outer envelope of the 11 mm wide rail strip even with the two rotation errors. The material of the rail forces them into the socket. Using surface points is valid by taking limits of interior points.

The female floor is at −3.2 and its half width there is 3.4. Thus s ≥ −0.4 and the transverse difference is at most 0.4 in magnitude. At height z between −3.2 and 0 its half width is 1.9−(15/32)z. The actual corners are at least 6.0 apart transversely and at height at least −3.2+s. Consequently

    3.0 ≤ 3.4 − (15/32)s,       s ≤ 64/75.

The stand provides the first two sockets. Follow either chain for at most three joints to get |p| ≤ 1.2 mm. For neighbouring plates the two chains have at most three and two links, giving |eᵢ−eᵢ₊₁| ≤ 3·64/75 + 2·0.4 = 3.36 mm.

## The pin still has to take every turn

For consecutive axial coordinates u,v the nominal pin centre in the upper plate is (−v+λ,−u+μ), with |λ| and |μ| at most 1.2 from the transverse shifts just bounded. Relative to the lower deck the pin reaches from 0 to 4.5 in height. The upper channel occupies heights 0.5 to 5.15 before vertical errors. There is a horizontal section of the pin whose nominal height relative to the lower deck, corrected by eᵢ−eᵢ₊₁, lies between 0.8 and 4.85. This follows even at ±3.36. After the 0.20 rotation error it is still within the channel depth.

The square pin extends 1.6 mm from its centre in both directions. Use sample offsets of ±1 mm along one in-plane axis and zero along the other. They remain inside the central web, since all coordinates have magnitude at most a+3+1.2+1+0.2 = a+5.4, short of a+6. Therefore they must lie in the channel in plan. Observation windows are confined to its existing footprint. The channel reaches only to ±(a+2) in the transverse coordinate and to a+2 toward its closed axial end. The outward sample forces

    |u| ≤ a+2.4,       v ≥ −a−2.4.

This improves both bounds on every lower plate, and the negative bound on the top plate. Its positive motion is still limited by the first crossing under consideration. This closes the bootstrap.

Now take any of the m midpoint events

    v = −a+3+6j,       j = 0, …, m−1.

Choose pin samples offset by −λ along the upper plate's X axis and by ±1 along its Y axis in the unrotated projection. These are available inside the square. In X they land within 0.20 of the midpoint between two long runs. The runs have half width 2 and centres 6 apart. Both samples must therefore be in the short connecting run. In Y this forces u within 2.4 of +a for even j and of −a for odd j.

## Counting

Call u < −a+3 low and u > a−3 high. The previous plate is strictly high, low, high, … at successive midpoints. To traverse a level, select those midpoint crossings in order. Each takes a distinct move of this plate, because only one body moves and the previous plate must change ends in between. Stops or reversals cannot help. In either direction each of the m−1 intervening trips must cross all its own midpoints. In the first trip from home, a high previous plate must also be prepared before the first crossing.

This gives the same lower recurrence as [the exact channels](CROSS.md), up to the first top crossing of a−3. Every other plate is still captive then and must move again to escape. The nominal centred path in the wider slots attains that count. No angle restriction is needed after that crossing.

Run `python tests/play.py` for arithmetic checks, including the available pin section and angle limits. The checks do not replace the first-exit proof.
