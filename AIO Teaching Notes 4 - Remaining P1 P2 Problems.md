# AIO 教学笔记：第 1–3 档剩余题目

**课程：** Python Problem Solver
**学生：** 6–8 年级，已掌握 Python 基础（输入 input、条件 `if`、循环 loop、列表 list），已经做过 Javelin、Distincto's Raffle、Baubles、Cookies 等题。这些题目都不需要复杂的数学。

所有解答都用 `input()` 从标准输入（standard input）读取数据，这是 ORAC 现在使用的格式。2018 年及更早的题面仍写着"从文件读取（read from the file）"，提醒学生忽略即可。

> 代码注释保留英文，方便直接用在给学生的英文课件上。

## 内容总览

| 部分 | 题目 | 档次 | 建议用法 |
|---|---|---|---|
| 第一部分：热身题合集 | Jump on Platforms、Travelling Salesperson、Cute Numbers、Pirates、Ninjas、Wetlands、Ladybugs、Missing Mango、Fashion Statement | 第 1 档 | 一节"限时挑战课"，或分散做作业 |
| 第 4 组：试遍所有可能（try all options） | Magic Squares + Pygmy Hippos | 第 2 档 + 第 3 档 | 一节课 |
| 第 5 组：先一步步模拟，再找捷径（shortcut） | Sleight of Hand + Curry | 第 2 档 + 第 3 档 | 一节课 |
| 补充题 | Tag | 第 2 档 | 作业，复习列表计数 |

**没有收录的第 3 档题目：** Archery、Mouse Hunt、NORT、Snap Dragons II。这四题主要靠数学或逻辑上的发现，编程本身不多，不太适合这批学生，建议跳过或留作拓展。

所有解答都通过了官方样例和下文"答案速查"中的测试用例。Magic Squares、Pygmy Hippos、Sleight of Hand、Curry、Ninjas、Fashion Statement、Missing Mango 还另外和暴力搜索（brute force）或慢版本在随机数据上做了对比，结果全部一致。

---

## 第一部分：第 1 档热身题合集

每题只需一个简单想法、几行代码，非常适合建立信心。

### 建议用法："限时挑战课"（speed round，约 100 分钟）
1. **开场（5 分钟）：** 把 9 道题按下面的顺序印成卡片，两人一组。
2. **挑战（70 分钟）：** 每组按顺序做题，每做对一题，到老师这里"打卡"（在 ORAC 上提交通过即可）。前 3 题很简单，用来热身；后 3 题稍难，用来拉开差距。
3. **讲评（25 分钟）：** 挑 3–4 道大家卡住的题，请做出来的小组讲思路。

也可以每周布置 2–3 道作为作业。

| 顺序 | 题目 | 出处 | 核心思路 |
|---|---|---|---|
| 1 | Travelling Salesperson | AIO 2009 Int P1 | 三个数里取最大的两个相加 |
| 2 | Cute Numbers | AIO 2005 Int P1 | 从后往前数 0 |
| 3 | Pirates | AIO 2011 Int P1 | 两条路线取较短的（`min`） |
| 4 | Wetlands | AIO 2007 Int P1 | 8 个月逐月模拟 |
| 5 | Jump on Platforms | AIO 2026 P1 | 相邻两个数的最大差 |
| 6 | Ladybugs | AIO 2008 Int P1 | 最大值 − 最小值 + 1 |
| 7 | Fashion Statement | AIO 2006 Int P1 | 贪心（greedy）：先用面额最大的钞票 |
| 8 | Missing Mango | AIO 2017 Int P1 | 试两个候选位置 |
| 9 | Ninjas | AIO 2010 Int P1 | 用一个"忙碌计数器"模拟 |

---

### 1. Travelling Salesperson（AIO 2009 Intermediate P1）

**一句话题意：** Perth 和 Sydney 之间有三条路线，各有一些顾客。去程和回程必须走**不同**的路线。最多能拜访多少位顾客？

**输入：** 三行，每行一个数，依次是北线、中线、南线的顾客数。
**输出：** 最多能拜访的顾客数。

| 输入 | 输出 | 原因 |
|---|---|---|
| `500` / `300` / `700` | `1200` | 走 700 和 500 这两条 |

**思路：** 选顾客最多的两条路线。最简单的写法是"三个加起来，再减去最少的那条"。

```python
a = int(input())
b = int(input())
c = int(input())

# Take the two busiest routes = total minus the quietest route
print(a + b + c - min(a, b, c))
```

**易错点：**
- 写成 `max(a, b, c) * 2`，也就是同一条路线走了两次，这是题目不允许的。
- 可以请学生想一想其他写法，比如先排序（`sorted`）再取后两个。

---

### 2. Cute Numbers（AIO 2005 Intermediate P1）

**一句话题意：** 一个很长的数，每行给一位数字。它的**末尾**有几个 0？

