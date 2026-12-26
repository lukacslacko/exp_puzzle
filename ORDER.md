# A quadratic exponent from a straight line and a parabola

Use the [two shuttles](STRIDE.md) and change only the walls of the cam recesses. All surfaces in this variant are planes or pieces of a parabolic cylinder. The catalogue is finite and independent of size. The order of the pieces matters.

In a stack of k active cams there are N = k+4 pieces including the fixed case. For **every** k ≥ 1 we can order the cams to leave exactly

    δ = 12 / 2^(k²) mm

of ideal aligned stride. The minimum single-piece disassembly length is Θ(2^(k²)). Using just parabolic cams in the same machine gives the double exponential instead. The [print guide](ORDER-PRINT.md) includes the much shorter routes admitted by the supplied clearance.

**Counting every piece.** With the very same catalogue, a different order realizes **Θ(2^(N²))** for every N ≥ 13, even including the housing, both shuttles and the input in N. The variant below also works for the number of moving pieces. No size-dependent machining is needed.

## What changes at each cam?

Take an incoming travel allowance x between 0 and 12 mm. A cam is a slide with a recess in its underside. The lower slide's square pin runs along the wall. The wall sets the maximum for the next slide.

|Cam|Wall on the positive branch|If x = 12 / 2^e, the new exponent is|
|---|---|---|
|L, straight|x / 8|e + 3|
|P, parabolic|x² / 24|2e + 1|

Here x denotes the numerical value in millimetres. The bottom input is 12, so e starts at 0. For the word LLPL, read from bottom to top, the exponents are 0 → 3 → 6 → 13 → 16. The allowed travel is 12 → 1.5 → 0.1875 → 0.00146484375 → 0.00018310546875 mm. This is the k = 4 square-exponent example.

The order PL produces 6 and then 0.75 mm. The reverse order LP produces 1.5 and then 0.09375 mm. The same number of the two kinds of wall suffices for both.

### Why the double exponential?

Measure the inverse allowance in units of 24 mm. It starts at 24/12 = 2. A P cam squares this ratio, so the ratios are

    2 → 4 → 16 → 256 → 65,536 → 4,294,967,296 → …

After k applications the ratio is 2^(2^k). The shuttles must cross a fixed distance, taking turns with at most a constant times this tiny allowance per move. The reciprocal is what counts turns. An all-L stack multiplies the reciprocal by 8 on each level. The mixed schedule puts the exponent between these two asymptotic rates.

|k|One square-exponent order|All L, exponent|Selected, exponent|All P, exponent|
|---:|---|---:|---:|---:|
|1|P|3|1|1|
|2|PL|6|4|3|
|3|LLL|9|9|7|
|4|LLPL|12|16|15|
|5|LLLLP|15|25|31|
|6|LLPLPL|18|36|63|
|8|LPLLPLPL|24|64|255|

For small counts the order of the three columns can change. Keeping the same symbol at each level gives one of the outside rates. To build the middle family, choose the order for the intended size before assembly.

## Why an order always exists

Track t = e+1. Start at t = 1. L adds 3, P doubles. Suppose s of the k letters are P. Each L with j copies of P still above it contributes 3·2^j. Thus the task is to write

    A = (k²+1−2^s)/3

as a sum of exactly k−s powers of two, each between 1 and p = 2^s. With cⱼ summands equal to 2^j, place cₛ copies of L, then P, then cₛ₋₁ copies of L, and so on, finishing with c₀ copies of L. This realizes e = k².

For a nonnegative integer A the minimum number of summands is

    floor(A/p) + number of 1 bits in (A mod p).

Merge equal powers below p to see minimality. Splitting any power bigger than 1 into two halves increases the count by one. Every count up to A is therefore attainable.

For k ≥ 20 choose s to be the first integer ≥ log₂ k of the needed parity. Use even s for a multiple of 3, odd otherwise. Powers of two alternate between 1 and 2 modulo 3, so A is integral. We have k ≤ p < 4k. Hence A ≥ k and the minimum number of summands is at most k/3+s. Since 3s < 3(log₂ k+2) < k, this minimum is below k−s. The last strict inequality on logarithms holds at 20 and the right side increases faster thereafter.

For k = 1 through 19 in order, valid choices of s are

    1, 1, 0, 1, 1, 2, 3, 3, 2, 3, 3, 4, 3, 3, 4, 3, 3, 4, 3.

