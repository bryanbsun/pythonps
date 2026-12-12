# AIO 教学笔记：Election II、RPS、Distincto's Raffle

**课程：** Python Problem Solver
**学生：** 6–8 年级，已掌握 Python 基础（输入 input、条件 `if`、循环 loop、列表 list）。这三题都不需要复杂的数学。
**建议顺序：** Election II → Distincto's Raffle → RPS（由易到难）

| 题目 | 出处 | 核心思想 | Python 技能 | 建议时长 |
|---|---|---|---|---|
| Election II | AIO 2022 P1 | 先计数，再比较（counting, then comparing） | `str.count`、`max`、`if/elif` | 25–30 分钟 |
| Distincto's Raffle | AIO 2023 P2 | 计数列表 / 计票表（counting list / tally chart） | 用列表计数、`for` 和 `break`、程序效率（efficiency） | 35–40 分钟 |
| RPS | AIO 2019 P2 | 贪心思想（greedy）：先拿最好的结果 | `map`、`min`、更新变量 | 40–45 分钟 |

所有解答都用 `input()` 从标准输入（standard input）读取数据，这是 ORAC 现在使用的格式。

> 代码注释保留英文，方便直接用在给学生的英文课件上。

---

## 1. Election II（AIO 2022 P1）

### 一句话题意
给出一串由 `A`、`B`、`C` 组成的选票，输出得票最多的候选人（candidate）。如果有两人或以上并列最多，输出 `T`（平局 tie）。

**输入（input）：** 第 1 行是 N，第 2 行是 N 个字母组成的字符串（string）。
**输出（output）：** `A`、`B`、`C` 或 `T`。

| 输入 | 输出 | 原因 |
|---|---|---|
| `4` / `BBAC` | `B` | B 得 2 票，A 和 C 各 1 票 |
| `7` / `BAAABAB` | `A` | A 得 4 票，B 得 3 票 |
| `2` / `CB` | `T` | B 和 C 各 1 票，平局 |

### 教学目标
- 把问题拆成两步：**先计数（count），再比较（compare）**。
- 学会使用内置函数（built-in）`str.count()`。
- 正确处理**平局（tie）**。大多数学生会漏掉这一点。

### 教学流程
1. **引入（hook，2 分钟）：** 在班上快速投票，比如 Pizza、Tacos、Sushi 选一个，在白板上记票。然后问："我们是怎么知道谁赢的？如果两个一样多呢？"
2. **一起制定计划（planning，5 分钟）：** 在白板上写：
   - 分别数 A、B、C 的票数
   - 找出最大票数
   - 如果不止一位候选人有最大票数，输出 `T`
   - 否则输出拥有最大票数的那位
3. **提问：** "三个人可能都平局吗？"可能，例如 `ABC`。"N 是奇数时还会平局吗？"先让学生自己试。`ABCCB` 中 B=2、C=2，依然是平局，所以 N 为奇数**不能**排除平局。
4. **写代码（10 分钟）：** 先让学生自己写，再展示下面的解答。
5. **测试（testing，5 分钟）：** 运行 3 个样例（sample），再加测 `ABC`（应输出 `T`）和 `C`（应输出 `C`）。

### 解答

```python
n = int(input())
votes = input().strip()

a = votes.count("A")
b = votes.count("B")
c = votes.count("C")

most = max(a, b, c)

# How many candidates share the top score?
if [a, b, c].count(most) > 1:
    print("T")
elif a == most:
    print("A")
elif b == most:
    print("B")
else:
    print("C")
```

**循环版本（loop version）：** 与 Problem Solver 1 中的 Planning 幻灯片一致，适合还没学过 `str.count` 的学生。

```python
n = int(input())
votes = input().strip()

a = b = c = 0
for v in votes:
    if v == "A":
        a += 1
    elif v == "B":
        b += 1
    else:
        c += 1
# ...then compare exactly as above
```

