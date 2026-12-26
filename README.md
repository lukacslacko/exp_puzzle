# Exponential puzzles

[Interactive notebook](https://lukacslacko.github.io/exp_puzzle/)

How many times must you change which piece you are moving to take a puzzle apart?

Here a step is an entire continuous motion of one rigid piece, with every other piece stationary. Turns, changes of direction and pauses within that motion cost nothing extra. Reverse a disassembly path to get an assembly path with the same count. The target is complete separation, with a distinguished frame and one local degree of freedom in the assembled state.

We distinguish the ideal contact geometry, a graph of allowed motions, and a printable approximation with clearance. Each needs its own checks.

[MIT license](LICENSE). External references remain with their respective authors.

## Designs

[Crossed plates](CROSS.md) uses one repeated plate and one fixed stand. Includes printable STL pairs, assembly notes, proof and computational checks. Experimental fits, untested on a printer.

[Squaring gate](THEORY.md) is a proposed exact-solid construction with a fixed set of shapes and a doubly exponential lower bound. It trades travel for steps and requires extreme precision.

[![Five interleaved crossed plates](docs/img/cross.png)](https://lukacslacko.github.io/exp_puzzle/#motion)