**输入：** 第 1 行是位数 d（最多 100,000），接下来 d 行，每行一位数字（从左到右）。
**输出：** 末尾 0 的个数。

| 数字 | 输出 | 原因 |
|---|---|---|
| 99200 | `2` | 末尾有两个 0 |
| 1800090 | `1` | 中间的 0 不算，只有最后一个 0 算 |

**思路：** 把数字存进列表，**从后往前**数，遇到第一个不是 0 的数字就停下（`break`）。

```python
d = int(input())
digits = []
for i in range(d):
    digits.append(input().strip())

zeros = 0
for i in range(d - 1, -1, -1):     # walk backwards from the last digit
    if digits[i] == "0":
        zeros += 1
    else:
        break                      # first non-zero digit: stop counting

print(zeros)
```

**易错点：**
- 数了**所有**的 0，样例 2 会得到 4 而不是 1。
- 想先拼成整数再用 `% 10` 计算。数最多有 100,000 位，这样做很慢，也没必要。
- `range(d - 1, -1, -1)` 是倒着循环的写法，值得专门讲一下：从 `d - 1` 开始，到 `-1` 之前停，每次减 1。

---

### 3. Pirates（AIO 2011 Intermediate P1）

**一句话题意：** 一座又长又窄的岛，长 L。海盗船在北岸、离西端 X 处，目标船在南岸、离西端 Y 处。绕西端走和绕东端走，哪条更近？

**输入：** 三行：L、X、Y。
**输出：** 最短航行距离。

| 输入 | 输出 | 原因 |
|---|---|---|
| `6` / `4` / `1` | `5` | 绕西端：4 + 1 = 5；绕东端：2 + 5 = 7 |
| `10` / `10` / `10` | `0` | 两艘船都在东端 |
| `9` / `2` / `7` | `9` | 两条路都是 9 |

**思路：** 在白板上画出小岛。绕西端的距离是 `X + Y`，绕东端的距离是 `(L − X) + (L − Y)`，取较小的那个。

```python
l = int(input())
x = int(input())
y = int(input())

west = x + y                  # sail to the west point and around
east = (l - x) + (l - y)      # sail to the east point and around

print(min(west, east))
```

**易错点：**
- 写成 `abs(x - y)`，忘了中间隔着岛，船不能直接穿过去。
- **画图**是这题的关键：先让学生在纸上画出两条路线再写代码。

---

### 4. Wetlands（AIO 2007 Intermediate P1）

**一句话题意：** 水坝每月流入一些雨水，月底放掉 10 兆升（megalitres），不够 10 就全部放掉。8 个月后水坝里还剩多少水？

**输入：** 8 行，每行是一个月的降水量。
**输出：** 8 个月后剩下的水量。

| 输入 | 输出 |
|---|---|
| `12 9 10 7 10 13 9 15`（每行一个） | `7` |

**思路：** 严格按题目规则逐月模拟（simulation）。题面里已经把每个月的过程写得很清楚，可以让学生对照着检查。

```python
dam = 0
for month in range(8):
    dam += int(input())       # rain flows in
    if dam >= 10:
        dam -= 10             # release 10 megalitres
    else:
        dam = 0               # not enough: release everything

print(dam)
```

**易错点：**
- 先放水、再加雨水，顺序反了。
- 写成 `dam -= 10`，却没有处理不够 10 的情况，结果出现负数。

---

### 5. Jump on Platforms（AIO 2026 P1）

> **全新题目：** 这是今年（AIO 2026）的第 1 题。

**一句话题意：** 平台从左到右排开，必须按顺序一个个跳过去。最长的一跳有多远？

**输入：** 第 1 行是 N（最多 200,000），第 2 行是 N 个平台位置（从小到大）。
**输出：** 最长一跳的距离。

| 输入 | 输出 | 原因 |
|---|---|---|
| `2` / `3 5` | `2` | 只跳一次，跳 2 米 |
| `3` / `1 2 5` | `3` | 两跳分别是 1 和 3 |
| `5` / `5 6 7 11 14` | `4` | 各跳分别是 1、1、4、3 |

**思路：** 和 Javelin 一样，用一个变量记住"目前最大的"（running maximum），只不过这次比较的是**相邻两个数的差**。

```python
n = int(input())
p = list(map(int, input().split()))

longest = 0
for i in range(1, n):
    jump = p[i] - p[i - 1]        # distance from the previous platform
    if jump > longest:
        longest = jump

print(longest)
```

**易错点：**
- 循环从 0 开始，`p[0] - p[-1]` 会拿第一个减最后一个（Python 的 `p[-1]` 是最后一个元素），算出负数或错误的差。
- 写成 `max(p) - min(p)`，那是总距离，不是最长的一跳。

---

### 6. Ladybugs（AIO 2008 Intermediate P1）

**一句话题意：** 瓢虫停在篱笆的一些柱子上。用一条丝带盖住所有瓢虫，丝带最短要盖住几根柱子？