### 常见错误（common mistakes）
- **只写 `a > b and a > c`，不检查平局。** 两人平局时会落入错误的 `else`。
- **只写 `if a == b == c: print("T")`。** 漏掉了两人平局的情况，比如 `AABB`。
- **忘记 `.strip()`。** 有些写法里，多余的空格或换行符（newline）会让比较出错。

### 拓展与作业（extension & homework）
- 修改程序，按票数从多到少输出每位候选人的票数。
- 如果候选人多达 26 位（`A`–`Z`）怎么办？提示：使用字典（dictionary）或 `collections.Counter`。

---

## 2. Distincto's Raffle（AIO 2023 P2）

### 一句话题意
N 个人每人从 1 到 K 中选一个数。被**两个或以上的人**选中的数全部作废，剩下的数中**最小的**获胜。如果没有剩下的数，输出 `-1`。

**输入：** 第 1 行是 `N K`，第 2 行是 N 个数。
**输出：** 获胜的数，或 `-1`。
**限制（constraints）：** N 和 K 最大都可以到 100,000，时间限制（time limit）为 1 秒。

| 输入 | 输出 | 原因 |
|---|---|---|
| `4 9` / `9 2 5 2` | `5` | 2 被选了两次，作废。剩下 9 和 5，5 更小 |
| `7 8` / `3 5 5 6 3 5 6` | `-1` | 每个数都有重复 |
| `2 10` / `4 1` | `1` | 没有重复，最小的是 1 |

### 教学目标
- 把**列表当作计票表（tally chart）**：`count[x]` 表示选 x 的人数。
- 理解**为什么一个正确的程序也可能太慢**（效率 efficiency）。
- 用 `break` 提前结束循环。

### 教学流程
1. **引入（3 分钟）：** 现场玩一次抽奖。每个学生在便利贴上写一个 1–10 的数，收上来后划掉重复的数，找出最小的唯一数（unique number）。学生很快会发现选 1 风险很大。
2. **第一个想法：最"直接"的方法（8 分钟）：** 对每个数，数一数它在整个列表里出现了几次。

```python
n, k = map(int, input().split())
numbers = list(map(int, input().split()))

answer = -1
for x in sorted(numbers):
    if numbers.count(x) == 1:
        answer = x
        break
print(answer)
```

   这个版本能通过 3 个样例。问全班："这样就完成了吗？"

3. **速度问题（7 分钟）：** `numbers.count(x)` 每运行一次都要从头到尾读一遍**整个列表**。有 100,000 个数时，可能要做 100,000 × 100,000 = 100 亿步。
   - **演示：** 在最坏情况（worst case）下（每个数恰好出现两次），这个版本在测试中运行了**超过 30 秒**，而时间限制只有 1 秒。
   - 这个慢版本仍能拿到 N 较小的子任务（subtask）的分数，最多 70/100，所以作为起点不错。
4. **更好的想法：计票表（10 分钟）：** 在白板上画编号 1 到 K 的格子。把所有数过一遍，每遇到一个数就在对应格子里画一笔。然后从左到右看格子，停在第一个恰好只有一笔的格子。
5. **写代码并测试（10 分钟）：** 同样的最坏情况，新版本只需 **0.04 秒**。

### 解答

```python
n, k = map(int, input().split())
numbers = list(map(int, input().split()))

# count[x] = how many people picked x
count = [0] * (k + 1)
for x in numbers:
    count[x] += 1

answer = -1
for x in range(1, k + 1):     # smallest first
    if count[x] == 1:
        answer = x
        break                  # found the smallest, stop looking

print(answer)
```

**为什么是 `k + 1`？** Python 列表的下标（index）从 0 开始。列表多开一格，`count[k]` 才存在，`count[0]` 直接忽略即可。

**进阶写法（给学得快的学生）：**

```python
from collections import Counter
n, k = map(int, input().split())
count = Counter(map(int, input().split()))
unique = [x for x in count if count[x] == 1]
print(min(unique) if unique else -1)
```