The [algorithm](puzzle/order.py) takes the least feasible s and splits large powers first. It checks every length through 1,000 and compares the optimal number of parabolic cams to exhaustive enumeration through length 14. The argument above covers arbitrary k.

## Squaring the total piece count

Choose d = 3 to count the moving pieces, or d = 4 for all pieces. Replace k² by E = (k+d)² in the algorithm, still using exactly k cams. Thus A = (E+1−p)/3. For k ≥ 32 choose s ≥ log₂ k as before, with parity determined by k+d modulo 3. Again k ≤ p < 4k, A is integral and A ≥ k. The minimum number of powers in the sum is at most

    A/p + s ≤ (k+4)²/(3k) + s ≤ k/3 + 3 + s < k − s.

Indeed 3 + 2(log₂ k + 2) < 2k/3 at k = 32 and thereafter. For 9 ≤ k ≤ 31 take s = 4 when 3 divides k+d and s = 5 otherwise. Substitution in the elementary quotient and bit-count test above verifies these 46 cases.

For example, with nine cams and 13 pieces in total, **LPPLPLPLP** realizes

    e = 0 → 3 → 7 → 15 → 18 → 37 → 40 → 81 → 84 → 169.

In a shortest solution consecutive B moves merge. Thus a lower bound of M moves of B gives at least 2M−1 total steps. With the tilt estimate below and δ = 12 / 2^E this is at least

    (16 cos(0.08)/12) · 2^E − 1 > 2^E.

The explicit route has 16 · 2^E + 2k + 4 steps. This puts the true minimum between constant multiples of 2^E, with no linear shift in the chosen exponent. The [interactive calculation](https://lukacslacko.github.io/exp_puzzle/order.html?count=all#powers) displays all three conventions.

## From the wall profile to the number of moves

Use the dimensions and coordinates in [STRIDE.md](STRIDE.md#geometry-and-engagement). On [−8,−4] both cams have height −8. On [−4,0] both have height 2x. On [0,12] use L or P as above. Extend each constantly from 12 to 16. The four-unit pin covers [−v,4−v] × [u,u+4] in the upper frame. The monotone wall starts at −f(s), so the corner at (−v,u) enforces v ≤ f(u) and the other points fit whenever this holds in the working range.

The input, lower bounds, engagement, straight dovetails, rear wall and head latch are the same in both variants. All new f are nondecreasing, equal to the old profile at negative inputs, and at most 6 on [0,12]. Thus the [engagement argument](STRIDE.md#geometry-and-engagement) bounds every input by 12, then induction bounds each output by its value in the displayed order of evaluation. At home the same four-unit plateau leaves just one local degree of freedom. Advancing each slide to its bound is possible one at a time. Changing the cam wall inside the same open-sided recess leaves each interior connected.

There are nine shapes including the case, A, B, two possible heads and two possible walls for each of the X and Y slides. Q₀ uses the L wall of the correct orientation. Its own recess has no pin below and does not count as an active cam. With k+1 slides the total is N = k+4.

For δ ≤ 1/128 the [tilt bound](STRIDE.md#a-bound-that-survives-tilt) gives at least 8 cos(0.08)/δ moves of B before its first 8 mm. This lower bound does not require the shuttles to stay perfectly aligned. The [complete separation path](STRIDE.md#complete-separation) costs 2⌈96/δ⌉ + 2k + 4 steps. Substituting δ gives the claimed order, equivalently log₂ S = N²−8N+O(1). Substituting all P gives Θ(2^(2^k)), and all L gives Θ(8^k). This last design has only flat faces.

With LLPL the exact lower bound rounds up to **43,551** steps. The deliberately long 96 mm route takes 1,048,588. The matching print files admit a **218-step route**, already far below the exact lower bound. The nominal clearance, chords used to print P and possible tilt must be distinguished from the mathematical wall. The proof uses the analytic profiles, independent of the mesh checks.

Run `python -m puzzle.order` for the ordering, meshes, sweeps and blocked-move checks. All 30 orders of length one to four are tested with both fits. Display meshes use 0.25 mm chords for P. A convex parabola lies below its chords, so the ideal analytical route also fits the display approximation. The printed route uses the actual chords and allowances. The [semialgebraic length bound](LENGTH.md) explains why this family needs very small clearance for the square exponent to survive.