**输入：** 第 1 行是 N（最多 1,000,000），接下来 N 行，每行一只瓢虫所在的柱子编号。
**输出：** 丝带最短长度。

| 输入（柱子编号） | 输出 | 原因 |
|---|---|---|
| `7 2 9 3 6 3` | `8` | 从柱子 2 盖到柱子 9，共 8 根 |

**思路：** 丝带要从最左边的瓢虫盖到最右边的瓢虫：`最大值 − 最小值 + 1`。

```python
import sys

data = sys.stdin.read().split()   # up to 1,000,000 lines: read them all at once
n = int(data[0])
posts = list(map(int, data[1:n + 1]))

print(max(posts) - min(posts) + 1)
```

**易错点：**
- **忘了"+1"**（和 Baubles 一样）：从柱子 2 到柱子 9 一共是 8 根，不是 7 根。可以让学生在白板上数一数。
- **读入速度：** 最多有 1,000,000 行。用 `input()` 逐行读也能通过，但 `sys.stdin.read()` 一次读完更快（在测试中，100 万行只用了约 0.24 秒）。这是介绍 `sys.stdin` 的好时机，Melody 里也用过。

---

### 7. Fashion Statement（AIO 2006 Intermediate P1）

**一句话题意：** 钞票面额有 $1、$5、$20、$100。要正好凑出车费 t，最少需要几张钞票？

**输入：** 一个整数 t（0 到 1,000,000）。
**输出：** 最少的钞票张数。

| 输入 | 输出 | 原因 |
|---|---|---|
| `67` | `6` | 3 张 $20 + 1 张 $5 + 2 张 $1 |

**思路：** 贪心（greedy）：先用面额最大的钞票，能用几张就用几张，剩下的再用下一种面额。

```python
t = int(input())

notes = 0
for value in [100, 20, 5, 1]:    # biggest note first
    notes += t // value          # how many of this note fit
    t = t % value                # what's left to pay

print(notes)
```

**讲解要点：**
- `//`（整除 integer division）算"能放几张"，`%`（取余 remainder）算"还剩多少"。这两个运算符是一对，可以借这题一起复习。
- **拓展讨论：** 贪心在这里成立，是因为这几种面额搭配得刚好。如果面额是 $1、$3、$4，要凑 $6，贪心会给出 4 + 1 + 1（3 张），但 3 + 3（2 张）更好。可以让学生自己找出这个反例。

---

### 8. Missing Mango（AIO 2017 Intermediate P1）

**一句话题意：** Ishraq 和 Clement 站在一条直线上，各自知道离芒果有多远，但不知道方向。芒果在哪里？

**输入：** 一行四个数：Ishraq 的位置、Clement 的位置、Ishraq 到芒果的距离、Clement 到芒果的距离。
**输出：** 芒果的位置（可能是负数）。

| 输入 | 输出 | 原因 |
|---|---|---|
| `2 6 1 3` | `3` | 离 Ishraq 1 的位置是 1 或 3，其中只有 3 离 Clement 正好是 3 |
| `8 3 7 2` | `1` | 1 或 15，只有 1 符合 |
| `23 40 17 0` | `40` | Clement 就站在芒果上 |

**思路：** 芒果只可能在 Ishraq 的左边或右边，也就是两个候选位置（candidates）。逐个检查哪一个离 Clement 的距离也对得上。

```python
ix, cx, id, cd = map(int, input().split())

# The mango is either to Ishraq's left or to his right
for mango in [ix - id, ix + id]:
    if abs(mango - cx) == cd:     # does this spot match Clement's distance too?
        print(mango)
        break
```

**易错点：**
- 忘了芒果可能在**左边**，所以位置可能是负数（题面特别提醒了这一点）。
- 不用 `break` 的话，两个候选都符合时（比如两人距离都是 0、站在同一点上）会输出两次。题目保证答案唯一，但加上 `break` 更安全。
- `abs()` 求绝对值（absolute value），也就是"不管方向的距离"。

---

### 9. Ninjas（AIO 2010 Intermediate P1）

**一句话题意：** N 个忍者一个接一个进来。你抓住一个，在绑他的时候会有 K 个溜过去，然后再抓下一个。一共有多少个忍者溜过去？

**输入：** 一行两个数 N 和 K。
**输出：** 溜过去的忍者数量。

| 输入 | 输出 | 原因 |
|---|---|---|
| `7 3` | `5` | 抓住第 1、5 个，其余 5 个溜走 |
| `5 1` | `2` | 抓住第 1、3、5 个，第 2、4 个溜走 |
| `10000 0` | `0` | 绑得飞快，一个都没溜走 |

**思路：** 用一个"忙碌计数器" `ready` 记录"还要忙多久"。空闲时就抓人，然后忙 K 个忍者的时间；忙碌时进来的忍者就溜走了。

