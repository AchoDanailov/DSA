# Recursion exercises

## Recursive Array Sum
Write a program that finds the sum of all elements in an integer array. Use recursion. 

| Input | Output |
|-------|--------|
| 1 2 3 4 | 10 |
| -1 0 1 | 0 |

### [Solution](./recursive_arr_sum.py)

---

## Recursive Factorial
Write a program that calculates the recursively factorial of a given number. 

| Input | Output |
|-------|--------|
| 5 | 120 |
| 10 | 3628800 |

### [Solution](./recursive_factorial.py)

---

## Recursive Drawing
Write a program that draws the figure below depending on n. 

| Input | Output |
|-------|--------|
| 2 | `**`<br>`*`<br>`#`<br>`##` |
| 5 | `*****`<br>`****`<br>`***`<br>`**`<br>`*`<br>`#`<br>`##`<br>`###`<br>`####`<br>`#####` |

### [Solution](./recursive_drawing.py)

---

## Generating 0/1 Vectors 
Generate all n-bit vectors of 0 and 1 in lexicographic order. 

| Input | Output |
|-------|--------|
| 3 | 000 <br>001 <br>010 <br>011 <br>100 <br>101 <br>110 <br>111 |

### [Solution](./generate_0_1_vectors.py)

---

## Find All Paths In A Labirinth
You are given a labyrinth. Your goal is to find all paths from the start (cell 0, 0) to the exit, marked with 'e'.

· Empty cells are marked with a dash '-'.  
· Walls are marked with a star '*'.

On the first line, you will receive the dimensions of the labyrinth.
Next, you will receive the actual labyrinth.

The order of the paths does not matter.

Examples:

| Input | Output |
| ----- | ------ |
| 3 <br>3 <br>--- <br>-*- <br>--e | RRDD <br>DDRR |

| Input | Output |
| ----- | ------ |
| 3 <br>5 <br>-\*\*-e <br>----- <br>***** | DRRRRU <br>DRRRUR |

### [Solution](./find_all_paths_in_a_labyrint.py)