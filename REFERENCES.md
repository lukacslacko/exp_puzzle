# Prior art and open comparisons

The links below point to the authors or to descriptions. No third-party puzzle files, pictures or article text are included. Move counts from other sources use their own conventions.

## Superexponential results

* Oskar van Deventer's [Hyper Drawers video](https://www.youtube.com/watch?v=SXksL-Y1Wsw) poses the challenge. [The compendium entry](https://puzzles.schwandtner.info/compendium/printview.html#CR277) describes a growing maze and factorial-order work. Each level adds geometry.
* Oskar van Deventer and Hirokazu Iwasawa (Iwahiro) give a more recent answer for **tile swaps**. The official [2025 competition entry for Hypex](https://www.puzzleworld.org/DesignCompetition/2025/) reports 48 swaps to reverse five tiles and superexponential growth. [CR279, Hypex / Iwahswap](https://puzzles.schwandtner.info/compendium/printview.html#CR279) describes the control rod and the keyed sliders. See also [the video](https://youtu.be/3rFQOCd4fXE). These descriptions do not establish complete separation under single-rigid-body moves with a fixed catalogue.
* The compendium cites **Hyper-Exponential Puzzles**, CFF 127 (2025), reference [25 in its bibliography](https://puzzles.schwandtner.info/compendium/references.html#25). I have not verified the full argument in that issue. In particular I would not infer a rate such as n! from small counts alone.
* [Hearn and Demaine, Theoretical Computer Science (2005)](https://erikdemaine.org/papers/NCL_TCS/) establish PSPACE-completeness results for sliding-block problems with simple pieces. Decision complexity alone does not give a superexponential shortest path or enforce the physical disassembly condition.

## Economical exponential mechanisms

* [Goh Pit Khiam on n-ary mechanisms](https://puzzles.schwandtner.info/compendium/extras/Design%20of%20N-ary%20Mechanical%20Puzzles%2015122014.pdf) explains the relation to Gray codes, sequential gates and synchronizing bars. An n-state digit is a logical description. It need not be one independent physical piece.
* [Ziggurat](https://puzzles.schwandtner.info/compendium/printview.html#CR234), by Bram Cohen and Eitan Cher, [Zigguflat](https://puzzles.schwandtner.info/compendium/printview.html#CR256) and [Rainbow Drawers](https://puzzles.schwandtner.info/compendium/printview.html#CR270), by Cohen, are particularly close prior work on local interactions. [Zigguphi](https://puzzles.schwandtner.info/compendium/printview.html#CR274) already exhibits golden-ratio growth via a change in groove length. The one-shape design here uses a straight offset guide to reuse the active plate as its own fixed support.
* [Zigguchain](https://www.youtube.com/watch?v=r8yIwbeRm40) by Bram Cohen and Oskar van Deventer is an especially economical reference: identical links, each with a knob and groove. [The catalogue description](https://puzzles.schwandtner.info/compendium/printview.html#CR262) discusses its alignment and how neighbours keep each peg captive. A small number of shapes does not necessarily mean a small number of faces.
* For the remembered two-post puzzle the closest leads found are [Ziggutwist](https://www.youtube.com/watch?v=2VtC-oDFw_o) and [Ziggutwist Too](https://puzzles.schwandtner.info/compendium/printview.html#CR263). The latter has identical two-layer discs that unlock for removal. Its recorded exit is a tray slide at 135°. [Ziggutrees](https://puzzles.schwandtner.info/compendium/printview.html#CR265) has two staggered rows but interacts with additional neighbours. None of these descriptions confirms two keyed posts with stacked discs lifting off after a 270° turn. The identification is unresolved.

## What remains open here

I did not find an external proof for the precise fixed-catalogue, single-piece metric. That is a search result, not a claim of novelty. The [exact construction](THEORY.md) and [restricted upper bounds](BOUNDS.md) address different assumptions. A particularly interesting target is growth faster than exponential with a fixed catalogue of simple solids and a genuine uniform tolerance, outside the bounded-workspace hypotheses.
