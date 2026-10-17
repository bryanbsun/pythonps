# Python Problem Solver 2 — Term Test

**Time:** 60 minutes  **Total:** 30 marks (10 per problem)

**Name:** ______________________  **Date:** ______________

**Before you start**

- Save each answer as its own file: `p1-pizza.py`, `p2-piglatin.py`, `p3-combo.py`.
- You may use anything we learned in class. No internet, no AI tools.
- Partial answers earn marks, so hand in what you have even if it isn't finished.
- Suggested timing: P1 about 15 min, P2 about 18 min, P3 about 27 min.

---

## Problem 1 — Pizza Party (10 marks)

You're hosting a pizza party. Everyone wants to see how the pizza will be cut before the knife comes out. Write a turtle program to draw it.

Your program asks the user **how many slices** they want (a whole number from 3 to 12), then draws:

1. **The pizza:** a filled circle with radius **150**, centred on the middle of the screen (0, 0).
2. **The cuts:** one straight line for each slice, going from the centre out to the crust. The cuts must be **evenly spaced**.
3. **The pepperoni:** one filled dot (size 25, red) in the **middle of each slice**, halfway between the centre and the crust.

Here is what 5 slices should look like:

![Pizza with 5 slices](%5BCLAUDE%5D%20pizza-5.png)

### Part A — Warm-up (answer these first, on paper or as comments at the top of your file)

1. A whole turn is 360°. If the pizza has **8** slices, how many degrees does each slice take up? ________
2. The pepperoni sits in the **middle** of a slice. How many degrees is **half** a slice when there are 8 slices? ________
3. `pen.circle(150)` does **not** draw around the turtle. It starts at the turtle and draws around a centre that is 150 to the turtle's **left**. If the turtle faces east (heading 0), where should the turtle start so that the circle's centre is at (0, 0)? (x = ____, y = ____)

### Part B — The program

Useful turtle commands:

| Command | What it does |
|---|---|
| `pen.penup()` / `pen.pendown()` | stop / start drawing |
| `pen.goto(x, y)` | move to a point |
| `pen.setheading(angle)` | face a direction (0 = east, 90 = north) |
| `pen.forward(d)` | move forward d steps |
| `pen.circle(r)` | draw a circle of radius r |
| `pen.begin_fill()` / `pen.end_fill()` | fill in the shape drawn between them |
| `pen.dot(size, colour)` | draw a filled dot where the turtle is |

**Hint:** Use a `for` loop for the cuts and another `for` loop for the pepperoni. Go back to the centre each time.

---

## Problem 2 — Pig Latin Translator (10 marks)

Pig Latin is a silly secret language for English. Write a program that reads one line of words and prints it in Pig Latin.

**The rules for each word**

- The vowels are **a, e, i, o, u**. (The letter **y** does **not** count as a vowel.)
- **Rule 1:** If the word **starts with a vowel**, add `way` to the end.
  `egg` → `eggway`  `apple` → `appleway`
- **Rule 2:** Otherwise, take all the letters **before the first vowel**, move them to the end, and add `ay`.
  `pizza` → `izzapay`  `string` → `ingstray`  `chocolate` → `ocolatechay`

  ![How string becomes ingstray](%5BCLAUDE%5D%20piglatin.png)

- **Rule 3:** If the word has **no vowels at all**, just add `ay`.
  `my` → `myay`  `rhythm` → `rhythmay`

**Input:** One line of words separated by single spaces. There is no punctuation.

**Output:** The same words in Pig Latin, in the same order, separated by single spaces.

**Samples**

| Input | Output |
|---|---|
| `i love pizza` | `iway ovelay izzapay` |
| `the quick brown fox` | `ethay uickqay ownbray oxfay` |
| `my rhythm is cool` | `myay rhythmay isway oolcay` |

**Bonus (2 of the 10 marks):** If a word starts with a capital letter, its Pig Latin version should start with a capital letter and the rest should be lowercase.
`Harry Potter likes owls` → `Arryhay Otterpay ikeslay owlsway`

**Hint:** Write a function `translate(word)` that translates **one** word. Then use `split()` and `join()` for the whole line.

---

## Problem 3 — Rhythm Game Combo (10 marks)

In a rhythm game you tap along to the beats of a song. Every beat gives you some points. If you **miss** a beat, you get **0** points.

A **combo** is a run of beats in a row that you **hit** (every beat scores more than 0). A miss ends the combo.

For example, with the scores `5 3 0 4 4 4 0 2`:

![Combos in 5 3 0 4 4 4 0 2](%5BCLAUDE%5D%20combo.png)

### Part A — Find the best combo (7 marks)

Your program must find:

1. the **length of the longest combo**, and
2. the **most points scored in any one combo**.

Careful: these two answers do **not** always come from the same combo (see Sample 2).

**Input**

- The first line contains one integer **N** (1 ≤ N ≤ 100 000), the number of beats.
- The second line contains N integers, the points for each beat. Each is between 0 and 100.

**Output**

- Line 1: the length of the longest combo.
- Line 2: the most points in any one combo.
- If every beat is a miss, print `0` on both lines.

**Samples**

| Sample input | Sample output | Why |
|---|---|---|
| `8`<br>`5 3 0 4 4 4 0 2` | `3`<br>`12` | The combo `4 4 4` is the longest (3) and scores the most (12). |
| `7`<br>`1 1 1 1 0 9 9` | `4`<br>`18` | `1 1 1 1` is the longest, but `9 9` scores the most. |
| `4`<br>`0 0 0 0` | `0`<br>`0` | Every beat was missed. |

**Hint:** Walk through the list once, like in *Level Ground*. Keep track of the **current** combo (its length and points) and the **best** answers so far. What should happen to the current combo when you see a 0?

### Part B — Draw the Combo Meter (3 marks)

Rhythm games show a **combo meter** that grows with every hit and drops to 0 on a miss. Add a chart to your program with **matplotlib**:

1. While you walk through the scores, save the **current combo length after each beat** in a list called `meter`.
   For `5 3 0 4 4 4 0 2` the list is `[1, 2, 0, 1, 2, 3, 0, 1]`.
2. Draw a **bar chart** with one bar per beat (beat numbers 1, 2, 3, … along the bottom).
3. Give it the title **Combo Meter** and label the axes **Beat** and **Combo length**.
4. Draw the chart only when **N is 50 or less**. A chart with 100 000 bars is not much fun to look at!

Print your two answers **before** you show the chart.

For Sample 1, your chart should look like this. It's fine if your colours or the numbers up the side look a little different.

![Combo meter for Sample 1](%5BCLAUDE%5D%20combo-meter.png)

Useful matplotlib commands:

| Command | What it does |
|---|---|
| `import matplotlib.pyplot as plt` | load matplotlib |
| `plt.bar(xs, heights)` | draw a bar chart |
| `plt.title("...")` | chart title |
| `plt.xlabel("...")` / `plt.ylabel("...")` | axis labels |
| `plt.show()` | show the chart |

**Hint:** `list(range(1, n + 1))` gives the beat numbers `[1, 2, …, n]`.

---

*Good luck — and remember: plan first, then code!*