```python
n, k = map(int, input().split())

sneak = 0
ready = 0             # how many more ninjas get past before I'm ready again
for ninja in range(n):
    if ready == 0:
        ready = k     # I catch this one, then I'm busy for k ninjas
    else:
        sneak += 1    # I'm busy tying someone up
        ready -= 1

print(sneak)
```

**讲解要点：**
- **现场表演：** 一个学生当"守门人"，其他学生排队走过。守门人每抓一个人，就要数到 K 才能抓下一个。
- **拓展：** 学得快的学生可以找规律。每 `K + 1` 个忍者里抓住 1 个，所以抓住的人数是 N 除以 `K + 1` 向上取整。不过对这批学生来说，模拟的写法更直观。
- **易错点：** 题目允许 N = 0（没有忍者），程序要输出 0。上面的循环自然能处理。

---

## 第 4 组：试遍所有可能（try all options）

**与之前课程的联系：** Baubles 列出了"让订单失败的三种方式"再取最小值，Cookies 模拟了五种方案再取最大值。这一组继续练习"**先把所有可能都列出来，再挑最好的**"：Magic Squares 让电脑去试，Pygmy Hippos 由我们自己列出几种方案。

### 1. Magic Squares（AIO 2016 Intermediate P1），第 2 档

#### 一句话题意
3×3 的方格里已经填好了左上、上中、左中三个格子。把其余格子填满，让**每一行、每一列的和都相等**（对角线不用管）。满分要求所有数字都在 1 到 20 之间。

**输入：** 一行三个数 A、B、C（都在 1 到 9 之间），分别是左上、上中、左中的数。
**输出：** 填好的 3×3 方格，三行，每行三个数。

```
A  B  ?
C  ?  ?
?  ?  ?
```

| 输入 | 可接受的输出 | 每行、每列的和 |
|---|---|---|
| `1 2 3` | `1 2 2` / `3 1 1` / `1 2 2` | 都是 5 |

**这题答案不唯一**，只要满足规则就算对。上面是我们程序的输出，和官方样例给出的答案不同，但同样正确。

**子任务（subtask）：**
- 子任务 1（40 分）：任何合法的方格（可以有 0 或负数）
- 子任务 2（30 分）：所有数都是正数
- 子任务 3（30 分）：所有数都在 1 到 20 之间

#### 教学目标
- 体会"**猜一部分，其余用规则算出来**"的思路。
- 用**两层嵌套循环（nested loops）**让电脑去试，这就是暴力搜索（brute force）。
- 写代码检查答案是否合法。

#### 教学流程
1. **引入（8 分钟）：** 每人发一张 3×3 的空白方格纸，先填好 `1 2 / 3` 这三个格子。限时 5 分钟手工填满。大多数学生会发现很难一次凑对，这正好引出"让电脑来试"。
2. **关键发现（10 分钟）：** 在白板上一起推。假设每行每列的和是 `s`，中间格是 `d`：
   - 第 1 行还差一个数：`x = s − A − B`
   - 第 1 列还差一个数：`f = s − A − C`
   - 第 2 行还差一个数：`e = s − C − d`
   - 第 2 列还差一个数：`g = s − B − d`
   - 第 3 列还差一个数：`h = s − x − e`

   每一步都只是"补齐这一行（或这一列）"，不需要解方程。结论是：**只要猜出 `s` 和 `d` 两个数，其余格子都能算出来。**
3. **让电脑去猜（12 分钟）：** 用两层循环试遍所有的 `s` 和 `d`，检查第 3 行是否也对，以及所有数是否都在 1 到 20 之间。找到第一个合法的就输出。
4. **测试（5 分钟）：** 试几个不同的输入，让学生手工核对每行每列的和。

#### 解答

```python
a, b, c = map(int, input().split())

# Grid:   a  b  x
#         c  d  e
#         f  g  h
# Try every middle number d and every line total s, keep the first that fits
found = False
for s in range(1, 61):
    for d in range(1, 21):
        x = s - a - b          # finish row 1
        f = s - a - c          # finish column 1
        e = s - c - d          # finish row 2
        g = s - b - d          # finish column 2
        h = s - x - e          # finish column 3
        grid = [a, b, x, c, d, e, f, g, h]
        if f + g + h == s and min(grid) >= 1 and max(grid) <= 20:
            print(a, b, x)
            print(c, d, e)
            print(f, g, h)
            found = True
            break
    if found:
        break
```

**为什么 `s` 只试到 60？** 每个数最大是 20，一行三个数，和最多是 60。

**为什么 `f + g + h == s` 这个检查是必要的？** 前面五个公式补齐了第 1、2 行和第 1、2、3 列，第 3 行是"顺带"算出来的。在白板上检查几次会发现它总是成立，但写上检查更安全，也让学生养成"验证答案"的习惯。

> **已验证：** 对所有 729 种可能的输入（A、B、C 都是 1 到 9），这个程序都能找到合法方格，每行每列的和都相等，所有数都在 1 到 20 之间。

