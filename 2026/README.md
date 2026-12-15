# Solutions for Advent of Code 2026

Here are my solutions for the [Advent of Code 2026](https://adventofcode.com/2026) event.

Starting with 2025, there will only be 12 days of puzzles, instead of the previous 25 days.

## Short descriptions
In order for me to quickly find certain puzzles, what follows is a
list of short descriptions and tags of each exercise.

- Day 1: **Dusty Shed**
	- *Order IDs by how often they appear.*
	- P1: Find the three most common IDs.
	- P2: Find the three least common IDs.
	- `priority list`

- Day 2: **Fulminating Farmland**
	- *Follow a robot through a linear set of waypoints.*
	- P1: Count the total distance that the robot has moved.
	- P2: Re-arrange the program sequence to maximize the distance.
	- `circular arithmetic`, `simulation`, `program`

- Day 3: **Foggy Forest**
	- *Find squares in a pattern of points.*
	- P1: Count all grid-aligned squares.
	- P2: Count all squares.
	- `2-dimensional`, `geometry`, `vectors`

- Day 4: **Perilous Pier**
	- *Program a barcode printer that keeps repeating instructions.*
	- P1: For each barcode, find the minimum number of instructions needed.
	- P2: Same as P1, but the input is actually one giant barcode.
	- `memoization`, `patterns`, `regex`

- Day 5: **Rhythmic Factory**
	- *Program a fancy microwave.*
	- P1: Find all numbers that can be obtained with at most three button presses.
	- P2: Find all numbers that can be obtained with any number of button presses.
	- `set`, `programmed rules`

- Day 6: **Obscured Airfield**
	- *Help the elfs put up a square grid of lights.*
	- P1: Find the ID of the light in the middle.
	- P2: Align the grid so that light 1,2,3 match with given coordinates.
	- `2-dimensional`, `geometry`, `difficult`, `reverse parsing`

- Day 7: **Lava Flows**
	- *Find 2D locations from a set of instructions.*
	- P1: Find the coordinates of the spot with the SHOVEL.
	- P2: Find the coordinates of the spot with the X.
	- `2-dimensional`, `geometry`, `linear solver`, `z3`

- Day 8: **Word Pass**
	- *Calculate the password from a self-referencing algorithm.*
	- P1: Find the password.
	- P2: As P1, but the password start value is 100 trillion steps in.
	- `hashing`, `math`

- Day 9: **Peaceful Parlor**
	- *Find the missing components of a mainboard.*
	- P1: Find all components that must be a specific shape.
	- P2: Find the remaining components so that they form a single loop.
	- `2-dimensional`, `Hamilton Cycle`, `difficult`, `favourite`

- Day 10: **Icy Expanse**
	- *Move several robots in a shared region.*
	- P1: Find the fewest instructions for each robot.
	- P2: Find the fewest instructions if all robots are moved simultaneously.
	- `2-dimensional`, `path finding`, `a-star algorithm`, `dijkstra-algorithm`, `priority queue`, `difficult`, `favourite`

- Day 11: **Sprawling Warehouse**
	- *Follow a simple assembly-like program.*
	- P1: Find the result when you start with the value 2026.
	- P2: Find all the inputs that result in the value 2026.
	- `assembly-like`, `intervals`

- Day 12: **Unfathomable Workshop**
	- *Path finding in a giant workshop defined by recursive schematics.*
	- P1: Find the shortest path from the left side to the right side.
	- P2: No exercise because it only requires you to have obtained 23 stars.
	- `2-dimensional`, `path finding`, `recursive`, `a-star algorithm`, `specific input`, `difficult`, `favourite`
