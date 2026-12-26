# Prior art and open comparisons

The links below point to the authors or to descriptions. No third-party puzzle files, pictures or article text are included. Move counts from other sources use their own conventions.

## Superexponential results

* Oskar van Deventer's [Hyper Drawers video](https://www.youtube.com/watch?v=SXksL-Y1Wsw) poses the challenge. [The compendium entry](https://puzzles.schwandtner.info/compendium/printview.html#CR277) describes a growing maze and factorial-order work. Each level adds geometry.
* Oskar van Deventer and Hirokazu Iwasawa (Iwahiro) give a more recent answer for **tile swaps**. The official [2025 competition entry for Hypex](https://www.puzzleworld.org/DesignCompetition/2025/) reports 48 swaps to reverse five tiles and superexponential growth. [CR279, Hypex / Iwahswap](https://puzzles.schwandtner.info/compendium/printview.html#CR279) describes the control rod and the keyed sliders. See also [the video](https://youtu.be/3rFQOCd4fXE). These descriptions do not establish complete separation under single-rigid-body moves with a fixed catalogue.
* The compendium cites **Hyper-Exponential Puzzles**, [Cubism For Fun 127, July 2025, pp. 10–13](https://sicherman.net/cff-contents.html), by Oskar van Deventer, Hirokazu Iwasawa, Bram Cohen and Jaap Scherphuis, reference [25 in its bibliography](https://puzzles.schwandtner.info/compendium/references.html#25). I have not verified the full argument in that issue. In particular I would not infer a rate such as n! from small counts alone.
* [Hearn and Demaine, Theoretical Computer Science (2005)](https://erikdemaine.org/papers/NCL_TCS/) establish PSPACE-completeness results for sliding-block problems with simple pieces. Decision complexity alone does not give a superexponential shortest path or enforce the physical disassembly condition.

## Narrow gaps and separation

* B. Chazelle, T. Ottmann, E. Soisalon-Soininen and D. Wood, [The Complexity and Decidability of Separation, ICALP 1984, §3 and Fig. 3.1](https://www.cs.princeton.edu/~chazelle/pubs/ComplexDecidability.pdf#page=5), give a particularly relevant precedent. Two U-shaped planar pieces have to alternate through a narrow gap. Its width can force an arbitrarily high move count with fixed edge count. They study planar cardinal-direction moves. In [Two shuttles](STRIDE.md) the width comes from a stack of cams with a fixed catalogue and the argument allows full rigid motion. Their term “loose” refers to absence of certain directed contact cycles. It differs from a [uniform clearance throughout a solution](CLEARANCE.md).
* [Computational Design of High-level Interlocking Puzzles, §3](https://sutd-cgl.github.io/supp/Publication/projects/2022-SIGGRAPH-High-LevelPuzzle/download/2022-SIGGRAPH-High-LevelPuzzle.pdf#page=4) is useful for comparing disassembly graphs. It treats some joint motions as one move and studies the first removable subassembly.

## Economical exponential mechanisms

* [Goh Pit Khiam on n-ary mechanisms](https://puzzles.schwandtner.info/compendium/extras/Design%20of%20N-ary%20Mechanical%20Puzzles%2015122014.pdf) explains the relation to Gray codes, sequential gates and synchronizing bars. An n-state digit is a logical description. It need not be one independent physical piece.
* [Ziggurat](https://puzzles.schwandtner.info/compendium/printview.html#CR234), by Bram Cohen and Eitan Cher, [Zigguflat](https://puzzles.schwandtner.info/compendium/printview.html#CR256) and [Rainbow Drawers](https://puzzles.schwandtner.info/compendium/printview.html#CR270), by Cohen, are particularly close prior work on local interactions. [Zigguphi](https://puzzles.schwandtner.info/compendium/printview.html#CR274) already exhibits golden-ratio growth via a change in groove length. The one-shape design here uses a straight offset guide to reuse the active plate as its own fixed support.
* [Zigguchain](https://www.youtube.com/watch?v=r8yIwbeRm40) by Bram Cohen and Oskar van Deventer is an especially economical reference: identical links, each with a knob and groove. [The catalogue description](https://puzzles.schwandtner.info/compendium/printview.html#CR262) discusses its alignment and how neighbours keep each peg captive. A small number of shapes does not necessarily mean a small number of faces.
* For the remembered two-post puzzle the closest leads found are [Ziggutwist](https://www.youtube.com/watch?v=2VtC-oDFw_o) and [Ziggutwist Too](https://puzzles.schwandtner.info/compendium/printview.html#CR263). The latter has identical two-layer discs that unlock for removal. Its recorded exit is a tray slide at 135°. [Ziggutrees](https://puzzles.schwandtner.info/compendium/printview.html#CR265) has two staggered rows but interacts with additional neighbours. None of these descriptions confirms two keyed posts with stacked discs lifting off after a 270° turn. The identification is unresolved.

## What remains open here

I did not find an external proof for this precise fixed-catalogue, single-rigid-body separation question. The closest sources above use different move rules or changing geometry. No historical priority claim is intended.

The [straight and parabolic construction](ORDER.md) and [identical-copy construction](IDENTICAL.md) address the square exponent in different shape classes. The [clearance argument](CLEARANCE.md) now covers unlimited workspace with a uniform buffer. It leaves open how much uncontrolled tilt actual loose prints permit. The [path-length proof](LENGTH.md) uses published real-algebraic results and lists those sources at the relevant steps.