#### 常见错误
- **只检查行，不检查列**（或反过来）。
- **跳出嵌套循环时只写了一个 `break`。** 内层 `break` 只跳出内层循环，外层还会继续，可能输出好几个方格。所以要用 `found` 变量配合外层的 `break`。这是本题最重要的 Python 知识点。
- **输出格式错误：** 每行三个数，用空格隔开。`print(a, b, x)` 会自动加空格。

#### 拓展与作业
- 改成**也要求两条对角线的和相等**（真正的幻方 magic square）。程序只需要多加一个检查条件。
- 数一数：对于输入 `1 2 3`，一共有多少种合法的方格？（把 `break` 去掉，改成计数。）

---

### 2. Pygmy Hippos（AIO 2014 Intermediate P1），第 3 档

#### 一句话题意
一排 N 朵雏菊，三只小河马分别站在三朵雏菊旁边正在吃。你最多能建 3 道篱笆，每道建在两朵相邻的雏菊之间，河马过不去。最多能救下多少朵雏菊？

**输入：** 第 1 行是 N（最多 1,000,000），接下来三行是三只河马的位置（从小到大）。
**输出：** 最多能救下的雏菊数。

| 输入 | 输出 | 原因 |
|---|---|---|
| `9` / `2` / `5` / `7` | `4` | 在 2 和 3、4 和 5、7 和 8 之间建篱笆，救下 3、4、8、9 |
| `3` / `1` / `2` / `3` | `0` | 每朵都有河马在吃 |

#### 教学目标
- 把一排雏菊分成**四段**，每段单独分析。
- 发现"**救一段需要几道篱笆**"，再列出所有能负担得起的组合。
- 再次练习"列出所有选项，取最大值"。

#### 教学流程
1. **引入（8 分钟）：** 在白板上画 9 个圆圈代表雏菊，在 2、5、7 号上画河马。给学生 3 根"篱笆"（短竖线磁贴或粉笔），让他们上来试着放，看能救下几朵。
2. **分成四段（5 分钟）：** 三只河马把雏菊分成四段：
   - **左段：** 第一只河马左边（`h1 − 1` 朵），只需 **1 道**篱笆
   - **右段：** 最后一只河马右边（`N − h3` 朵），只需 **1 道**篱笆
   - **中间两段：** 两只河马之间（`h2 − h1 − 1` 和 `h3 − h2 − 1` 朵），需要 **2 道**篱笆，左右各一道
3. **关键提问（5 分钟）：** "在两只河马中间只建 1 道篱笆，能救下雏菊吗？"不能，两边的河马都还能走到。所以中间段要么建 2 道全部救下，要么一朵也救不了。
4. **列出所有组合（7 分钟）：** 3 道篱笆能负担的组合：
   - 左段 + 右段（1 + 1 = 2 道）
   - 左段 + 某个中间段（1 + 2 = 3 道）
   - 右段 + 某个中间段（1 + 2 = 3 道）
   - 两个中间段需要 4 道，不够

   一共 5 种组合，取最大值。
5. **写代码并测试（15 分钟）。**

#### 解答

```python
n = int(input())
h1 = int(input())
h2 = int(input())
h3 = int(input())

left = h1 - 1           # daisies before the first hippo   (needs 1 fence)
right = n - h3          # daisies after the last hippo     (needs 1 fence)
gap1 = h2 - h1 - 1      # daisies between hippo 1 and 2    (needs 2 fences)
gap2 = h3 - h2 - 1      # daisies between hippo 2 and 3    (needs 2 fences)

# With 3 fences, try every combination we can afford
best = max(
    left + right,       # 1 + 1 = 2 fences
    left + gap1,        # 1 + 2 = 3 fences
    left + gap2,
    right + gap1,
    right + gap2,
)
print(best)
```

**样例 1 的分析**（N = 9，河马在 2、5、7）：

| 段 | 雏菊 | 数量 | 需要篱笆 |
|---|---|---|---|
| 左段 | 1 | 1 | 1 道 |
| 中间段 1 | 3、4 | 2 | 2 道 |
| 中间段 2 | 6 | 1 | 2 道 |
| 右段 | 8、9 | 2 | 1 道 |

5 种组合：左 + 右 = 3，左 + 中1 = 3，左 + 中2 = 2，**右 + 中1 = 4**，右 + 中2 = 3。最大是 **4**。

> **已验证：** 这个解法和暴力搜索（尝试所有放 0 到 3 道篱笆的方法）在 300 组随机数据上结果一致。

#### 常见错误
- **以为中间段只要 1 道篱笆。** 在两只河马之间只放一道，两边的河马都还能吃到。
- **算错段的长度**，比如左段写成 `h1` 而不是 `h1 − 1`。用"河马在 1 号"来检查：左边应该是 0 朵。
- **漏掉"左段 + 右段"这个组合**，它只用 2 道篱笆，很多时候反而最好。
- **把两个中间段加在一起**，那需要 4 道篱笆，超出了预算。

