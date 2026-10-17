# Python Problem Solver 2 — Term Test (Teacher Copy)

Model answers, test cases and the marking guide. Every model answer was run against every test below and passed.

| Problem | Topic from class | Main skills | Suggested time |
|---|---|---|---|
| P1 Pizza Party | Circular Maze, Spider Web (turtle) | turtle, `for` loops, 360 ÷ n | ~15 min |
| P2 Pig Latin | Naming Species, Email Validator (strings) | slicing, `in`, loops, functions, `split`/`join` | ~20 min |
| P3 Rhythm Game Combo | Level Ground, Lantern Street (list scanning) + matplotlib | reading input, one-pass scan, tracking current and best, bar chart | ~27 min |

**Pictures used in the student paper** (keep them in the same folder as the paper): `[CLAUDE] pizza-5.png` (P1 example), `[CLAUDE] piglatin.png` (P2 rule 2), `[CLAUDE] combo.png` (P3 combos), `[CLAUDE] combo-meter.png` (P3 Part B expected chart).

**Before the test:** check that `matplotlib` is installed on the student computers (`pip install matplotlib`).

---

## Problem 1 — Pizza Party

### Warm-up answers

1. 360 ÷ 8 = **45°**
2. 45 ÷ 2 = **22.5°**
3. **(0, -150)**. The circle's centre is 150 to the turtle's left. Facing east, left is north, so the turtle must start 150 **below** the centre.

### Model answer

```python
import turtle

pen = turtle.Turtle()
pen.speed(0)
pen.pensize(3)

n = int(input("How many slices? "))
radius = 150

# 1. The pizza: circle() draws from the edge, so start 150 below the centre
pen.penup()
pen.goto(0, -radius)
pen.setheading(0)
pen.pendown()
pen.fillcolor("gold")
pen.begin_fill()
pen.circle(radius)
pen.end_fill()

# 2. The cuts: one line from the centre every 360/n degrees
slice_angle = 360 / n
for i in range(n):
    pen.penup()
    pen.goto(0, 0)
    pen.setheading(i * slice_angle)
    pen.pendown()
    pen.forward(radius)

# 3. The pepperoni: turn half a slice more, go halfway out, draw a dot
for i in range(n):
    pen.penup()
    pen.goto(0, 0)
    pen.setheading(i * slice_angle + slice_angle / 2)
    pen.forward(radius / 2)
    pen.dot(25, "red")

pen.hideturtle()
turtle.done()
```

**Another approach that also gets full marks:** use `pen.left(slice_angle)` in the loop instead of `setheading(i * slice_angle)`. Any correct approach counts.

### What to try when marking

Run with **n = 3, 5, 8, 12**.

### Marking guide (10 marks)

| Marks | Criterion |
|---|---|
| 1 | Warm-up Q1: 45° |
| 1 | Warm-up Q2: 22.5° |
| 1 | Warm-up Q3: (0, -150) |
| 1 | Reads n from the user and converts it to a number with `int()` |
| 1 | Draws a circle of radius 150 |
| 1 | The circle is centred on (0, 0) and filled |
| 1 | Draws n cuts from the centre to the crust |
| 1 | The cuts are evenly spaced for **any** n (uses 360 / n, not a hard-coded 45) |
| 1 | Draws n pepperoni dots halfway out |
| 1 | Each pepperoni sits in the middle of its slice, not on a cut line |

**Common mistakes to expect**

- The circle is drawn with its centre at (0, 150): the student forgot to move the turtle down. Lose the "centred" mark only.
- The pepperoni sits on the cut lines: the student forgot the half-slice turn. Lose the last mark only.
- The cuts don't reach the crust, or poke out past it. This usually comes from a wrong start position.

---

## Problem 2 — Pig Latin Translator

### Model answer

```python
def translate(word):
    vowels = "aeiouAEIOU"
    # Rule 1: starts with a vowel
    if word[0] in vowels:
        new_word = word + "way"
    else:
        # Find the first vowel
        first = -1
        for i in range(len(word)):
            if word[i] in vowels:
                first = i
                break
        if first == -1:
            # Rule 3: no vowels at all
            new_word = word + "ay"
        else:
            # Rule 2: move the letters before the first vowel to the end
            new_word = word[first:] + word[:first] + "ay"
    # Bonus: keep the capital letter at the front
    if word[0].isupper():
        new_word = new_word[0].upper() + new_word[1:].lower()
    return new_word

sentence = input()
words = sentence.split()
result = []
for w in words:
    result.append(translate(w))
print(" ".join(result))
```

Using `map()`, which we met in Naming Species (Codenames), is also fine:
`print(" ".join(map(translate, input().split())))`

### Test cases