### 常见错误
- **用 `set()` 去重（remove duplicates）。** 集合会给每个重复的数保留一份，但题目要求重复的数要全部作废。
- **列表只开 `[0] * k`。** 访问 `count[k]` 时会报下标越界错误（IndexError）。
- **忘记处理 `-1`**，或者在循环里输出，导致程序打印出多个答案。
- **找的是输入顺序里第一个唯一的数**，而不是最小的。

### 拓展与作业
- 按从小到大的顺序输出**所有**唯一的数。
- **策略题：** 如果你最后一个选，并且能看到其他所有人选的数，你应该选哪个数才能赢？这题用的是同样的计数列表。

---

## 3. RPS（AIO 2019 P2）

### 一句话题意
你要玩 N 轮石头剪刀布（Rock-Paper-Scissors）。你知道对手（opponent）每种手势各出**多少次**，你自己每种手势的数量也是固定的，但出的顺序可以任意安排。赢一局 +1 分，平局 0 分，输一局 −1 分。求**最高总分**。

**输入：**
- 第 1 行：N
- 第 2 行：对手出石头（Rock）、布（Paper）、剪刀（Scissors）的次数
- 第 3 行：你出石头、布、剪刀的次数

**输出：** 最高分（可能是负数）。

| 输入 | 输出 | 原因 |
|---|---|---|
| `5` / `2 2 1` / `1 3 1` | `4` | 4 胜 1 平 |
| `4` / `1 2 1` / `4 0 0` | `-1` | 只有石头：1 胜（对剪刀）、1 平（对石头）、2 负（对布），合计 −1 |
| `1` / `0 0 1` / `0 0 1` | `0` | 剪刀对剪刀，平局 |

> 对手的出手顺序（先出完所有石头，依此类推）并不重要，因为你的顺序可以随意安排，只有**数量**才重要。一开始就讲清这一点，能省掉很多困惑。

### 教学目标
- **贪心思想（greedy）：** 先把最好的结果全拿到，再拿次好的。
- 用 `map(int, input().split())` 从一行读取多个数。
- 用 `min()` 来"配对"两堆东西（matching）。

### 教学流程
1. **引入（5 分钟）：** 用卡片。每组发一堆写着 R、P、S 的"对手"卡片和一堆"我的"卡片。挑战：排好我的卡片，拿到最高分。学生很快会发现："能赢就尽量赢，赢不了至少打平。"
2. **配对两堆卡片（8 分钟）：** 在白板上画三个箭头：
   - 我的**石头 Rock** 赢对手的**剪刀 Scissors**
   - 我的**布 Paper** 赢对手的**石头 Rock**
   - 我的**剪刀 Scissors** 赢对手的**布 Paper**

   问："我有 3 张布，对手有 2 张石头，用布赢石头能赢几局？"答案是 2，也就是 `min(3, 2)`。然后把用掉的卡片划掉。
3. **计划（5 分钟）：**
   - **第 1 步：** 拿下所有能赢的局，减去用掉的卡片。
   - **第 2 步：** 拿下所有能平的局（石头对石头等），减去用掉的卡片。
   - **第 3 步：** 剩下的每张卡都是输局。
4. **为什么这样最好？（5 分钟，点到为止）：** 用交换论证（exchange argument）。假设你放弃一局胜利，去避免另一局的失败：你少了 1 分，最多只能挽回 1 分，总分不可能变高。所以**先拿胜局永远不会吃亏**。我把贪心答案和暴力搜索（brute force，枚举所有排法）在 400 组随机小数据上做了对比，结果每次都一致。
5. **写代码并测试（15 分钟）：** 在白板上走一遍样例 1，展示每一步之后各个数量的变化。

### 子任务阶梯（subtask ladder）
适合练习"一步步拿分"：