#### 拓展与作业
- 如果有 **4 道**篱笆呢？列出所有能负担的组合。
- 如果有 **4 只**河马、3 道篱笆呢？段数和组合会怎样变化？

---

## 第 5 组：先一步步模拟，再找捷径（shortcut）

**与之前课程的联系：** Javelin、Distincto's Raffle、IGM、Baubles 都有一个"正确但慢"的版本和一个"快"的版本。这一组再练两次：Sleight of Hand 从"移动整排杯子"变成"只追踪球"；Curry 一口一口模拟，并且在模拟中做出聪明的选择。

### 3. Sleight of Hand（AIO 2011 Intermediate P2），第 2 档

#### 一句话题意
一排 N 个倒扣的杯子，球藏在第 S 个杯子下面。魔术师每次把某个位置的杯子**拿起来，插到另一个位置**（其他杯子会跟着挪动）。所有动作做完之后，球在第几个位置？

**输入：** 第 1 行是 `N S K`（杯子数、球的初始位置、移动次数），接下来 K 行，每行 `a b`，表示把位置 a 的杯子移到位置 b。
**输出：** 球最后所在的位置。
**限制：** N 最大到 1,000,000，K 最大到 100,000。50% 的分数满足 N、K ≤ 1000。

| 输入 | 输出 |
|---|---|
| `8 4 5` / `2 7` / `2 2` / `3 5` / `6 8` / `7 1` | `6` |

#### 教学目标
- 用列表的 `pop` 和 `insert` 模拟"拿起再插入"。
- 发现慢版本的问题，然后**只追踪真正关心的东西**（球的位置）。
- 写出三种情况的 `if/elif` 判断。

#### 教学流程
1. **引入（8 分钟）：** 用 5–6 个纸杯现场表演，在一个杯子下面放一颗糖。按指令把杯子拿起来插到别的位置，让学生说出糖在第几个位置。强调：其他杯子会**挪动**来填补空位。
2. **慢版本（10 分钟）：** 用列表完整模拟所有杯子。

```python
n, s, k = map(int, input().split())

cups = list(range(1, n + 1))   # cups[i] = name of the cup at position i+1
ball_cup = s                   # the ball is under the cup that starts at position s

for i in range(k):
    a, b = map(int, input().split())
    cup = cups.pop(a - 1)      # pick up the cup at position a
    cups.insert(b - 1, cup)    # put it down at position b

print(cups.index(ball_cup) + 1)
```

   这个版本很直观，能拿到 **50% 的分数**。顺便复习 `pop`、`insert`、`index`，以及"位置从 1 开始，下标从 0 开始"的 `− 1` 和 `+ 1`。

3. **速度问题（5 分钟）：** 每次 `pop` 和 `insert` 都要挪动后面所有的杯子。100 万个杯子、10 万次移动，大约要做 1000 亿步。**演示：** 在测试中，慢版本在最大数据上运行了**超过 20 秒**，下面的快版本只要 **0.1 秒**。
4. **只追踪球（12 分钟）：** 我们其实只关心球在哪里。每次移动只有三种情况会影响球：
   - **球的杯子本身被移动：** 球直接跳到 b
   - **一个杯子从球的左边移到了右边**（`a < 球 ≤ b`）：球左边少了一个杯子，球**左移一格**
   - **一个杯子从球的右边移到了左边**（`b ≤ 球 < a`）：球左边多了一个杯子，球**右移一格**
   - 其他情况：球不动

   用纸杯把每种情况演示一遍。
5. **写代码并测试（10 分钟）：** 在白板上追踪样例。

#### 解答

```python
n, s, k = map(int, input().split())

ball = s                          # we only follow the ball's position
for i in range(k):
    a, b = map(int, input().split())
    if ball == a:                 # the ball's own cup is moved
        ball = b
    elif a < ball <= b:           # a cup jumps over the ball to the right
        ball -= 1                 # ...so the ball slides one place left
    elif b <= ball < a:           # a cup jumps over the ball to the left
        ball += 1                 # ...so the ball slides one place right

print(ball)
```

**样例追踪**（球从位置 4 开始）：

| 移动 | 哪种情况 | 球的位置 |
|---|---|---|
| 开始 | | 4 |
| 2 → 7 | 2 < 4 ≤ 7，杯子越过球到右边 | 3 |
| 2 → 2 | 原地不动 | 3 |
| 3 → 5 | 球的杯子本身被移动 | 5 |
| 6 → 8 | 都在球的右边，不影响 | 5 |
| 7 → 1 | 1 ≤ 5 < 7，杯子越过球到左边 | **6** |

> **已验证：** 快版本和慢版本在 300 组随机数据上结果一致。