| # | Input | Expected output | What it tests |
|---|---|---|---|
| 1 | `i love pizza` | `iway ovelay izzapay` | Sample |
| 2 | `the quick brown fox` | `ethay uickqay ownbray oxfay` | Sample; several consonants in front |
| 3 | `my rhythm is cool` | `myay rhythmay isway oolcay` | Sample; Rule 3 (y is not a vowel) |
| 4 | `apple egg ice owl umbrella` | `appleway eggway iceway owlway umbrellaway` | Rule 1 for every vowel |
| 5 | `string chocolate` | `ingstray ocolatechay` | Three consonants in front |
| 6 | `a` | `away` | A single letter |
| 7 | `crypt gym` | `cryptay gymay` | Rule 3 only |
| 8 | `Harry Potter likes owls` | `Arryhay Otterpay ikeslay owlsway` | **Bonus**: capitals |

### Marking guide (10 marks)

| Marks | Criterion |
|---|---|
| 1 | Reads the line and splits it into words |
| 2 | Rule 1 works (tests 4, 6) |
| 3 | Rule 2 works: finds the **first** vowel, not just checks the first letter (tests 1, 2, 5) |
| 1 | Rule 3 works (tests 3, 7) |
| 1 | Output is joined with single spaces and in the right order |
| 2 | **Bonus**: capitals (test 8) |

**Part marks:** A student who only moves the **first** letter (`string` → `tringsay`) gets the Rule 1, split and join marks plus 1 of the 3 Rule 2 marks.

---

## Problem 3 — Rhythm Game Combo

### Model answer

```python
import matplotlib.pyplot as plt

n = int(input())
scores = list(map(int, input().split()))

longest = 0       # best combo length so far
best_points = 0   # best combo points so far
length = 0        # current combo length
points = 0        # current combo points
meter = []        # Part B: combo length after each beat

for s in scores:
    if s > 0:              # a hit: the combo keeps going
        length += 1
        points += s
        longest = max(longest, length)
        best_points = max(best_points, points)
    else:                  # a miss: the combo is broken
        length = 0
        points = 0
    meter.append(length)

print(longest)
print(best_points)

# Part B: the Combo Meter
if n <= 50:
    beats = list(range(1, n + 1))
    plt.bar(beats, meter)
    plt.title("Combo Meter")
    plt.xlabel("Beat")
    plt.ylabel("Combo length")
    plt.show()
```

This makes one pass through the list, so 100 000 beats runs instantly (about 0.04 s in testing, with no chart drawn).

**Part B expected meters:** Sample 1 → `[1, 2, 0, 1, 2, 3, 0, 1]`; Sample 2 → `[1, 2, 3, 4, 0, 1, 2]`; Sample 3 → `[0, 0, 0, 0]` (an empty-looking chart, which is correct).

### Test cases

| # | Input | Expected output | What it tests |
|---|---|---|---|
| 1 | `8` / `5 3 0 4 4 4 0 2` | `3` / `12` | Sample 1 |
| 2 | `7` / `1 1 1 1 0 9 9` | `4` / `18` | Sample 2: the two answers come from different combos |
| 3 | `4` / `0 0 0 0` | `0` / `0` | Sample 3: all misses |
| 4 | `1` / `7` | `1` / `7` | A single beat |
| 5 | `6` / `2 2 2 2 2 2` | `6` / `12` | No misses; the combo runs to the end |
| 6 | `10` / `1 0 50 50 0 1 1 1 1 1` | `5` / `100` | The longest combo is at the **end** of the list |
| 7 | `5` / `0 3 3 0 0` | `2` / `6` | Starts and ends with misses |
| 8 | 100 000 random beats | runs in under 1 second | Speed |

### Marking guide (10 marks)

**Part A (7 marks)**

| Marks | Criterion |
|---|---|
| 1 | Reads N and the list of scores, and loops through them |
| 1 | Resets the current combo on a 0 |
| 2 | Longest-combo length is correct (tests 1, 4, 5, 7) |
| 2 | Most-points answer is correct, **including test 2** |
| 1 | Handles a combo still going at the end (tests 5, 6) and all misses (test 3) |

**Part B (3 marks)** — run Samples 1 and 2 and compare with the picture in the paper

| Marks | Criterion |
|---|---|
| 1 | Builds the `meter` list correctly (one value per beat, drops to 0 on a miss) |
| 1 | Draws a bar chart with beats 1…N along the bottom |
| 1 | Has the title and both axis labels, and only draws when N ≤ 50 |

**Common mistakes to expect**

- Updating the "best" answers only when a 0 is seen. This misses the last combo, so tests 5 and 6 fail. It's the same trap as in Level Ground.
- Printing the points of the **longest** combo instead of the most points. Test 2 prints 4 instead of 18.
- Part B: appending to `meter` only inside the `if s > 0` branch. The misses disappear, so the list is too short and the chart doesn't line up with the beats.
- Part B: calling `plt.show()` before `print()`. The answers only appear after the chart window is closed. Accept it, but mention it.