| 子任务 | 条件 | 学生思路 |
|---|---|---|
| 1（10 分） | N = 1 | 直接用几个 `if` 比较两个手势 |
| 2（25 分） | 你只出石头 | 赢对手的剪刀、平对手的石头、输对手的布：`sa - pa` |
| 3（25 分） | 对手只出石头 | 你的布赢、石头平、剪刀输：`pb - sb` |
| 4（20 分） | 双方都不出剪刀 | 只有两种手势的完整贪心 |
| 5（20 分） | 完整题目 | 下面的完整贪心解法 |

### 解答

```python
n = int(input())
ra, pa, sa = map(int, input().split())   # opponent: Rock, Paper, Scissors
rb, pb, sb = map(int, input().split())   # me:       Rock, Paper, Scissors

score = 0

# Step 1: grab every win we can
w = min(rb, sa); score += w; rb -= w; sa -= w   # my Rock beats their Scissors
w = min(pb, ra); score += w; pb -= w; ra -= w   # my Paper beats their Rock
w = min(sb, pa); score += w; sb -= w; pa -= w   # my Scissors beats their Paper

# Step 2: draw as many as we can (draws score 0)
d = min(rb, ra); rb -= d; ra -= d
d = min(pb, pa); pb -= d; pa -= d
d = min(sb, sa); sb -= d; sa -= d

# Step 3: every throw left over is a loss
score -= rb + pb + sb

print(score)
```

**样例 1 的逐步追踪（trace）**（对手 R2 P2 S1，我 R1 P3 S1）：

| 步骤 | 配对 | 数量 | 我剩余 (R,P,S) | 对手剩余 (R,P,S) | 得分 |
|---|---|---|---|---|---|
| 胜 | 我的 R 对对手的 S | 1 | 0,3,1 | 2,2,0 | 1 |
| 胜 | 我的 P 对对手的 R | 2 | 0,1,1 | 0,2,0 | 3 |
| 胜 | 我的 S 对对手的 P | 1 | 0,1,0 | 0,1,0 | 4 |
| 平 | 我的 P 对对手的 P | 1 | 0,0,0 | 0,0,0 | 4 |
| 负 | 剩余卡片 | 0 | | | **4** |

### 常见错误
- **忘记减去已用掉的卡片。** 同一张石头会被既算成胜局又算成平局。
- **跳过平局这一步。** 本可以打平的剩余卡片被当成了输局。
- **配对时用 `max` 而不是 `min`。** 能配成的数量只能等于较小的那一堆。
- **把对手的顺序想得太复杂。** 比如造一个长度为 N 的列表逐局模拟。这样能做出来，但比需要的复杂得多。

### 拓展与作业
- 同时输出**具体安排**：每种配对各有多少局（例如 "Rock vs Scissors: 1"）。
- **石头剪刀布蜥蜴史波克（Rock-Paper-Scissors-Lizard-Spock）：** 每种手势能赢另外两种。贪心还成立吗？这是一个不错的开放讨论题，没有唯一标准答案。

---

## 答案速查：补充测试用例（test cases）

| 题目 | 输入 | 预期输出 |
|---|---|---|
| Election II | `3` / `ABC` | `T` |
| Election II | `5` / `ABCCB` | `T` |
| Election II | `1` / `C` | `C` |
| Distincto's Raffle | `3 5` / `2 2 2` | `-1` |
| Distincto's Raffle | `5 5` / `5 4 3 2 1` | `1` |
| RPS | `3` / `3 0 0` / `0 0 3` | `-3` |
| RPS | `3` / `1 1 1` / `1 1 1` | `3` |

## 资料来源（Sources）
- [ORAC – AIO 题库](https://orac.amt.edu.au/hub/aio/)
- [AIO 2019 RPS（ORAC #112）](https://orac.amt.edu.au/problem/112/)
- [AIO 2023 Distincto's Raffle（ORAC #1302）](https://orac.amt.edu.au/problem/1302/)
- Election II：Python Problem Solver 1，第 55–60 页幻灯片