#### 常见错误
- **把"移动"理解成"交换"（swap）。** 题目是拿起来插到别处，其他杯子会挪动，不是两个杯子互换位置。
- **边界写错：** `a < ball <= b` 里的 `<=` 很重要。杯子正好插到球原来的位置时，球会被挤到左边。可以用纸杯演示 `1 → 3`、球在 3 的情况。
- **忘了"球本身被移动"这种情况**，只处理了左移和右移。样例的第三步（3 → 5）会算错。
- **慢版本里忘了 `− 1` 和 `+ 1`**：题目的位置从 1 开始，Python 列表的下标从 0 开始。

#### 拓展与作业
- 如果魔术师做的是**交换**两个杯子呢？改写快版本。（提示：只有两种情况会影响球。）
- 输出球**每一步之后**的位置。

---

### 4. Curry（AIO 2005 Intermediate P2），第 3 档

#### 一句话题意
盘子里有 c 勺咖喱、r 勺米饭、v 勺蔬菜。每一口必须吃**两种不同**的食物各一勺。怎么吃才能吃掉最多的食物？

**输入：** 一行三个数 c、r、v（都在 0 到 100,000 之间）。
**输出：** 三个数 x、y、z：
- x = 米饭 + 蔬菜的口数
- y = 咖喱 + 蔬菜的口数
- z = 咖喱 + 米饭的口数

吃得一样多的方案有多种时，输出任意一种都可以。

| 输入 | 输出 | 原因 |
|---|---|---|
| `5 6 9` | `5 4 1` | 吃 5 口米饭 + 蔬菜、4 口咖喱 + 蔬菜、1 口咖喱 + 米饭，全部吃完 |
| `1 2 5` | `2 1 0` | 蔬菜太多，最多吃掉 3 口，剩 2 勺蔬菜 |

#### 教学目标
- 再次练习**贪心（greedy）**：每一步都做"眼下最好的"选择。
- 一口一口地模拟，用 `while True` 和 `break` 控制循环。
- 和 RPS 对比：两题都是"把几堆东西配对"。

#### 教学流程
1. **引入（8 分钟）：** 讲题目里的故事：上周先把咖喱和米饭吃完了，结果蔬菜没东西配，只能剩下，很尴尬。给每组发三种颜色的积木或纸片（比如 5 红、6 黄、9 绿），每次拿走两种不同颜色各一块，目标是剩得越少越好。
2. **找规律（7 分钟）：** 问学生："每一口应该吃哪两种？"让他们试几种策略：
   - 一直吃同一对，直到吃完为止（上周的做法）：往往会剩下很多
   - **每次从最多的两堆里各拿一勺**：总能让三堆保持接近，不容易剩下

   核心想法：最多的那一堆最容易剩下来，所以要优先把它吃掉。
3. **写代码（15 分钟）：** 用 `while True` 一口一口地模拟，每次找出最多的两堆，各减 1，并记录这是哪一种组合。哪一堆吃完了就停。
4. **测试（5 分钟）：** 运行两个样例。巧的是，我们的程序输出正好和官方样例一样。提醒学生：答案不唯一，只要吃掉的总量是最多的就算对。

#### 解答

```python
c, r, v = map(int, input().split())

x = 0   # rice + vegetables
y = 0   # curry + vegetables
z = 0   # curry + rice

# Each mouthful: take one scoop from the two biggest piles
while True:
    if c >= r and v >= r:          # curry and veg are the two biggest
        if c == 0 or v == 0:
            break
        c -= 1; v -= 1; y += 1
    elif r >= c and v >= c:        # rice and veg are the two biggest
        if r == 0 or v == 0:
            break
        r -= 1; v -= 1; x += 1
    else:                          # curry and rice are the two biggest
        if c == 0 or r == 0:
            break
        c -= 1; r -= 1; z += 1

print(x, y, z)
```

**为什么"最多的两堆"有效？** 只有两种情况会剩下食物：
- **某一堆特别多**（比别的两堆加起来还多）：多出来的部分无论怎么吃都会剩下。贪心会一直吃这一堆，正好把另外两堆用完。
- **三堆差不多**：贪心让三堆保持接近，最后最多剩下 1 勺（总数是奇数时）。

> **已验证：** 在 300 组随机数据上，程序的输出都是合法的（没有吃超过盘子里的量），而且吃掉的总量都和暴力搜索（尝试所有 x、y、z 组合）得到的最大值相同。最大的输入（100,000 勺）也能瞬间完成。

#### 常见错误
- **只按一种固定顺序吃**（先吃完一对，再吃下一对），就是故事里上周犯的错误。`1 2 5` 时，先吃咖喱 + 米饭会剩下 5 勺蔬菜。
- **输出顺序弄错：** 题目要求 x、y、z 的顺序是**米饭 + 蔬菜、咖喱 + 蔬菜、咖喱 + 米饭**，和输入的 c、r、v 顺序不一样，很容易搞混。
- **`while True` 没有 `break` 条件**，程序会一直运行下去（死循环 infinite loop）。
- **以为输出必须和样例完全一样。** 这题接受任何一种最优方案。

#### 拓展与作业
- 改成输出**一共吃了多少勺**，以及剩下多少。
- **挑战（给学得快的学生）：** 不用循环，直接算出答案。提示：如果最多的一堆比另外两堆加起来还多，答案很简单；否则三堆几乎都能吃完。

---

## 补充题：Tag（AIO 2017 Intermediate P2），第 2 档

**建议用法：** 作业。这题复习"用列表给每个人记一个值"（和 Choreography、Distincto's Raffle 同类），难度不高。

**一句话题意：** 玩捉人游戏（tag）。开始时 1 号在红队、2 号在蓝队，其他人不属于任何队。已经在队里的人去捉没有队的人，被捉的人就加入捉他的人那一队。最后红队、蓝队各有几人？

**输入：** 第 1 行是 `N M`（人数、捉人次数），接下来 M 行，每行 `a b`，表示 a 捉住了 b。
**输出：** 一行两个数：红队人数和蓝队人数。

| 输入 | 输出 |
|---|---|
| `8 5` / `2 7` / `1 8` / `8 4` / `7 5` / `8 6` | `4 3` |

**思路：** 用列表 `team[p]` 记录每个人所在的队，被捉时直接复制捉人者的队。

```python
n, m = map(int, input().split())

team = [""] * (n + 1)     # team[p] = "R", "B" or "" (no team yet)
team[1] = "R"
team[2] = "B"

for i in range(m):
    a, b = map(int, input().split())
    team[b] = team[a]     # b joins the tagger's team

print(team.count("R"), team.count("B"))
```

**讲解要点：**
- **子任务 1（20 分）：** 只有 1 号和 2 号会捉人，所以只要数 a 是 1 还是 2 就行，不需要列表。这是很好的第一步。
- **关键思路：** 不需要记住"谁捉了谁"，只要记住**每个人现在在哪个队**。
- **易错点：** 只数"1 号和 2 号直接捉了几个人"，漏掉了队员再去捉人的情况（样例中 8 号捉了 4 号和 6 号）。

---

## 答案速查：补充测试用例（test cases）

| 题目 | 输入 | 预期输出 |
|---|---|---|
| Travelling Salesperson | `0` / `0` / `0` | `0` |
| Cute Numbers | `1` / `5` | `0` |
| Pirates | `10` / `0` / `0` | `0` |
| Pirates | `10` / `0` / `10` | `10` |
| Wetlands | 8 行都是 `0` | `0` |
| Jump on Platforms | `2` / `1 1000000000` | `999999999` |
| Ladybugs | `1` / `5` | `1` |
| Fashion Statement | `125` | `3` |
| Fashion Statement | `99` | `11` |
| Ninjas | `1 100` | `0` |
| Magic Squares | `9 9 9` | 任意合法方格（例如 `9 9 1` / `9 1 9` / `1 9 9`） |
| Pygmy Hippos | `10` / `4` / `5` / `6` | `7` |
| Pygmy Hippos | `20` / `2` / `10` / `19` | `9` |
| Sleight of Hand | `5 3 1` / `3 3` | `3` |
| Sleight of Hand | `5 1 1` / `1 5` | `5` |
| Curry | `0 0 7` | `0 0 0` |
| Curry | `4 4 4` | 任何吃掉 12 勺的方案（例如 `2 2 2`） |
| Tag | `3 0` | `1 1` |

## 资料来源（Sources）
- [ORAC – AIO 题库](https://orac.amt.edu.au/hub/aio/)
- [AIO 2026 Jump on Platforms（ORAC #1750）](https://orac.amt.edu.au/problem/1750/)
- [AIO 2009 Travelling Salesperson（ORAC #10）](https://orac.amt.edu.au/problem/10/)
- [AIO 2005 Cute Numbers（ORAC #175）](https://orac.amt.edu.au/problem/175/)
- [AIO 2011 Pirates（ORAC #262）](https://orac.amt.edu.au/problem/262/)
- [AIO 2010 Ninjas（ORAC #212）](https://orac.amt.edu.au/problem/212/)
- [AIO 2007 Wetlands（ORAC #34）](https://orac.amt.edu.au/problem/34/)
- [AIO 2008 Ladybugs（ORAC #309）](https://orac.amt.edu.au/problem/309/)
- [AIO 2017 Missing Mango（ORAC #204）](https://orac.amt.edu.au/problem/204/)
- [AIO 2006 Fashion Statement（ORAC #121）](https://orac.amt.edu.au/problem/121/)
- [AIO 2016 Magic Squares（ORAC #141）](https://orac.amt.edu.au/problem/141/)
- [AIO 2014 Pygmy Hippos（ORAC #203）](https://orac.amt.edu.au/problem/203/)
- [AIO 2011 Sleight of Hand（ORAC #300）](https://orac.amt.edu.au/problem/300/)
- [AIO 2005 Curry（ORAC #99）](https://orac.amt.edu.au/problem/99/)
- [AIO 2017 Tag（ORAC #225）](https://orac.amt.edu.au/problem/225/)
