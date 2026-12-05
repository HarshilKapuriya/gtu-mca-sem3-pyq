"""Curated syllabus enhancements, groupings, and 7-mark exam-ready solutions for DAA (MC03094011)."""

SUBJECT_META = {
    "slug": "daa",
    "shortName": "DAA",
    "accentColor": "#2563eb",
    "unitOverrides": {
        1: {
            "title": "Introduction & Growth of Functions",
            "topics": [
                "Role of Algorithms in Computing",
                "Insertion Sort & Algorithm Analysis",
                "Asymptotic Notations (Big-O, Ω, Θ)",
                "Standard Notations & Common Functions",
            ],
        },
        2: {
            "title": "Divide-and-Conquer & Probabilistic Analysis",
            "topics": [
                "Maximum-Subarray Problem",
                "Strassen's Matrix Multiplication",
                "Substitution, Recursion-Tree & Master Methods",
                "Hiring Problem & Randomized Algorithms",
            ],
        },
        3: {
            "title": "Dynamic Programming",
            "topics": [
                "Elements of Dynamic Programming",
                "Rod Cutting Problem",
                "Matrix-Chain Multiplication",
                "Longest Common Subsequence (LCS)",
                "Optimal Binary Search Trees (OBST)",
            ],
        },
        4: {
            "title": "Greedy Algorithms, MST & Shortest Paths",
            "topics": [
                "Fractional vs. 0/1 Knapsack",
                "Job Sequencing with Deadlines",
                "Activity-Selection Problem",
                "Kruskal's & Prim's MST Algorithms",
                "Bellman-Ford & Dijkstra's Shortest Paths",
            ],
        },
        5: {
            "title": "Backtracking & Branch-and-Bound",
            "topics": [
                "BFS vs. DFS Graph Traversals",
                "N-Queens (4-Queens & 8-Queens)",
                "M-Coloring & Hamiltonian Circuits",
                "8-Puzzle & 0/1 Knapsack (Branch & Bound)",
                "Travelling Salesman Problem (TSP)",
            ],
        },
    },
}

QUESTIONS = [
    {
        "id": "daa-01",
        "unitNumber": 1,
        "topics": ["Asymptotic Notations (Big-O, Ω, Θ)"],
        "coreRelevance": 13,
        "primaryQuestion": "What is Asymptotic notation? Differentiate between Big-O, Omega (Ω), and Theta (Θ) notations with examples.",
        "sources": [("Winter 2025", "Q.5 (b)"), ("Summer 2026", "Q.1 (b)")],
        "solution": r"""### 1. Introduction / Definition
**Asymptotic notation** is a simple math tool used to describe how fast an algorithm runs (or how much memory it uses) when the input size $n$ becomes very big ($n \to \infty$). Instead of counting exact seconds on one specific laptop, it drops small extra numbers and focuses on the **main growth term**, letting us compare two algorithms fairly on *any* computer.

---

### 2. Detailed Explanation
The three main notations measure the **worst**, **best**, and **exact** growth limits of a function $f(n)$:

1. **Big-O Notation ($O$) — Upper Limit (Worst Case):**
   - Tells us the **slowest** an algorithm will ever get (**"at most"** this much time).
   - **Rule:** $f(n) = O(g(n))$ if there exist positive constants $c > 0$ and $n_0 > 0$ such that $0 \le f(n) \le c \cdot g(n)$ for all $n \ge n_0$.
   - *Why used:* Gives a safe guarantee that the program will never be slower than $c \cdot g(n)$.
2. **Big-Omega Notation ($\Omega$) — Lower Limit (Best Case):**
   - Tells us the **minimum** time an algorithm must take (**"at least"** this much time).
   - **Rule:** $f(n) = \Omega(g(n))$ if there exist positive constants $c > 0$ and $n_0 > 0$ such that $0 \le c \cdot g(n) \le f(n)$ for all $n \ge n_0$.
   - *Why used:* Shows the fastest possible luck/best-case limit.
3. **Theta Notation ($\Theta$) — Tight / Exact Limit:**
   - Traps $f(n)$ from both top and bottom, showing the **exact growth speed** when best case and worst case match.
   - **Rule:** $f(n) = \Theta(g(n))$ if there exist positive constants $c_1, c_2 > 0$ and $n_0 > 0$ such that $0 \le c_1 g(n) \le f(n) \le c_2 g(n)$ for all $n \ge n_0$.
4. **Common Speed Order (Fastest to Slowest):**
   - **$O(1)$ (Constant) < $O(\log n)$ (Log) < $O(n)$ (Linear) < $O(n \log n)$ < $O(n^2)$ < $O(n^3)$ < $O(2^n)$ < $O(n!)$**.
   - *Easy Library Analogy:* If someone tells you *"the book is on shelf 5"*, grabbing it takes **$O(1)$** whether the library has 10 or 10 lakh books! Searching shelf-by-shelf takes **$O(n)$**.
5. **Why It Beats Stopwatch Timing:**
   - A faster CPU only multiplies time by a fixed constant; Big-O tells us how badly the algorithm slows down when data grows from 1,000 items to 10 million items.

---

### 3. Visual Curves & Comparison Table

```text
  Big-O: f(n) <= c*g(n)        Big-Omega: f(n) >= c*g(n)     Theta: c1*g(n) <= f(n) <= c2*g(n)
    ^      c*g(n)                ^      f(n)                   ^         c2*g(n)
    |     /                      |     /                       |        /  f(n)
    |    /  f(n)                 |    /  c*g(n)                |       /  /  c1*g(n)
    |   /  /                     |   /  /                      |      /  /  /
    +--------n0------> n         +--------n0------> n          +---------n0------> n
```

| Feature | Big-O ($O$) | Big-Omega ($\Omega$) | Big-Theta ($\Theta$) |
|---|---|---|---|
| **Plain Meaning** | **Upper limit** ("at most") | **Lower limit** ("at least") | **Tight middle band** ("exact speed") |
| **Usually Shows** | **Worst-case** time | **Best-case** time | When best & worst cases match |
| **Math Inequality ($\forall n \ge n_0$)** | $0 \le f(n) \le c \cdot g(n)$ | $0 \le c \cdot g(n) \le f(n)$ | $0 \le c_1 g(n) \le f(n) \le c_2 g(n)$ |
| **Real Example** | Linear search finding a missing key: $O(n)$ | Linear search finding key at `arr[0]`: $\Omega(1)$ | Reading attendance of all $n$ students: $\Theta(n)$ |

---

### 4. Step-by-Step Code & Math Examples
1. **Simple C Loop Examples:**
   ```c
   // Single loop running n times -> always n steps -> Theta(n)
   for (int i = 0; i < n; i++) {
       printf("%s\n", student[i]);
   }

   // Nested loop -> always n * n = n^2 steps -> Theta(n^2)
   for (int i = 0; i < n; i++) {
       for (int j = 0; j < n; j++) {
           printf("*");
       }
   }
   ```
2. **Easy Proof Example:** Prove $f(n) = 3n^2 + 5n + 2 = \Theta(n^2)$:
   - *Top limit ($O$):* For $n \ge 1$, $3n^2 + 5n + 2 \le 3n^2 + 5n^2 + 2n^2 = 10n^2 \implies c_2 = 10, n_0 = 1$.
   - *Bottom limit ($\Omega$):* For $n \ge 1$, $3n^2 + 5n + 2 \ge 3n^2 \implies c_1 = 3, n_0 = 1$.
   - Because $3n^2 \le f(n) \le 10n^2$ for all $n \ge 1$, **$f(n) = \Theta(n^2)$**.

---

### 5. Applications & Limitations
- **Uses:** Guessing worst-case speed before coding, comparing two algorithms fairly, and picking the right data structure for big data.
- **Limitations:** Ignores small fixed numbers, so when $n$ is tiny (like 10 items), an $O(n^2)$ Insertion Sort can actually beat $O(n \log n)$ Merge Sort in real life!

---

### 6. Exam Memory Hook
- **$O$ = "At Most"** (Ceiling / Worst Case).
- **$\Omega$ = "At Least"** (Floor / Best Case).
- **$\Theta$ = "Exact Sandwich"** ($c_1 g(n) \le f(n) \le c_2 g(n)$).
- **Speed Order:** $O(1) < O(\log n) < O(n) < O(n \log n) < O(n^2) < O(n^3) < O(2^n) < O(n!)$.""",
        "examTip": "Draw all 3 graphs ($O, \\Omega, \\Theta$), write the 3 math rules with constants $c, n_0$, and include both loop examples and the speed ranking.",
    },
    {
        "id": "daa-02",
        "unitNumber": 1,
        "topics": ["Role of Algorithms in Computing", "Insertion Sort & Algorithm Analysis"],
        "coreRelevance": 12,
        "primaryQuestion": "What is an Algorithm? Explain the role of algorithms in computing and demonstrate algorithm analysis using Insertion Sort.",
        "sources": [("Winter 2025", "Q.1 (a)"), ("Summer 2026", "Q.1 (a)")],
        "solution": r"""### 1. Introduction / Definition
An **algorithm** is a finite, step-by-step recipe of clear instructions that takes zero or more inputs, does work in order, and produces the right answer in a limited amount of time. **Algorithm analysis** checks how much **time** (CPU steps) and **memory** an algorithm needs as the input size $n$ grows.

---

### 2. Detailed Explanation

#### A. Five Must-Have Qualities of Any Algorithm
1. **Input:** Takes 0 or more given values before starting.
2. **Output:** Must give back at least 1 clear result.
3. **Definiteness (Clearness):** Every step must be crystal-clear with zero guesswork.
4. **Finiteness (Must Stop):** It cannot run forever—it must finish after a set number of steps.
5. **Effectiveness:** Every step must be simple enough to do on paper or by a basic computer.

#### B. Why Algorithms Matter So Much in Computing
6. **Smart Code Beats Expensive Hardware:** A good $O(n \log n)$ sort like Merge Sort on an ordinary laptop easily beats a slow $O(n^2)$ Insertion Sort on a supercomputer when sorting 10 lakh numbers! Good algorithms save huge time, battery, and cloud server bills.
7. **Everywhere in Daily Life:** Algorithms run Google Maps routes (Dijkstra), DNA matching (LCS), internet security/encryption, ZIP compression (Huffman), and search engines.

#### C. How We Analyze Insertion Sort (Step-Counting Method)
8. Using a simple 1-CPU computer model (**RAM model**), each code line takes a tiny fixed cost $c_k$. Total running time $T(n)$ equals the sum of `(line cost) × (how many times that line runs)`.

---

### 3. Insertion Sort Code & Line-by-Line Cost Table

```text
INSERTION-SORT(A, n)                         Cost   How Many Times It Runs
1. for j = 2 to n:                            c1    n
2.     key = A[j]                             c2    n - 1
3.     // Insert A[j] into sorted left side A[1..j-1]
4.     i = j - 1                              c4    n - 1
5.     while i > 0 and A[i] > key:            c5    sum(j=2..n) t_j
6.         A[i + 1] = A[i]                    c6    sum(j=2..n) (t_j - 1)
7.         i = i - 1                          c7    sum(j=2..n) (t_j - 1)
8.     A[i + 1] = key                         c8    n - 1
```

$$T(n) = c_1 n + c_2(n-1) + c_4(n-1) + c_5 \sum_{j=2}^{n} t_j + c_6 \sum_{j=2}^{n} (t_j - 1) + c_7 \sum_{j=2}^{n} (t_j - 1) + c_8(n-1)$$

| Case | Input Condition | $t_j$ Value | Final Formula Type | Speed Class |
|---|---|---|---|---|
| **Best Case** | List is **already sorted** | $t_j = 1$ (inner loop stops at once) | $a n + b$ (straight line) | **$\Theta(n)$** |
| **Worst Case** | List is **reverse sorted** | $t_j = j \implies \sum_{j=2}^n j = \frac{n(n+1)}{2} - 1$ | $a n^2 + b n + c$ (square) | **$\Theta(n^2)$** |
| **Average Case** | Random shuffled list | $t_j \approx j/2$ (halfway back) | About half of worst case | **$\Theta(n^2)$** |

---

### 4. Step-by-Step Working Example of Insertion Sort
Think of sorting playing cards in your hand one by one! Sort $A = [5, 2, 4, 6, 1, 3]$:
- **$j=2$ (`key = 2`):** `2 < 5`, slide `5` right $\to$ **`[2, 5, 4, 6, 1, 3]`**
- **$j=3$ (`key = 4`):** `4 < 5`, slide `5` right $\to$ **`[2, 4, 5, 6, 1, 3]`**
- **$j=4$ (`key = 6`):** `6 > 5`, already right (0 shifts!) $\to$ **`[2, 4, 5, 6, 1, 3]`**
- **$j=5$ (`key = 1`):** Slides `6, 5, 4, 2` right $\to$ **`[1, 2, 4, 5, 6, 3]`**
- **$j=6$ (`key = 3`):** Slides `6, 5, 4` right $\to$ **Sorted: `[1, 2, 3, 4, 5, 6]`**.

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Very easy to code, needs no extra array (**$O(1)$ space / in-place**), keeps equal numbers in their original order (**stable**), and runs super fast **$O(n)$** if the list is mostly sorted.
- **Disadvantages:** Slow $\Theta(n^2)$ when sorting huge random lists.
- **Uses:** Built directly inside **Python (`Timsort`)** and **C++ (`Introsort`)** to finish off small list pieces ($n \le 32$).

---

### 6. Exam Memory Hook
- **5 Algorithm Rules:** *Input, Output, Clear (Definiteness), Must Stop (Finiteness), Simple (Effectiveness)*.
- **Main Lesson:** Smart algorithms beat faster CPUs when $n$ is huge!
- **Insertion Sort Speeds:** Best **$\Theta(n)$**, Worst/Avg **$\Theta(n^2)$**, Extra Space **$O(1)$**.
- Remember the $t_j$ count in the `while` loop (`t_j = 1` sorted vs `t_j = j` reverse sorted).""",
        "examTip": "List the 5 properties, give the Merge Sort vs Insertion Sort hardware example, and derive **Best $\\Theta(n)$** & **Worst $\\Theta(n^2)$** cleanly.",
    },
    {
        "id": "daa-03",
        "unitNumber": 2,
        "topics": ["Maximum-Subarray Problem"],
        "coreRelevance": 12,
        "primaryQuestion": "Explain the Maximum Subarray Problem. Describe how the Divide-and-Conquer approach is used to solve it with an example.",
        "sources": [("Winter 2025", "Q.1 (b)"), ("Summer 2026", "Q.2 (a)")],
        "solution": r"""### 1. Introduction / Definition
Given an array $A[low \dots high]$ holding positive and negative numbers, the **Maximum Subarray Problem** asks us to find a **side-by-side slice of elements** $A[i \dots j]$ ($low \le i \le j \le high$) that adds up to the **biggest possible sum**. Using **Divide-and-Conquer**, we speed this up from slow $\Theta(n^2)$ checking down to **$\Theta(n \log n)$**.

---

### 2. Detailed Explanation: How Divide-and-Conquer Solves It
Divide-and-Conquer splits a big problem in half (**Divide**), solves each half (**Conquer**), and joins the answers (**Combine**):

1. **Divide:** Cut the array right at the middle $mid = \lfloor (low + high) / 2 \rfloor$ into a **Left Half** $A[low \dots mid]$ and a **Right Half** $A[mid+1 \dots high]$.
2. **Only 3 Places the Best Slice Can Live:**
   - **Option 1 (All Left):** Completely inside the Left Half.
   - **Option 2 (All Right):** Completely inside the Right Half.
   - **Option 3 (Crosses the Middle):** Starts on the left side and stretches across $mid$ and $mid+1$ into the right side!
3. **Conquer:** Recursively find the best slice inside the Left Half and Right Half. (Base case: if there is only **1 number**, return that number.)
4. **Combine (Find the Crossing Slice in $O(n)$ Time):**
   - Because any crossing slice **must touch** the center $mid$, walk left from $mid$ down to $low$ tracking the highest `left_sum`, and walk right from $mid+1$ up to $high$ tracking the highest `right_sum`.
   - Join them: `cross_sum = left_sum + right_sum`.
5. **Pick Winner:** Return whichever of `(left_sum, right_sum, cross_sum)` gives the largest total!

---

### 3. Pseudocode & Speed Comparison

```text
FIND-MAX-CROSSING-SUBARRAY(A, low, mid, high):
  left_sum = -INF; sum = 0
  for i = mid downto low:
      sum = sum + A[i]
      if sum > left_sum:
          left_sum = sum;  max_left = i
  right_sum = -INF; sum = 0
  for j = mid + 1 to high:
      sum = sum + A[j]
      if sum > right_sum:
          right_sum = sum; max_right = j
  return (max_left, max_right, left_sum + right_sum)

FIND-MAXIMUM-SUBARRAY(A, low, high):
  if high == low:
      return (low, high, A[low])                  // Base case: 1 item
  mid = floor((low + high) / 2)
  (l_low, l_high, l_sum) = FIND-MAXIMUM-SUBARRAY(A, low, mid)
  (r_low, r_high, r_sum) = FIND-MAXIMUM-SUBARRAY(A, mid + 1, high)
  (c_low, c_high, c_sum) = FIND-MAX-CROSSING-SUBARRAY(A, low, mid, high)
  return whichever tuple has max(l_sum, r_sum, c_sum)
```

| Method | Speed | Extra Memory |
|---|---|---|
| **Check All Pairs (Brute Force)** | $\Theta(n^2)$ (slow) | $O(1)$ |
| **Divide & Conquer** | **$\Theta(n \log n)$** via $T(n) = 2T(n/2) + \Theta(n)$ | $O(\log n)$ stack |
| **Kadane's Algorithm (Fast Scan)** | $\Theta(n)$ | $O(1)$ |

---

### 4. Step-by-Step Worked Examples
#### Example 1 (From Class Notes): $A = [-2, 1, -3, 4, -1, 2, 1, -5, 4]$ (indices $0 \dots 8$, $mid = 4$)
- **Best Inside Left Half $[0 \dots 4]$ (`[-2, 1, -3, 4, -1]`):** `[4]` $\implies \text{sum} = 4$.
- **Best Inside Right Half $[5 \dots 8]$ (`[2, 1, -5, 4]`):** `[4]` $\implies \text{sum} = 4$.
- **Crossing the Middle (`mid = 4`, $A[4] = -1$):**
  - Walk left from `4` down to `0`: sums are `-1`, **`3`** (`4 + -1`), `0`, `1`, `-1` $\implies$ best `left_sum = 3` (`[4, -1]`).
  - Walk right from `5` up to `8`: sums are `2`, **`3`** (`2 + 1`), `-2`, `2` $\implies$ best `right_sum = 3` (`[2, 1]`).
  - Join them: `cross_sum = 3 + 3 = 6` from **`[4, -1, 2, 1]`**!
- **Winner:** `max(4, 4, 6) = 6` for **`[4, -1, 2, 1]`**.

#### Example 2: $A = [-2, -5, 6, -2, -3, 1, 5, -6]$
- The crossing slice `{6, -2, -3, 1, 5}` gives maximum sum **`7`**.

---

### 5. Real-World Uses & Trade-offs
- **Where Used:** Finding the best day to buy and sell a stock for max profit (using daily price changes), analyzing bright strips in photos, and DNA scoring.
- **Note:** Kadane's algorithm runs even faster in $O(n)$, while Divide-and-Conquer teaches how to split arrays cleanly and extend to 2D tables or parallel CPUs.

---

### 6. Exam Memory Hook
- **3 Cases:** **All Left**, **All Right**, or **Crosses the Middle** (checked outward from `mid` in $\Theta(n)$).
- **Speed Formula:** $T(n) = 2T(n/2) + \Theta(n) \implies \mathbf{\Theta(n \log n)}$.
- **Exam Example Check:** `[-2, 1, -3, 4, -1, 2, 1, -5, 4]` $\to$ winner **`[4, -1, 2, 1]` = 6**.""",
        "examTip": "Explain the **3 subarray locations**, trace the middle scan on `[-2, 1, -3, 4, -1, 2, 1, -5, 4]`, and show $T(n) = 2T(n/2) + \\Theta(n) = \\Theta(n \\log n)$.",
    },
    {
        "id": "daa-04",
        "unitNumber": 2,
        "topics": ["Substitution, Recursion-Tree & Master Methods"],
        "coreRelevance": 13,
        "primaryQuestion": "What is a recurrence relation? Explain the methods for solving recurrences and solve T(n) = 2T(n/2) + n using the Substitution Method.",
        "sources": [("Winter 2025", "Q.2 OR (b)"), ("Summer 2026", "Q.2 (b)")],
        "solution": r"""### 1. Introduction / Definition
A **recurrence relation** is a math formula that writes the running time $T(n)$ of a recursive algorithm using the running time of its **smaller recursive calls** plus the extra splitting/joining work (like Merge Sort's $T(n) = 2T(n/2) + n$).

---

### 2. Detailed Explanation: Three Easy Ways to Solve Recurrences
1. **Substitution Method ("Guess and Prove by Induction"):**
   - **Step 1:** Guess what the final Big-O answer looks like (for example, $c \cdot n \log n$).
   - **Step 2:** Assume that formula is true for smaller sizes (like $n/2$).
   - **Step 3:** Plug that guess into the formula and prove using algebra that it stays true for $n$ and for small starting base cases!
   - *Best for:* Exact formal proofs even on weird formulas.
2. **Recursion-Tree Method ("Draw Levels & Add Up"):**
   - Draw a tree where each box shows the work done at that call.
   - Add up the cost across each row (Level 0, Level 1, ...), multiply by how many levels deep the tree goes ($\log_2 n$), and add the bottom leaf row!
   - *Best for:* Seeing clearly where the time goes so you can make the right guess.
3. **Master Method ("Ready-Made Shortcut Formula"):**
   - Directly answers formulas shaped like $T(n) = aT(n/b) + f(n)$ ($a \ge 1, b > 1$) by comparing $f(n)$ against $n^{\log_b a}$:
     - **Case 1 ($f(n)$ is smaller):** Leaves win $\implies T(n) = \Theta(n^{\log_b a})$.
     - **Case 2 ($f(n)$ matches size):** All levels tie $\implies T(n) = \Theta(n^{\log_b a} \log^{k+1} n)$.
     - **Case 3 ($f(n)$ is bigger):** Top root wins $\implies T(n) = \Theta(f(n))$.

---

### 3. Visual Tree & Method Summary Table

```text
Recursion Tree for T(n) = 2T(n/2) + n:
Level 0:               n                        -> Row Sum = n
                    /     \
Level 1:         n/2       n/2                  -> Row Sum = n/2 + n/2 = n
                /   \     /   \
Level 2:      n/4   n/4 n/4   n/4               -> Row Sum = 4 * (n/4) = n
               :     :   :     :
Bottom (log2 n): T(1) T(1) ... T(1) (n leaves)  -> Row Sum = Theta(n)
--------------------------------------------------------------------------------
Total Time = (log2 n levels * n) + Theta(n) = Theta(n log n)
```

| Method | Simple Idea | When to Use |
|---|---|---|
| **Substitution** | Guess answer + prove with math induction | When asked for a strict proof |
| **Recursion Tree** | Draw tree & add costs level-by-level | To see how total work adds up |
| **Master Method** | Quick 3-case formula lookup | Fast answer for $T(n) = aT(n/b) + f(n)$ |

---

### 4. Step-by-Step Proof of $T(n) = 2T(n/2) + n$ via Substitution Method
*(With $T(n) = 2T(\lfloor n/2 \rfloor) + n$, $T(1) = 1$.)*

#### Part A: Prove Upper Limit $T(n) = O(n \log n)$
1. **Guess:** Let us guess $T(n) \le c \cdot n \log_2 n$ for some positive constant $c > 0$ and large enough $n$.
2. **Assume True for Smaller Half:** Assume it holds for $\lfloor n/2 \rfloor$:
   $$T(\lfloor n/2 \rfloor) \le c \lfloor n/2 \rfloor \log_2(\lfloor n/2 \rfloor) \le c \frac{n}{2} \log_2 \frac{n}{2}$$
3. **Plug Back into Formula & Simplify:**
   $$T(n) = 2T(\lfloor n/2 \rfloor) + n \le 2 \left( c \frac{n}{2} \log_2 \frac{n}{2} \right) + n$$
   Since $\log_2(n/2) = \log_2 n - \log_2 2 = \log_2 n - 1$:
   $$T(n) \le c n (\log_2 n - 1) + n = c n \log_2 n - c n + n = c n \log_2 n - (c - 1)n$$
   Whenever **$c \ge 1$**, $(c - 1)n \ge 0$, leaving:
   $$T(n) \le c n \log_2 n$$
4. **Fix Base Case ($n = 1$ Trap):**
   - At $n = 1$, $\log_2 1 = 0$, so $c \cdot 1 \log_2 1 = 0$, which cannot cover $T(1) = 1$!
   - **Smart Fix:** Start base checks at **$n = 2$ and $n = 3$** ($n_0 = 2$)—because for $n \ge 4$, $\lfloor n/2 \rfloor \ge 2$, so induction never touches $n = 1$! Pick $c \ge \max\left(1,\; \frac{T(2)}{2 \log_2 2},\; \frac{T(3)}{3 \log_2 3}\right)$.
   - Therefore, **$T(n) = O(n \log n)$**.

#### Part B: Lower Limit & Final Answer
- Doing the exact same math in reverse ($T(n) \ge c' n \log_2 n$ for $0 < c' \le 1$) gives **$T(n) = \Omega(n \log n)$**.
- Putting both together: **$T(n) = \Theta(n \log n)$**.

---

### 5. Real-World Uses
- Gives exact runtime speeds of classic recursive algorithms: **Merge Sort** ($\Theta(n \log n)$), **Binary Search** ($\Theta(\log n)$), and **Strassen's Matrix Multiplication** ($\Theta(n^{2.81})$).

---

### 6. Exam Memory Hook
- **3 Methods:** *Substitution (Guess + Algebra), Recursion Tree (Add rows), Master Theorem (3 Cases)*.
- **Key Algebra Trick:** $\log_2(n/2) = \log_2 n - 1$, then pick **$c \ge 1$**.
- **Base Case Trick:** Skip $n=1$ (because $\log 1 = 0$) and use **$n = 2, 3$** as base cases!""",
        "examTip": "Show $\\log_2(n/2) = \\log_2 n - 1$, require $c \\ge 1$, and explicitly shift base cases to $n=2,3$ because $\\log_2 1 = 0$.",
    },
    {
        "id": "daa-05",
        "unitNumber": 3,
        "topics": ["Elements of Dynamic Programming"],
        "coreRelevance": 13,
        "primaryQuestion": "What is Dynamic Programming? State and explain the elements of dynamic programming and steps to solve a DP problem.",
        "sources": [("Winter 2025", "Q.2 (b)"), ("Summer 2026", "Q.3 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
**Dynamic Programming (DP)** is a smart problem-solving method mostly used for **best-value (optimization) problems** (finding max profit or min cost). Instead of solving the exact same small pieces over and over like plain recursion, DP solves each tiny subproblem **only once** and saves its answer inside an array or table so it can look it up instantly later.

---

### 2. Detailed Explanation

#### A. Two Must-Have Ingredients for DP
A problem works well with DP only when it has both of these features:

1. **Optimal Substructure ("Best Overall Uses Best Small Parts"):**
   - The best answer to the big problem is built directly from the best answers to its smaller subproblems.
   - *Simple Map Example:* If the shortest highway route from Delhi to Mumbai goes through Jaipur, then the Delhi-to-Jaipur part *must* also be the shortest route from Delhi to Jaipur!
2. **Overlapping Subproblems ("Same Subproblems Repeat Again and Again"):**
   - Unlike Merge Sort (which always cuts into brand-new halves), recursion keeps asking for the **exact same smaller pieces repeatedly**.
   - *Fibonacci Example:* Calculating `fib(5)` calls `fib(4) + fib(3)`; `fib(4)` also calls `fib(3) + fib(2)`—solving `fib(3)` twice and `fib(2)` three times! Saving each result once turns slow $O(2^n)$ into super-fast $O(n)$.

#### B. Two Ways to Write DP Code
- **Top-Down Memoization:** Keep normal recursion, and before calculating `solve(x)`, check a `lookup[x]` array—if already saved, return it right away!
- **Bottom-Up Tabulation:** Fill a DP array iteratively from the smallest base case (`0, 1, 2...`) all the way up to `n`—uses simple `for` loops with no recursion stack!

#### C. Four Standard Steps to Solve Any DP Problem (CLRS)
1. **Understand the structure** of a best solution (how a big answer splits into smaller pieces).
2. **Write the recursive formula** (recurrence relation) linking big and small subproblems.
3. **Fill the DP table bottom-up** (save every subproblem answer once).
4. **Rebuild the actual choices** (trace back saved choices like cuts or letters if needed).

---

### 3. Visual Overlap Tree & Comparison Table

```text
Plain Recursive Call Tree for fib(5) (Notice repeated work!):
                    fib(5)
                 /          \
            fib(4)          [fib(3)]
           /      \         /      \
      [fib(3)]   [fib(2)] [fib(2)]  fib(1)
      /     \
   [fib(2)] fib(1)
-> fib(3) runs 2 times; fib(2) runs 3 times! DP computes each ONLY ONCE.
```

| Feature | Divide & Conquer | Dynamic Programming | Greedy Method |
|---|---|---|---|
| **Subproblems** | **Brand-new separate halves** | **Repeating / overlapping** pieces | Makes 1 fast local choice |
| **Saves Answers?** | No table needed | **Yes** (DP array / table) | No table; never looks back |
| **Always Best Answer?** | Yes | **Yes** (checks all valid choices) | Only on special problems |
| **Examples** | Merge Sort, Binary Search | Rod Cutting, LCS, Matrix Chain, OBST | Prim's, Kruskal's, Activity Selection |

```c
// Top-Down Memoized Fibonacci from Unit-3 Study Notes
#define MAX 50
int lookup[MAX]; // start all values at -1

int fib(int n) {
    if (lookup[n] == -1) {
        if (n <= 1) lookup[n] = n;
        else lookup[n] = fib(n - 1) + fib(n - 2);
    }
    return lookup[n];
}
```

---

### 4. Practical Comparison Example (`fib(5)`)
- **Plain Recursion:** Makes **15 function calls** (exponential $O(2^n)$—horribly slow for `fib(50)`!).
- **DP Memoization (`lookup[0..5]`):** Calculates `fib(0)=0, fib(1)=1, fib(2)=1, fib(3)=2, fib(4)=3, fib(5)=5` **just once each**—running in super-fast $O(n)$ linear time!

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Turns impossibly slow $O(2^n)$ brute force into fast polynomial speed and guarantees the true best answer.
- **Disadvantages:** Needs extra RAM ($O(n)$ or $O(n^2)$) to store the DP table.
- **Applications:** DNA matching (`LCS`), Rod Cutting profits, Matrix Chain multiplication, Optimal BSTs, and shortest paths (`Bellman-Ford`).

---

### 6. Exam Memory Hook
- **2 Golden Elements:** **Optimal Substructure** (best big = best small parts) + **Overlapping Subproblems** (same pieces repeat).
- **2 Styles:** **Memoization** (Top-Down recursion + `lookup[]`) vs **Tabulation** (Bottom-Up `for`-loop table).
- **4 DP Steps:** *Spot structure -> Write formula -> Fill table bottom-up -> Trace back path*.""",
        "examTip": "Highlight **Optimal Substructure + Overlapping Subproblems** with the `fib(5)` tree, compare **Memoization vs Tabulation**, and list all **4 DP steps**.",
    },
    {
        "id": "daa-06",
        "unitNumber": 3,
        "topics": ["Rod Cutting Problem"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain the Rod Cutting problem using Dynamic Programming. Find the optimal profit for length n = 4 with lengths Li = {1, 2, 3, 4} and prices Pi = {10, 24, 30, 40}.",
        "sources": [("Winter 2025", "Q.4 (b)"), ("Summer 2026", "Q.3 (a)")],
        "solution": r"""### 1. Introduction / Definition
In the **Rod Cutting Problem**, you have a metal rod of length $n$ inches and a price list $P_i$ telling you how much each piece of length $i$ sells for. Using **Dynamic Programming (DP)**, your job is to decide **where to cut the rod** (or keep it uncut) so you earn the **highest possible total money $r_n$**.

---

### 2. Detailed Explanation
1. **Why Trying Every Cut Is Too Slow ($2^{n-1}$ Ways):** A rod of length $n$ has $n-1$ cut spots; testing every yes/no cut tries $2^{n-1}$ combinations, which explodes exponentially as $n$ grows.
2. **Breaking Into One First Cut + Remainder (Optimal Substructure):**
   - Suppose your **first piece** has length $i$ ($1 \le i \le n$), earning $P_i$, and leaves a leftover rod of length $n - i$.
   - To earn the maximum total money, you simply add $P_i$ plus the best profit already solved for the leftover length $r_{n-i}$!
3. **DP Formula:**
   $$r_0 = 0, \qquad r_n = \max_{1 \le i \le n} \big( P_i + r_{n-i} \big)$$
   *(Note: choosing $i = n$ means selling the whole rod uncut for $P_n + 0$.)*
4. **Why DP Works (Overlapping Subproblems):** Solving $r_4$ needs $r_3, r_2, r_1$; solving $r_3$ also needs $r_2, r_1$. Solving **bottom-up** ($r_0 \to r_1 \to r_2 \to \dots \to r_n$) calculates each length once and reuses it.
5. **Tracking Cut Sizes (`s[j]`):** Saving the winning first cut `s[j] = i` in a second array lets us print the exact piece sizes at the end!

---

### 3. Bottom-Up Algorithm & Speed

```text
EXTENDED-BOTTOM-UP-CUT-ROD(P, n):
  let r[0..n] and s[0..n] be new arrays
  r[0] = 0
  for j = 1 to n:
      q = -INF
      for i = 1 to j:
          if q < P[i] + r[j - i]:
              q = P[i] + r[j - i]
              s[j] = i               // save best first piece size
      r[j] = q
  return r, s

PRINT-CUT-ROD-SOLUTION(P, n):
  (r, s) = EXTENDED-BOTTOM-UP-CUT-ROD(P, n)
  while n > 0:
      print s[n]
      n = n - s[n]
```
- **Time Complexity:** **$\Theta(n^2)$** (much faster than $2^n$ brute force!).
- **Space Complexity:** **$\Theta(n)$** for arrays `r[]` and `s[]`.

---

### 4. Step-by-Step Numerical Working
#### Exam Problem: $n = 4$, $L_i = \{1, 2, 3, 4\}$, $P_i = \{10, 24, 30, 40\}$

| Length $j$ | Try Every First Cut ($P_i + r_{j-i}$ for $i = 1 \dots j$) | Best Profit $r_j$ | Best 1st Cut $s[j]$ |
|---|---|---|---|
| **$j = 0$** | Empty rod earns 0 | **$0$** | — |
| **$j = 1$** | $i=1: 10 + r_0 = 10 + 0 = 10$ | **$10$** | `1` |
| **$j = 2$** | $i=1: 10 + r_1 = 20$<br>**$i=2: 24 + r_0 = 24$** | **$24$** | `2` |
| **$j = 3$** | **$i=1: 10 + r_2 = 10 + 24 = 34$**<br>**$i=2: 24 + r_1 = 24 + 10 = 34$**<br>$i=3: 30 + r_0 = 30$ | **$34$** | `1` (or `2`) |
| **$j = 4$** | $i=1: 10 + r_3 = 10 + 34 = 44$<br>**$i=2: 24 + r_2 = 24 + 24 = 48$**<br>$i=3: 30 + r_1 = 30 + 10 = 40$<br>$i=4: 40 + r_0 = 40$ | **$48$** | **`2`** |

- **Tracing the Cuts (`s[]`):** At length `4`, cut **`2`** (`s[4] = 2`), leaving $4 - 2 = 2$. At length `2`, cut **`2`** (`s[2] = 2`), leaving `0`.
- **Final Answer:** Maximum profit = **48**, by cutting into **two pieces of length 2 and 2** ($24 + 24 = 48$, better than keeping it whole for `40`).

*(Notes alternative example: for $P=\{2,5,7,8\}$, $r_4 = 10$ via cuts `2 + 2`.)*

---

### 5. Real-World Applications
- Cutting steel rods, wooden planks, glass sheets, or cloth rolls to earn maximum profit with minimum scrap waste.
- Splitting fixed server memory or CPU time blocks into highest-value task sizes.

---

### 6. Exam Memory Hook
- **Formula:** $r_n = \max_{1 \le i \le n}(P_i + r_{n-i})$, with $r_0 = 0$.
- **Speed:** **$\Theta(n^2)$ time**, **$\Theta(n)$ space** (beats $2^n$ recursion).
- **Quick Number Check (`Pi = 10, 24, 30, 40`):** $r_1=10, r_2=24, r_3=34, \mathbf{r_4=48}$ (**cuts 2 + 2**).""",
        "examTip": "Show every $P_i + r_{j-i}$ calculation clearly row-by-row for $j=1..4$ and trace `s[j]` to state final cuts **2 + 2** giving profit **48**.",
    },
    {
        "id": "daa-07",
        "unitNumber": 3,
        "topics": ["Longest Common Subsequence (LCS)"],
        "coreRelevance": 13,
        "primaryQuestion": "Define the Longest Common Subsequence (LCS) problem, write its recurrence and DP algorithm, and find the LCS of X = {A, B, C, B} and Y = {B, D, C, A, B}.",
        "sources": [("Winter 2025", "Q.3 OR (a)"), ("Summer 2026", "Q.3 (b)")],
        "solution": r"""### 1. Introduction / Definition
A **subsequence** of a word is formed by deleting some letters (or none) **without changing the left-to-right order** of the letters left behind (the letters do NOT have to touch each other). Given two sequences $X$ (length $m$) and $Y$ (length $n$), the **Longest Common Subsequence (LCS)** problem uses **Dynamic Programming** to find the **longest sequence of matching letters** appearing in the same order inside both $X$ and $Y$.

---

### 2. Detailed Explanation
1. **Why Trying All Combinations Is Too Slow:** A string of length $m$ has $2^m$ possible subsequences—far too slow to test one by one for long DNA chains or files.
2. **Simple Table Idea (`c[i, j]`):** Let $c[i, j]$ hold the LCS length of the first $i$ letters of $X$ and first $j$ letters of $Y$. Start row `0` and column `0` at `0` (empty string matches nothing).
3. **Two Simple Cases at Any Cell `(i, j)`:**
   - **Letters Match ($x_i == y_j$):** Great! Add `+1` to the diagonal top-left answer: $c[i, j] = c[i-1, j-1] + 1$ (**arrow `↖`**).
   - **Letters Differ ($x_i \neq y_j$):** Ignore one end letter and keep the larger of the **top** cell (`c[i-1, j]`, arrow `↑`) or **left** cell (`c[i, j-1]`, arrow `←`).
4. **DP Formula:**
   $$c[i, j] = \begin{cases} 0 & \text{if } i = 0 \text{ or } j = 0 \\ c[i-1, j-1] + 1 & \text{if } i, j > 0 \text{ and } x_i = y_j \\ \max\big(c[i-1, j],\; c[i, j-1]\big) & \text{if } i, j > 0 \text{ and } x_i \neq y_j \end{cases}$$
5. **Reading the Answer Back (`b[i, j]` Arrows):** Follow the saved arrows backward from bottom-right corner `c[m, n]`. Every time you hit a **diagonal `↖` arrow**, write down that matching letter!

---

### 3. Algorithm & Complexity

```text
LCS-LENGTH(X, Y):
  m = X.length;  n = Y.length
  let c[0..m, 0..n] and b[1..m, 1..n] be tables
  for i = 0 to m: c[i, 0] = 0
  for j = 0 to n: c[0, j] = 0
  for i = 1 to m:
      for j = 1 to n:
          if X[i] == Y[j]:
              c[i, j] = c[i - 1, j - 1] + 1
              b[i, j] = "DIAG"       // match (↖)
          else if c[i - 1, j] >= c[i, j - 1]:
              c[i, j] = c[i - 1, j]
              b[i, j] = "UP"         // (↑)
          else:
              c[i, j] = c[i, j - 1]
              b[i, j] = "LEFT"       // (←)
  return c, b

PRINT-LCS(b, X, i, j):
  if i == 0 or j == 0: return
  if b[i, j] == "DIAG":
      PRINT-LCS(b, X, i - 1, j - 1)
      print X[i]
  else if b[i, j] == "UP": PRINT-LCS(b, X, i - 1, j)
  else:                    PRINT-LCS(b, X, i, j - 1)
```
- **Time Complexity:** **$\Theta(m \cdot n)$** (fills $(m+1)\times(n+1)$ cells cleanly).
- **Space Complexity:** **$\Theta(m \cdot n)$** (can shrink to $O(\min(m, n))$ if only length is needed).

---

### 4. Step-by-Step DP Table for $X = \{A, B, C, B\}$ and $Y = \{B, D, C, A, B\}$

| $c[i,j]$ | $0\ (\varepsilon)$ | $1\ (B)$ | $2\ (D)$ | $3\ (C)$ | $4\ (A)$ | $5\ (B)$ |
|---|---|---|---|---|---|---|
| **$0\ (\varepsilon)$** | `0` | `0` | `0` | `0` | `0` | `0` |
| **$1\ (A)$** | `0` | `0 ↑` | `0 ↑` | `0 ↑` | **`1 ↖`** | `1 ←` |
| **$2\ (B)$** | `0` | **`1 ↖`** | `1 ←` | `1 ←` | `1 ↑` | **`2 ↖`** |
| **$3\ (C)$** | `0` | `1 ↑` | `1 ↑` | **`2 ↖`** | `2 ←` | `2 ↑` |
| **$4\ (B)$** | `0` | `1 ↖` | `1 ↑` | `2 ↑` | `2 ↑` | **`3 ↖`** |

**Tracing Arrows Back from Bottom-Right `(4, 5)` = `3`:**
1. At `(4, 5)`: `B == B` (`↖`) $\to$ save **`B`**, jump diagonal to `(3, 4)`.
2. At `(3, 4)`: `C != A` (`←` to `(3, 3)`).
3. At `(3, 3)`: `C == C` (`↖`) $\to$ save **`C`**, jump diagonal to `(2, 2)`.
4. At `(2, 2)`: `←` to `(2, 1)`, where `B == B` (`↖`) $\to$ save **`B`**, hit row `0` and stop!

- **Final Answer:** **Length = `3`**, LCS Sequence = **`{B, C, B}`** *(following `↑` at `(3,4)` also gives `{A, C, B}` of length 3)*.
*(Notes example: `"AGGTAB"` & `"GXTXAYB"` gives `"GTAB"` of length `4`.)*

---

### 5. Real-World Applications
- **`git diff` / Code Compare:** Highlights exact added or removed lines between two file versions.
- **DNA / Protein Matching:** Compares genetic strands in biology.
- **Plagiarism & Spell Checking:** Checks how close two text documents are.

---

### 6. Exam Memory Hook
- **Easy Table Rule:** **Match** $\implies \text{Top-Left} + 1$ (`↖`); **Mismatch** $\implies \max(\text{Top}, \text{Left})$ (`↑` or `←`).
- **Backtrack Rule:** Walk backward from bottom-right corner; **only print letters on diagonal `↖` arrows**!
- **Speed & Space:** **$\Theta(m \cdot n)$**.
- **Exam Answer Check:** `{A,B,C,B}` & `{B,D,C,A,B}` $\implies$ Length **3**, **`{B, C, B}`**.""",
        "examTip": "Show the 3-case formula, full DP table with arrows (`↖`, `↑`, `←`), and step-by-step backtracking printing `{B, C, B}`.",
    },
    {
        "id": "daa-08",
        "unitNumber": 4,
        "topics": ["Kruskal's & Prim's MST Algorithms"],
        "coreRelevance": 13,
        "primaryQuestion": "Write and explain Prim's Algorithm for finding a Minimum Spanning Tree (MST) with an example.",
        "sources": [("Winter 2025", "Q.4 OR (a)"), ("Summer 2026", "Q.4 (a)")],
        "solution": r"""### 1. Introduction / Definition
For a connected weighted graph with $|V|$ nodes (vertices), a **Spanning Tree** connects all $|V|$ nodes together using exactly $|V| - 1$ edges with **no loops (cycles)**. A **Minimum Spanning Tree (MST)** is the spanning tree with the **smallest total edge cost**. **Prim's Algorithm** is a **greedy** algorithm that starts from any chosen root node $r$ and grows one connected tree step-by-step by always grabbing the **cheapest edge** linking a visited node inside the tree to an unvisited node outside.

---

### 2. Detailed Explanation: How Prim's Algorithm Works
1. **Start at One Node (`r`):** Mark root `r.key = 0`, and set every other node's `key = INF` and parent `pi = NIL`. Put all nodes into a **Min-Priority Queue `Q`** (sorted by smallest `.key`).
2. **Pick the Cheapest Neighbor (`EXTRACT-MIN(Q)`):** Repeatedly pull out the unvisited node `u` with the smallest `.key` cost and lock it permanently into the growing MST.
3. **Update Neighbor Costs:** Look at every unvisited neighbor `v` touching `u`. If the direct wire `w(u, v)` is cheaper than `v`'s old saved cost `v.key`, update `v.key = w(u, v)` and set `v.pi = u`!
4. **Stop When Queue Empties:** Once all nodes are added, the saved parent links `{ (v, v.pi) }` form the complete MST with $|V| - 1$ edges.

---

### 3. Pseudocode & Speed Comparison

```text
MST-PRIM(G, w, r):
  for each u in G.V:
      u.key = INF
      u.pi = NIL
  r.key = 0
  Q = G.V                        // Min-Heap sorted by .key
  while Q is not empty:
      u = EXTRACT-MIN(Q)         // Pick unvisited node closest to tree
      for each v in G.Adj[u]:
          if v in Q and w(u, v) < v.key:
              v.pi = u
              v.key = w(u, v)    // Update cheaper edge cost
```

| Storage Used | Time Complexity | Best Graph Type |
|---|---|---|
| **Adjacency Matrix (Simple Array)** | **$O(V^2)$** | Dense graphs (lots of edges) |
| **Adjacency List + Binary Min-Heap** | **$O(E \log V)$** | Normal / sparse graphs |
| **Fibonacci Heap** | $O(E + V \log V)$ | Very large graphs |

---

### 4. Step-by-Step Worked Example
Graph with 5 nodes `{A, B, C, D, E}` and edges: `(A-B: 2), (A-C: 3), (B-C: 1), (B-D: 4), (C-D: 5), (C-E: 6), (D-E: 7)`. Start at `r = A`:

```text
      2         4
  A ----- B -------- D
   \      |1       / |7
   3\     |    5 /   |
     \--- C -------- E
               6
```

| Step | Picked Node $u$ | Edge Added to MST | Updated Neighbor Costs (`cost (parent)`) |
|---|---|---|---|
| **Start** | — | — | `A:0, B:INF, C:INF, D:INF, E:INF` |
| **1** | **`A`** (`0`) | (Start Root `A`) | `B:2(A), C:3(A), D:INF, E:INF` |
| **2** | **`B`** (`2`) | **`(A, B)` [cost 2]** | `C:1(B)` *(improved from 3!)*, `D:4(B)`, `E:INF` |
| **3** | **`C`** (`1`) | **`(B, C)` [cost 1]** | `D:4(B)` *(5 > 4, keep 4)*, `E:6(C)` |
| **4** | **`D`** (`4`) | **`(B, D)` [cost 4]** | `E:6(C)` *(7 > 6, keep 6)* |
| **5** | **`E`** (`6`) | **`(C, E)` [cost 6]** | Queue empty — Finished! |

- **MST Edges:** `(A, B), (B, C), (B, D), (C, E)` (`4` edges $= 5 - 1$).
- **Minimum Total Weight:** $2 + 1 + 4 + 6 = \mathbf{13}$.

---

### 5. Real-World Applications & Prim vs. Kruskal
- **Applications:** Connecting cities with cheapest optical internet cable, electric power lines, water pipes, and road planning.
- **Prim vs. Kruskal:** **Prim's** grows **one single tree** outward from a root (great for dense graphs), while **Kruskal's** sorts all edges globally and joins small trees using Union-Find (great for sparse graphs).

---

### 6. Exam Memory Hook
- **Greedy Rule:** Start from root $r$ (`0`), always pick the **cheapest wire touching the current tree**.
- **Update Rule:** `if v in Q and w(u,v) < v.key -> update v.key & parent`.
- **Speed:** **$O(E \log V)$** (Min-Heap) or **$O(V^2)$** (Matrix).
- **Check:** $|V|$ nodes always end with **$|V| - 1$ edges** and zero cycles!""",
        "examTip": "Include `MST-PRIM` pseudocode, trace the 5-node graph showing `C` improving from `3` to `1`, and state both $O(E \\log V)$ and $O(V^2)$ speeds.",
    },
    {
        "id": "daa-09",
        "unitNumber": 4,
        "topics": ["Activity-Selection Problem"],
        "coreRelevance": 13,
        "primaryQuestion": "What is the Activity-Selection Problem? Explain how the greedy strategy is used to solve it with an example.",
        "sources": [("Winter 2025", "Q.5 OR (b)"), ("Summer 2026", "Q.4 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
Suppose you have $n$ activities (like classes or meetings) that all want to use **one single room**. Each activity $a_i$ has a fixed **start time $s_i$** and **finish time $f_i$**. The **Activity-Selection Problem** uses a **Greedy strategy** to pick the **maximum number of activities** that can share the room without overlapping (two activities fit together only if the next starts at or after the previous one finishes: $s_{\text{next}} \ge f_{\text{prev}}$).

---

### 2. Detailed Explanation: Why Greedy Works
1. **The Winning Rule (Earliest Finish Time):**
   - Always sort all activities by **earliest finish time first** ($f_1 \le f_2 \le \dots \le f_n$).
   - **Why not sort by earliest start or shortest length?** An activity that starts earliest might last 12 hours and block 5 others! Picking the activity that **finishes earliest** frees up the room as soon as possible, leaving the **maximum remaining time** for other activities.
2. **4 Simple Steps to Solve (From Study Notes):**
   - **Step 1:** Sort all activities in **increasing order of finish time (`f[]`)**.
   - **Step 2:** Always pick the **first activity (`a_1`)** and remember when it finishes (`lastFinish = f[1]`).
   - **Step 3:** Check each next activity `m = 2 .. n` in sorted order: if `s[m] >= lastFinish`, pick it and update `lastFinish = f[m]`. Otherwise skip it!
   - **Step 4:** Print the final selected schedule.

---

### 3. Greedy Pseudocode & Speed

```text
GREEDY-ACTIVITY-SELECTOR(s, f, n):
  // First make sure activities are sorted by f[1] <= f[2] <= ... <= f[n]
  A = {a_1}
  k = 1                       // last picked activity
  for m = 2 to n:
      if s[m] >= f[k]:        // does not overlap!
          A = A union {a_m}
          k = m
  return A
```
- **Selection Loop Only:** **$\Theta(n)$** (if already sorted).
- **Total Time (with Sorting):** **$O(n \log n)$** (sorting takes $O(n \log n)$ + loop takes $\Theta(n)$).
- **Extra Space:** $O(1)$ besides the answer list.

---

### 4. Step-by-Step Worked Example (From Study Material)
Given 6 activities `(start, finish)`: `a1(5, 9), a2(1, 2), a3(3, 4), a4(0, 6), a5(5, 7), a6(8, 9)`.

**Step 1: Sort by Finish Time (`f_i`) Smallest to Largest:**

| Activity | $a_2$ | $a_3$ | $a_4$ | $a_5$ | $a_1$ | $a_6$ |
|---|---|---|---|---|---|---|
| **Start ($s_i$)** | 1 | 3 | 0 | 5 | 5 | 8 |
| **Finish ($f_i$)** | **2** | **4** | **6** | **7** | **9** | **9** |

**Step 2: Scan Left to Right:**
1. Pick **$a_2$ `(1, 2)`** (finishes earliest at `2`) $\to$ `lastFinish = 2`.
2. Check $a_3$ `(3, 4)`: starts at $3 \ge 2$ $\to$ **Pick $a_3$**, `lastFinish = 4`.
3. Check $a_4$ `(0, 6)`: starts at $0 < 4$ (clashes!) $\to$ **Skip $a_4$**.
4. Check $a_5$ `(5, 7)`: starts at $5 \ge 4$ $\to$ **Pick $a_5$**, `lastFinish = 7`.
5. Check $a_1$ `(5, 9)`: starts at $5 < 7$ (clashes!) $\to$ **Skip $a_1$**.
6. Check $a_6$ `(8, 9)`: starts at $8 \ge 7$ $\to$ **Pick $a_6$**, `lastFinish = 9`.

- **Best Answer:** **`{a2, a3, a5, a6}`** (`(1,2), (3,4), (5,7), (8,9)` — **4 activities total!**).

---

### 5. Real-World Uses & Difference from Job Sequencing
- **Uses:** Booking conference rooms, scheduling classes in a lecture hall, and scheduling airport runways.
- **Vs. Job Sequencing:** Activity Selection has **fixed start–end clock times** and maximizes **how many activities** fit; Job Sequencing lets 1-hour jobs run anywhere before a deadline and maximizes **profit**.

---

### 6. Exam Memory Hook
- **Golden Rule:** Sort by **Earliest Finish Time ($f_i$)**—never start time or length!
- **Fit Check:** `next_start >= prev_finish`.
- **Speed:** **$O(n \log n)$** total ($\Theta(n)$ if pre-sorted).
- **Worked Answer:** `a2(1,2), a3(3,4), a5(5,7), a6(8,9)` $\implies$ **4 activities**.""",
        "examTip": "Explain why **earliest finish time** wins, sort the 6 activities first, and trace every pick/skip cleanly to get `{a2, a3, a5, a6}`.",
    },
    {
        "id": "daa-10",
        "unitNumber": 5,
        "topics": ["N-Queens (4-Queens & 8-Queens)"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain the Backtracking method and the N-Queens (4-Queens / 8-Queens) problem. Solve 4-Queens and explain the steps for 8-Queens.",
        "sources": [("Winter 2025", "Q.5 (a)"), ("Summer 2026", "Q.5 (b)")],
        "solution": r"""### 1. Introduction / Definition
**Backtracking** is a smart trial-and-error search built on **Depth-First Search (DFS)** over a **State Space Tree**. Instead of building complete bad answers all the way to the end, it builds an answer one step at a time and **turns back ("backtracks") immediately** the moment a rule breaks. In the **N-Queens Problem**, we place $N$ chess queens on an $N \times N$ board so **no two queens attack each other**.

---

### 2. Detailed Explanation

#### A. Safe Placement Rules for N-Queens
Two queens attack each other if they share the **same row**, **same column**, or **same diagonal**.
1. **Row Rule (1 Queen per Row):** Place Queen $k$ in Row $k$ automatically, and just pick its column number `x[k]` from `1..N`.
2. **Column Check:** Never use the same column twice (`x[i] != c`).
3. **Diagonal Check:** Two queens at `(i, x[i])` and `(k, c)` lie on the same diagonal if their row gap equals their column gap:
   $$|i - k| = |x[i] - c|$$
4. **Immediate Backtracking (`PLACE(k, c)`):** If a column fails either check, skip it right away! If *no* column works in Row `k`, go back up to Row `k - 1` and move the earlier queen to the next safe column.

#### B. Extending 4-Queens to 8-Queens
5. On an **$8 \times 8$ board**, there are over 16.7 million raw positions, yet backtracking skips most dead branches instantly and finds all **92 valid solutions** (**12 unique shapes** ignoring board flips/rotations).
6. Example path for **8-Queens**: Start Row 1 at Col 1 (`x[1]=1`), Row 2 tries Cols 1–4 (blocked) $\to$ picks Col 5 (`x[2]=5`), and continues down with `NQUEENS(k+1, 8)`, landing cleanly on **`(1, 5, 8, 6, 3, 7, 2, 4)`**!

---

### 3. Pseudocode & State Space Tree

```text
PLACE(k, c):                           // Is column c safe in row k?
  for i = 1 to k - 1:
      if x[i] == c or abs(x[i] - c) == abs(i - k):
          return FALSE
  return TRUE

NQUEENS(k, n):
  for c = 1 to n:
      if PLACE(k, c):
          x[k] = c
          if k == n: print x[1..n]     // Valid answer!
          else:      NQUEENS(k + 1, n)
```

```text
4-Queens Backtracking Tree (Trace):
                 Root
         /        |        \
      x1=1       x1=2       ...
      /  \         |
  x2=3   x2=4    x2=4
   |      |        |
 Dead!  x3=2     x3=1
          |        |
        Dead!    x4=3  --> WINNER: (2, 4, 1, 3)

  Final 4-Queens Board (2, 4, 1, 3)         8-Queens Verified Answer (1, 5, 8, 6, 3, 7, 2, 4)
      1   2   3   4                           Row 1: Col 1  |  Row 5: Col 3
    +---+---+---+---+                         Row 2: Col 5  |  Row 6: Col 7
  1 | . | Q | . | . |                         Row 3: Col 8  |  Row 7: Col 2
  2 | . | . | . | Q |                         Row 4: Col 6  |  Row 8: Col 4
  3 | Q | . | . | . |
  4 | . | . | Q | . |
    +---+---+---+---+
```

---

### 4. Step-by-Step 4-Queens Walkthrough
1. **Try Row 1 = Col 1 (`x[1] = 1`):**
   - Row 2: Col 1 (same col) & Col 2 (diagonal) fail $\to$ try `x[2] = 3` $\to$ Row 3 has zero safe spots $\to$ **backtrack**!
   - Try `x[2] = 4` $\to$ `x[3] = 2` fits $\to$ Row 4 is totally blocked $\to$ **backtrack all the way up to Row 1!**
2. **Try Row 1 = Col 2 (`x[1] = 2`):**
   - Row 2: Cols 1, 2, 3 blocked $\to$ **`x[2] = 4`** is safe!
   - Row 3: **`x[3] = 1`** is safe!
   - Row 4: **`x[4] = 3`** is safe!
   - **Solution Found:** **`(2, 4, 1, 3)`**! *(Mirror solution: `(3, 1, 4, 2)`.)*

---

### 5. Speed, Space & Applications
- **Worst-Case Time:** $O(N!)$ (much faster in practice thanks to early pruning). **Extra Space:** $O(N)$.
- **Applications:** Sudoku solvers, timetable scheduling, chip wire routing, M-Coloring, and Hamiltonian cycles.

---

### 6. Exam Memory Hook
- **Backtracking = DFS + Turn Back Early at Dead Ends**.
- **2 Attack Checks:** Same column (`x[i] == c`) OR Same diagonal (`abs(x[i] - c) == abs(i - k)`).
- **4-Queens Answers:** **`(2, 4, 1, 3)`** and **`(3, 1, 4, 2)`**.
- **8-Queens Facts:** **92** total answers (**12** basic shapes); sample **`(1, 5, 8, 6, 3, 7, 2, 4)`**.""",
        "examTip": "Draw the **4-Queens tree showing dead-end backtracking from `x1=1`**, the **4x4 board `(2, 4, 1, 3)`**, and `PLACE(k,c)` + `NQUEENS(k,n)`.",
    },
    {
        "id": "daa-11",
        "unitNumber": 2,
        "topics": ["Strassen's Matrix Multiplication"],
        "coreRelevance": 11,
        "primaryQuestion": "Write and explain Strassen's algorithm for matrix multiplication.",
        "sources": [("Winter 2025", "Q.2 (a)")],
        "solution": r"""### 1. Introduction / Definition
**Strassen's Algorithm** (1969) is a smart **Divide-and-Conquer** method to multiply two $n \times n$ matrices faster than the normal $\Theta(n^3)$ triple-loop method. By using clever algebra on 4 smaller blocks, it cuts the number of recursive multiplications per step from **8 down to 7**, reducing total running time from $\Theta(n^3)$ down to **$\Theta(n^{\log_2 7}) \approx \Theta(n^{2.81})$**.

---

### 2. Detailed Explanation
1. **Normal Method ($\Theta(n^3)$):** Three nested `for` loops take $n^3$ multiplications.
2. **Simple Block Splitting Still Gives $\Theta(n^3)$:** If you split $A$ and $B$ into four $(n/2 \times n/2)$ quarters, formulas like $C_{11} = A_{11}B_{11} + A_{12}B_{21}$ still do **8 smaller matrix multiplications**:
   $$T(n) = 8T(n/2) + \Theta(n^2) \implies \Theta(n^{\log_2 8}) = \Theta(n^3) \text{ (No speedup!)}$$
3. **Strassen's Smart Trade (7 Products Instead of 8):**
   - Since adding/subtracting blocks ($O(n^2)$) is much cheaper than multiplying them ($O(n^3)$), Strassen found **7 special formulas ($P_1 \dots P_7$)** using 18 quick additions/subtractions, shrinking the formula to:
     $$T(n) = 7T(n/2) + \Theta(n^2) \implies \Theta(n^{\log_2 7}) \approx \Theta(n^{2.8074})$$
4. **Zero Padding:** If size $n$ is not a power of 2 ($2, 4, 8 \dots$), just pad extra rows and columns with `0`s!

---

### 3. Strassen's 7 Formulas & Speed Table

Split $A, B, C$ into four $n/2 \times n/2$ blocks:
$$A = \begin{pmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{pmatrix}, \quad B = \begin{pmatrix} B_{11} & B_{12} \\ B_{21} & B_{22} \end{pmatrix}, \quad C = \begin{pmatrix} C_{11} & C_{12} \\ C_{21} & C_{22} \end{pmatrix}$$

**Compute 7 Products ($P_1 \dots P_7$):**
- $P_1 = A_{11}(B_{12} - B_{22})$
- $P_2 = (A_{11} + A_{12})B_{22}$
- $P_3 = (A_{21} + A_{22})B_{11}$
- $P_4 = A_{22}(B_{21} - B_{11})$
- $P_5 = (A_{11} + A_{22})(B_{11} + B_{22})$
- $P_6 = (A_{12} - A_{22})(B_{21} + B_{22})$
- $P_7 = (A_{11} - A_{21})(B_{11} + B_{12})$

**Join to Make Answer Blocks ($C_{ij}$):**
- $C_{11} = P_5 + P_4 - P_2 + P_6$
- $C_{12} = P_1 + P_2$
- $C_{21} = P_3 + P_4$
- $C_{22} = P_5 + P_1 - P_3 - P_7$

| Method | Sub-Multiplies per Step | Recurrence | Speed |
|---|---|---|---|
| **Normal Loop / Simple Divide** | 8 | $T(n) = 8T(n/2) + \Theta(n^2)$ | $\Theta(n^3)$ |
| **Strassen's Algorithm** | **7** | $T(n) = 7T(n/2) + \Theta(n^2)$ | **$\Theta(n^{\log_2 7}) \approx \Theta(n^{2.81})$** |

---

### 4. Step-by-Step $2 \times 2$ Number Example
Multiply $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ and $B = \begin{pmatrix} 5 & 6 \\ 7 & 8 \end{pmatrix}$:
- $P_1 = 1(6 - 8) = -2$
- $P_2 = (1 + 2)8 = 24$
- $P_3 = (3 + 4)5 = 35$
- $P_4 = 4(7 - 5) = 8$
- $P_5 = (1 + 4)(5 + 8) = 65$
- $P_6 = (2 - 4)(7 + 8) = -30$
- $P_7 = (1 - 3)(5 + 6) = -22$
- **Combine:**
  - $C_{11} = 65 + 8 - 24 + (-30) = \mathbf{19}$
  - $C_{12} = -2 + 24 = \mathbf{22}$
  - $C_{21} = 35 + 8 = \mathbf{43}$
  - $C_{22} = 65 + (-2) - 35 - (-22) = \mathbf{50}$
- **Answer:** $\begin{pmatrix} 19 & 22 \\ 43 & 50 \end{pmatrix}$ (exact match!).

---

### 5. Practical Drawbacks (From Unit-2 Study Notes)
1. **Slow on Small Matrices:** The 18 extra adds/subtracts make Strassen slower than the normal loop unless $n$ is very huge ($n > 128$).
2. **Bad for Mostly-Zero (Sparse) Matrices:** Wastes time adding lots of zeros.
3. **Uses More RAM:** Extra helper submatrices take up more temporary memory.
4. **Decimal Rounding Errors:** Subtracting big decimal floats can reduce floating-point accuracy.

---

### 6. Exam Memory Hook
- **Core Idea:** Cut multiplications from **8 to 7** $\implies T(n) = 7T(n/2) + \Theta(n^2) = \mathbf{\Theta(n^{2.81})}$.
- **Easy Output Check:** $C_{12} = P_1 + P_2$, $C_{21} = P_3 + P_4$; $C_{11}$ uses $P_5, P_4, P_2, P_6$; $C_{22}$ uses $P_5, P_1, P_3, P_7$.
- **4 Drawbacks:** *Slow on small $n$, Bad for zero-heavy matrices, Uses extra RAM, Rounding issues*.""",
        "examTip": "Write all 7 $P_1..P_7$ equations, verify with the $2 \\times 2$ numeric check, derive $\\Theta(n^{2.81})$, and list the 4 drawbacks.",
    },
    {
        "id": "daa-12",
        "unitNumber": 3,
        "topics": ["Matrix-Chain Multiplication"],
        "coreRelevance": 11,
        "primaryQuestion": "What is the Matrix Chain Multiplication problem? Write and explain the dynamic programming algorithm to find the optimal parenthesization.",
        "sources": [("Winter 2025", "Q.3 (a)")],
        "solution": r"""### 1. Introduction / Definition
When multiplying a chain of compatible matrices $A_1 \times A_2 \times \dots \times A_n$ (where matrix $A_i$ has size $p_{i-1} \times p_i$), the final matrix answer is always the same no matter where you put parentheses—**but the total number of multiplications changes massively!** The **Matrix Chain Multiplication (MCM)** problem uses **Dynamic Programming** to find the **best way to put parentheses** so total work is as small as possible.

---

### 2. Detailed Explanation
1. **Cost of Multiplying 2 Matrices:** Multiplying a $(p \times q)$ matrix by a $(q \times r)$ matrix costs **$p \cdot q \cdot r$** simple number multiplications.
2. **Why Guessing All Bracketings Fails:** The number of ways to bracket $n$ matrices grows exponentially ($\Omega(4^n / n^{3/2})$), way too big to try all.
3. **Optimal Substructure:** Any best split of $A_i \cdots A_j$ breaks at some middle spot $k$ ($i \le k < j$) into two smaller chains $(A_i \cdots A_k)$ and $(A_{k+1} \cdots A_j)$, both already bracketed best!
4. **DP Formula:** Let $m[i, j]$ hold the minimum multiplications for $A_i \cdots A_j$:
   $$m[i, j] = \begin{cases} 0 & \text{if } i = j \\ \min_{i \le k < j} \big( m[i, k] + m[k+1, j] + p_{i-1} p_k p_j \big) & \text{if } i < j \end{cases}$$
5. **Filling the Table Diagonally:** First fill `m[i, i] = 0` (1 matrix needs 0 work), then solve chains of length $l = 2$, then $l = 3$, up to $l = n$, saving the winning split point `s[i, j] = k` to print the brackets.

---

### 3. Algorithm & Complexity

```text
MATRIX-CHAIN-ORDER(p):
  n = p.length - 1                     // number of matrices
  let m[1..n, 1..n] and s[1..n-1, 2..n] be new tables
  for i = 1 to n: m[i, i] = 0          // 1 matrix = 0 cost
  for l = 2 to n:                      // l = chain length
      for i = 1 to n - l + 1:
          j = i + l - 1
          m[i, j] = INF
          for k = i to j - 1:          // try every split k
              q = m[i, k] + m[k + 1, j] + p[i - 1] * p[k] * p[j]
              if q < m[i, j]:
                  m[i, j] = q
                  s[i, j] = k          // save best split spot
  return m, s

PRINT-OPTIMAL-PARENS(s, i, j):
  if i == j: print "A_" + i
  else:
      print "("
      PRINT-OPTIMAL-PARENS(s, i, s[i, j])
      PRINT-OPTIMAL-PARENS(s, s[i, j] + 1, j)
      print ")"
```
- **Time Complexity:** **$\Theta(n^3)$** (3 nested loops $l, i, k$).
- **Space Complexity:** **$\Theta(n^2)$** for tables $m$ and $s$.

---

### 4. Step-by-Step Worked Example (From Study Material)
Multiply 3 matrices with sizes $p = [10, 100, 5, 50]$:
$A_1(10 \times 100)$, $A_2(100 \times 5)$, $A_3(5 \times 50)$.
- **Length $l = 1$:** $m[1,1] = m[2,2] = m[3,3] = 0$.
- **Length $l = 2$:**
  - $m[1,2] = 10 \times 100 \times 5 = \mathbf{5,000}$ ($s[1,2] = 1$)
  - $m[2,3] = 100 \times 5 \times 50 = \mathbf{25,000}$ ($s[2,3] = 2$)
- **Length $l = 3$ ($m[1, 3]$):** Compare splitting at $k = 1$ vs $k = 2$:
  - $k = 1 \implies A_1(A_2 A_3)$: $0 + 25000 + (10 \cdot 100 \cdot 50) = 75,000$.
  - $k = 2 \implies (A_1 A_2)A_3$: $5000 + 0 + (10 \cdot 5 \cdot 50) = \mathbf{7,500}$ ($s[1,3] = 2$)!
- **Winner:** **`((A1 A2) A3)`** needs only **7,500 multiplications** (10x faster than `75,000`!).
*(The 5-matrix notes chain `[4, 10, 3, 12, 20, 7]` fills the exact same diagonal way: $m[1,2]=120, m[2,3]=360, \dots$)*

---

### 5. Real-World Applications
- **Database Engines:** Picking the fastest order to join 5–10 SQL tables.
- **AI / Deep Learning Compilers (PyTorch/TensorFlow):** Speeding up long tensor matrix pipelines in graphics and neural networks.

---

### 6. Exam Memory Hook
- **Split Cost Formula:** $\text{Left} + \text{Right} + (p_{i-1} \cdot p_k \cdot p_j)$.
- **Fill Order:** Diagonal $m[i,i]=0$, then lengths **$l = 2 \dots n$**.
- **Complexity:** **$\Theta(n^3)$ time**, **$\Theta(n^2)$ space**.
- **Easy Proof Example:** `(A1 A2)A3 = 7,500` vs `A1(A2 A3) = 75,000` (saves 10x work!).""",
        "examTip": "Write the recurrence, `MATRIX-CHAIN-ORDER` + `PRINT-OPTIMAL-PARENS`, and the 3-matrix proof showing `7,500` vs `75,000`.",
    },
    {
        "id": "daa-13",
        "unitNumber": 3,
        "topics": ["Optimal Binary Search Trees (OBST)"],
        "coreRelevance": 10,
        "primaryQuestion": "What is an Optimal Binary Search Tree (OBST)? Explain the role of Dynamic Programming in constructing it.",
        "sources": [("Summer 2026", "Q.3 OR (a)")],
        "solution": r"""### 1. Introduction / Definition
Given a sorted list of keys $K = \langle k_1 < k_2 < \dots < k_n \rangle$ along with how often each key is searched ($p_i$, and optional miss frequencies $q_i$), an **Optimal Binary Search Tree (OBST)** is a Binary Search Tree built so the **average search cost** (weighted search steps) is as small as possible—by putting **popular, frequently searched keys near the root**.

---

### 2. Detailed Explanation
1. **Why a Normal Balanced BST Isn't Best Here:**
   - A standard AVL/balanced BST puts the middle item at the root assuming every word is searched equally. But in a compiler, words like `if` or `for` are searched 1000x more than rare words—so putting `if` at the top saves huge search time!
2. **Too Many Trees to Brute-Force:**
   - Even with just $n$ keys, the number of valid BST shapes grows exponentially (Catalan number $C_n = \frac{1}{n+1}\binom{2n}{n}$).
3. **Average Cost Formula:**
   $$\text{Total Cost} = \sum_{i=1}^{n} (\text{depth}(k_i) + 1) p_i + \sum_{i=0}^{n} (\text{depth}(d_i) + 1) q_i$$
4. **How Dynamic Programming Solves It:**
   - If key $k_r$ sits at the root of keys $k_i \dots k_j$, its left child holds the best OBST for $k_i \dots k_{r-1}$ and its right child holds the best OBST for $k_{r+1} \dots k_j$.
   - Pushing both subtrees down 1 level adds 1 extra step to every node in that range—which adds the total frequency sum $w(i, j)$ once!

---

### 3. DP Formula, Pseudocode & Speed

Let $w(i, j) = \sum_{l=i}^{j} p_l + \sum_{l=i-1}^{j} q_l$ (or $\sum_{l=i}^j f_l$ if only key frequencies $f$ are given).
$$e[i, j] = \begin{cases} q_{i-1} & \text{if } j = i - 1 \text{ (empty subtree)} \\ \min_{i \le r \le j} \big( e[i, r-1] + e[r+1, j] + w(i, j) \big) & \text{if } i \le j \end{cases}$$

```text
OPTIMAL-BST(p, q, n):
  for i = 1 to n + 1:
      e[i, i - 1] = q[i - 1];  w[i, i - 1] = q[i - 1]
  for l = 1 to n:                       // number of keys in subtree
      for i = 1 to n - l + 1:
          j = i + l - 1
          e[i, j] = INF
          w[i, j] = w[i, j - 1] + p[j] + q[j]
          for r = i to j:               // test each key r as root
              t = e[i, r - 1] + e[r + 1, j] + w[i, j]
              if t < e[i, j]:
                  e[i, j] = t;  root[i, j] = r
  return e, root
```
- **Time Complexity:** **$\Theta(n^3)$** (or $\Theta(n^2)$ with Knuth optimization).
- **Space Complexity:** **$\Theta(n^2)$**.

---

### 4. Step-by-Step Worked Example (From Unit-3 Study Notes)
Keys `{10, 20, 30, 40}` with search frequencies `{4, 2, 6, 3}` ($q_i = 0$, using `c[i, j]` for keys `i+1 .. j`):
- **0 Keys (`c[i,i]`):** `c[0,0] = c[1,1] = c[2,2] = c[3,3] = c[4,4] = 0`.
- **1 Key:** `c[0,1] = 4`, `c[1,2] = 2`, `c[2,3] = 6`, `c[3,4] = 3`.
- **2 Keys:**
  - `c[0,2]` (`{10, 20}`, $w=6$): try root `10` ($0+2+6=8$) vs root `20` ($4+0+6=10$) $\implies$ **`8`** (root `10`).
  - `c[1,3]` (`{20, 30}`, $w=8$): root `20` ($0+6+8=14$) vs root `30` ($2+0+8=10$) $\implies$ **`10`** (root `30`).
  - `c[2,4]` (`{30, 40}`, $w=9$): root `30` ($0+3+9=12$) vs root `40` ($6+0+9=15$) $\implies$ **`12`** (root `30`).
- **Final Result (4 Keys):** Picks **`30`** (highest frequency `6`) as top root, `{10, 20}` on left (`10` root, `20` right), `40` on right $\implies$ **Minimum Cost = $1(6) + 2(4+3) + 3(2) = 26$**.

---

### 5. Real-World Uses
- **Compiler Keyword Lookup Tables:** Instant checking of common keywords (`if`, `for`, `return`).
- **Fixed Dictionaries & Phonebooks:** Speeding up lookup of frequently searched words.

---

### 6. Exam Memory Hook
- **Goal:** Minimize **average search cost** (NOT always shortest tree height!).
- **Why add $+w(i, j)$?** Putting root $k_r$ at the top pushes both left and right subtrees 1 level deeper, adding `+1` step to every node inside!
- **Complexity:** **$\Theta(n^3)$ time**, **$\Theta(n^2)$ space**.""",
        "examTip": "Explain why **frequency-based OBST beats a balanced BST**, write the $e[i,j] + w(i,j)$ recurrence, and trace `{10,20,30,40}` cleanly.",
    },
    {
        "id": "daa-14",
        "unitNumber": 4,
        "topics": ["Kruskal's & Prim's MST Algorithms"],
        "coreRelevance": 11,
        "primaryQuestion": "What is a Minimum Spanning Tree (MST)? Write and explain Kruskal's algorithm to find an MST.",
        "sources": [("Winter 2025", "Q.4 (a)")],
        "solution": r"""### 1. Introduction / Definition
For a connected weighted graph with $|V|$ vertices, a **Spanning Tree** connects all $|V|$ vertices using exactly $|V| - 1$ edges with **no loops (cycles)**. A **Minimum Spanning Tree (MST)** is the spanning tree with the **smallest total edge weight**. **Kruskal's Algorithm** is a **greedy** algorithm that sorts all edges from cheapest to costliest and picks the cheapest edge each time **as long as it does not form a cycle**.

---

### 2. Detailed Explanation
1. **Start as Separate Islands:** At the beginning, treat every vertex as its own tiny 1-node group (`MAKE-SET(v)`).
2. **Sort All Edges Cheapest-First:** Sort all $|E|$ edges from lowest weight to highest weight.
3. **Add Edge Unless It Makes a Cycle:** Go down the sorted list one edge `(u, v)` at a time using **Disjoint-Set (Union-Find)**:
   - Check `FIND-SET(u) != FIND-SET(v)`: if `u` and `v` are in **different groups**, adding `(u, v)` connects two groups without making a cycle $\to$ **keep the edge** and join the groups (`UNION(u, v)`).
   - If `u` and `v` are **already in the same group**, adding `(u, v)` creates a loop $\to$ **skip it!**
4. **Stop When Complete:** Stop once you have collected $|V| - 1$ edges.

---

### 3. Pseudocode & Prim's vs. Kruskal's Table

```text
MST-KRUSKAL(G, w):
  A = empty set
  for each vertex v in G.V:
      MAKE-SET(v)
  sort all edges of G.E from lowest weight to highest
  for each edge (u, v) in sorted G.E:
      if FIND-SET(u) != FIND-SET(v):   // safe: no cycle formed!
          A = A union {(u, v)}
          UNION(u, v)
  return A
```

| Feature | Kruskal's Algorithm | Prim's Algorithm |
|---|---|---|
| **Focus** | **Edges** (picks cheapest edges anywhere) | **Vertices** (grows outward from root $r$) |
| **Middle Stage** | Several small separate trees merging | Always 1 single connected tree |
| **Helper Tool** | **Disjoint-Set (Union-Find)** + Sort | **Min-Priority Queue** |
| **Time Complexity** | **$O(E \log V)$** | $O(E \log V)$ (heap) or $O(V^2)$ (matrix) |
| **Best Graph Type** | **Sparse graphs** (fewer edges) | **Dense graphs** (lots of edges) |

---

### 4. Step-by-Step Worked Example
5 vertices `{A, B, C, D, E}` with edges sorted cheapest-first:
1. `(B-C: 1)`, 2. `(A-B: 2)`, 3. `(A-C: 3)`, 4. `(B-D: 4)`, 5. `(C-D: 5)`, 6. `(C-E: 6)`, 7. `(D-E: 7)`.

| Step | Candidate Edge | Groups Right Now | Makes Cycle? | Action |
|---|---|---|---|---|
| **1** | `(B, C)` [1] | `{A}, {B}, {C}, {D}, {E}` | No | **Add** $\to$ `{A}, {B,C}, {D}, {E}` |
| **2** | `(A, B)` [2] | `{A}, {B,C}, {D}, {E}` | No | **Add** $\to$ `{A,B,C}, {D}, {E}` |
| **3** | `(A, C)` [3] | `{A,B,C}, {D}, {E}` | **Yes!** (`A, C` together) | **Skip** |
| **4** | `(B, D)` [4] | `{A,B,C}, {D}, {E}` | No | **Add** $\to$ `{A,B,C,D}, {E}` |
| **5** | `(C, D)` [5] | `{A,B,C,D}, {E}` | **Yes!** | **Skip** |
| **6** | `(C, E)` [6] | `{A,B,C,D}, {E}` | No | **Add** $\to$ `{A,B,C,D,E}` (4 edges = Done!) |

- **MST Edges:** `(B,C), (A,B), (B,D), (C,E)` | **Minimum Cost:** $1 + 2 + 4 + 6 = \mathbf{13}$.

---

### 5. Complexity & Real-World Applications
- **Time:** Sorting edges takes $O(E \log E)$; Union-Find (with path compression + union by rank) runs almost in $O(1)$ per check, giving **$O(E \log V)$** total.
- **Applications:** Laying internet fiber cables between towns cheaply, power-grid wiring, road networks, and clustering data points.

---

### 6. Exam Memory Hook
- **Easy Steps:** Sort edges ascending $\to$ add cheapest edge if **`FIND-SET(u) != FIND-SET(v)`**.
- **Cycle Checker:** **Union-Find** (`MAKE-SET`, `FIND-SET`, `UNION`).
- **Speed:** **$O(E \log V)$** — best for **sparse graphs**.
- Always count **$N - 1$ edges** at the end!""",
        "examTip": "Highlight **Union-Find** for fast cycle detection, trace sorted edges showing a **rejected cycle edge** (`A-C`), and compare Kruskal vs Prim.",
    },
    {
        "id": "daa-15",
        "unitNumber": 4,
        "topics": ["Bellman-Ford & Dijkstra's Shortest Paths"],
        "coreRelevance": 11,
        "primaryQuestion": "Write and explain Dijkstra's Single-Source Shortest Path algorithm.",
        "sources": [("Winter 2025", "Q.3 (b)")],
        "solution": r"""### 1. Introduction / Definition
**Dijkstra's Algorithm** (1959) is a **greedy** algorithm that finds the **shortest path** from one chosen starting node (`source` $s$) to every other node in a weighted graph—provided **all edge weights are non-negative ($w \ge 0$)**. At every step, it locks in the closest unvisited node and updates shorter paths to its neighbors.

---

### 2. Detailed Explanation
1. **Setup (`INITIALIZE-SINGLE-SOURCE`):** Set starting node `dist[s] = 0`, every other node `dist[v] = INF`, and parent `pi = NIL`. Put all nodes into a **Min-Priority Queue `Q`**.
2. **Pick Closest Unvisited Node:** Pull the node `u` with the smallest `dist[u]` out of `Q`. Because all future edge weights are $\ge 0$, no later detour can ever make `dist[u]` smaller, so `u`'s distance is now final!
3. **Check & Update Neighbors (`RELAX`):** For every neighbor `v` of `u`, check if walking **through `u`** beats `v`'s old saved distance:
   $$\text{if } dist[v] > dist[u] + w(u, v) \implies dist[v] = dist[u] + w(u, v),\; \pi[v] = u$$
4. **Why Negative Edges Break Dijkstra:** Once a node is locked in as "final", Dijkstra never revisits it—so a negative edge appearing further down the road would fool the greedy choice. (Use **Bellman-Ford** for negative edges!)

---

### 3. Pseudocode & Complexity Table

```text
INITIALIZE-SINGLE-SOURCE(G, s):
  for each vertex v in G.V:
      v.d = INF;  v.pi = NIL
  s.d = 0

RELAX(u, v, w):
  if v.d > u.d + w(u, v):
      v.d = u.d + w(u, v)
      v.pi = u

DIJKSTRA(G, w, s):
  INITIALIZE-SINGLE-SOURCE(G, s)
  S = empty
  Q = G.V                         // Min-Heap ordered by v.d
  while Q is not empty:
      u = EXTRACT-MIN(Q)          // Closest unvisited node
      S = S union {u}
      for each v in G.Adj[u]:
          RELAX(u, v, w)          // Updates distance in Q if shorter
```

| Implementation | Time Complexity | Negative Weights Allowed? |
|---|---|---|
| **Adjacency Matrix + Array** | $O(V^2)$ | **No** ($w \ge 0$ only) |
| **Adjacency List + Binary Min-Heap** | **$O(E \log V)$** | **No** ($w \ge 0$ only) |
| **Fibonacci Heap** | $O(E + V \log V)$ | **No** |

---

### 4. Step-by-Step Worked Example
Directed graph starting from **`A`** with edges: `A->B(4), A->C(2), B->C(1), C->B(1), B->D(5), C->D(8), C->E(10), D->E(2)`.

| Step | Finalized $u$ | `dist[A]` | `dist[B]` | `dist[C]` | `dist[D]` | `dist[E]` | Neighbor Updates (`RELAX`) |
|---|---|---|---|---|---|---|---|
| **Init** | — | **0** | $\infty$ | $\infty$ | $\infty$ | $\infty$ | — |
| **1** | **`A` (`0`)** | 0 | **4** (`A`) | **2** (`A`) | $\infty$ | $\infty$ | `B: 0+4=4`, `C: 0+2=2` |
| **2** | **`C` (`2`)** | 0 | **3** (`C`) | 2 | **10** (`C`) | **12** (`C`) | `B: min(4, 2+1)=3`, `D=10`, `E=12` |
| **3** | **`B` (`3`)** | 0 | 3 | 2 | **8** (`B`) | 12 | `D: min(10, 3+5)=8` |
| **4** | **`D` (`8`)** | 0 | 3 | 2 | 8 | **10** (`D`) | `E: min(12, 8+2)=10` |
| **5** | **`E` (`10`)** | 0 | 3 | 2 | 8 | 10 | Done! |

- **Shortest Paths from `A`:** `A=0, C=2, B=3 (A->C->B), D=8 (A->C->B->D), E=10 (A->C->B->D->E)`.

---

### 5. Applications & Limitations
- **Applications:** Google Maps / GPS navigation, internet OSPF routing, flight route planning, and network latency reduction.
- **Limitation:** Fails if any edge weight is negative (use **Bellman-Ford** instead).

---

### 6. Exam Memory Hook
- **Greedy Shortest Path** using **Min-Heap (`EXTRACT-MIN`)** + **`RELAX`**.
- **Strict Rule:** Edge weights must be **$\ge 0$ (no negative edges)**.
- **Complexity:** **$O(E \log V)$** (Heap + List) or **$O(V^2)$** (Matrix).""",
        "examTip": "Include `INITIALIZE-SINGLE-SOURCE`, `RELAX`, `DIJKSTRA` pseudocode, trace the 5-node distance table, and explain why negative edges fail.",
    },
    {
        "id": "daa-16",
        "unitNumber": 4,
        "topics": ["Bellman-Ford & Dijkstra's Shortest Paths"],
        "coreRelevance": 10,
        "primaryQuestion": "Write and explain the Bellman-Ford algorithm for single-source shortest paths.",
        "sources": [("Winter 2025", "Q.3 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
The **Bellman-Ford Algorithm** finds shortest paths from one start node (`source` $s$) to all other nodes even when **some edge weights are negative**! Unlike Dijkstra (which guesses greedily and breaks on negative edges), Bellman-Ford relaxes every edge repeatedly **$|V| - 1$ times** and also warns you (`returns FALSE`) if a **negative-weight loop** exists where costs drop infinitely.

---

### 2. Detailed Explanation
1. **Start Big & Relax Gradually:** Set `dist[s] = 0` and every other `dist[v] = INF`. Repeatedly check every edge `(u, v)` to see if going via `u` beats `dist[v]`.
2. **Why Loop Exactly $|V| - 1$ Times?**
   - On a graph with $|V|$ nodes, any simple shortest path (without loops) can contain **at most $|V| - 1$ edges**.
   - Pass 1 fixes all 1-edge paths, Pass 2 fixes 2-edge paths, ..., so after **$|V| - 1$ passes**, every shortest path has settled!
3. **Catching Negative Loops (The $|V|$-th Check):**
   - Scan all edges **one more time**. If *any* edge can *still* make a path shorter (`v.d > u.d + w(u, v)`), the graph must have a **negative-weight cycle** (looping around it forever lowers cost to $-\infty$), so return `FALSE`!

---

### 3. Pseudocode & Complexity

```text
BELLMAN-FORD(G, w, s):
  // 1. Setup
  for each vertex v in G.V:
      v.d = INF;  v.pi = NIL
  s.d = 0

  // 2. Relax EVERY edge |V| - 1 times
  for i = 1 to |G.V| - 1:
      for each edge (u, v) in G.E:
          if v.d > u.d + w(u, v):
              v.d = u.d + w(u, v)
              v.pi = u

  // 3. Extra check for negative cycle
  for each edge (u, v) in G.E:
      if v.d > u.d + w(u, v):
          return FALSE           // Negative loop found!
  return TRUE
```

| Part | Time | Why |
|---|---|---|
| **Setup** | $O(V)$ | Sets `d` and `pi` for $|V|$ nodes |
| **Main $|V|-1$ Loops** | **$O(V \cdot E)$** | $|V|-1$ rounds $\times$ $|E|$ edges |
| **Negative Cycle Check** | $O(E)$ | One final scan over $|E|$ edges |
| **Total Time / Space** | **Time: $O(V \cdot E)$**, **Space: $O(V)$** | Slower than Dijkstra, handles negative weights! |

---

### 4. Step-by-Step Worked Example (From Unit-4 Study Notes)
5-node graph `{A, B, C, D, E}` starting at `A`, edges:
`A->B(4), A->C(2), B->C(3), C->B(1), B->D(2), B->E(3), C->D(4), C->E(5), E->D(-5)`.

| Round | `dist[A]` | `dist[B]` | `dist[C]` | `dist[D]` | `dist[E]` | What Improved |
|---|---|---|---|---|---|---|
| **Init** | **0** | $\infty$ | $\infty$ | $\infty$ | $\infty$ | Source `A = 0` |
| **Pass 1** | 0 | **3** | **2** | **2** | **7** | `A->B(4), A->C(2), C->B(3), B->D(5), B->E(6), E->D(2)` |
| **Pass 2** | 0 | 3 | 2 | **1** | **6** | `B->E` drops `E` to `3+3=6`; **`E->D` drops `D` to `6 + (-5) = 1`!** |
| **Pass 3** | 0 | 3 | 2 | 1 | 6 | No change |
| **Pass 4** | 0 | 3 | 2 | 1 | 6 | No change |
| **Cycle Check** | 0 | 3 | 2 | 1 | 6 | Nothing gets smaller $\implies$ **No negative cycle (`TRUE`)**! |

---

### 5. Real-World Uses (From Study Notes)
- **Internet Routing (`RIP` Protocol):** Distance-vector routers exchanging hop distances.
- **Currency Exchange Arbitrage:** Finding profitable currency swap loops in banking.
- **Map Routing with Rebates/Credits:** Roads where toll/credit links reduce cost (negative weights).

---

### 6. Exam Memory Hook
- **3 Steps:** Setup ($O(V)$) $\to$ Relax all edges **$|V|-1$ times** ($O(VE)$) $\to$ Check 1 extra time for **negative cycles** ($O(E)$).
- **Dijkstra vs Bellman-Ford:** Dijkstra = **$O(E \log V)$** (positive only); Bellman-Ford = **$O(VE)$** (handles negative edges + catches negative loops).""",
        "examTip": "Explain **why $|V|-1$ loops are enough**, **how the final pass detects negative loops**, and trace the 5-node negative-edge table (`E->D(-5)`).",
    },
    {
        "id": "daa-17",
        "unitNumber": 4,
        "topics": ["Fractional vs. 0/1 Knapsack"],
        "coreRelevance": 11,
        "primaryQuestion": "Explain the 0/1 Knapsack Problem and show how the greedy method fails to produce an optimal solution in some cases.",
        "sources": [("Summer 2026", "Q.4 (b)")],
        "solution": r"""### 1. Introduction / Definition
Imagine packing a travel bag that holds at most **$W$ kg** from $n$ items, where each item $i$ has a weight $w_i$ and profit $v_i$. In the **0/1 Knapsack Problem**, items cannot be broken into pieces—you must either **take the whole item (`1`)** or **leave it behind (`0`)** ($x_i \in \{0, 1\}$), aiming for maximum total profit without exceeding $W$.

---

### 2. Detailed Explanation
1. **Fractional vs. 0/1 Knapsack:**
   - In **Fractional Knapsack** (like gold dust or rice, $0 \le x_i \le 1$), sorting items by highest value-per-kg ($v_i / w_i$) and topping up the last kg with a fraction **always** wins.
   - In **0/1 Knapsack** (whole objects like laptops or cameras), fractions are **forbidden**.
2. **Why Greedy Fails for 0/1 Knapsack:**
   - Once a greedy method picks an item, **it cannot undo that choice**. Picking a small high-ratio item early can leave **unused empty space** in the bag—blocking a heavier combination that fills the bag completely and earns **more total profit**!
   - Therefore, we must solve 0/1 Knapsack accurately using **Dynamic Programming** or **Branch & Bound**.
3. **Optimal DP Formula:** Let $K[i, w]$ be max profit using first $i$ items within capacity $w$:
   $$K[i, w] = \begin{cases} 0 & \text{if } i = 0 \text{ or } w = 0 \\ K[i-1, w] & \text{if } w_i > w \\ \max\big(v_i + K[i-1, w - w_i],\; K[i-1, w]\big) & \text{if } w_i \le w \end{cases}$$

---

### 3. Proof Where Greedy Fails ($W = 50$ Counterexample)

| Item | Weight ($w_i$) | Profit ($v_i$) | Value per kg ($v_i / w_i$) |
|---|---|---|---|
| **Item 1** | `10` | `60` | **`6.0` (Highest Ratio)** |
| **Item 2** | `20` | `100` | `5.0` |
| **Item 3** | `30` | `120` | `4.0` |

| Method Tried | Items Put in Bag ($W=50$) | Space Used | Total Profit | Best Answer? |
|---|---|---|---|---|
| **Greedy by Best Ratio ($v_i/w_i$)** | Item 1 (`10`) + Item 2 (`20`) | `30 / 50` (**20 wasted!**) | `60 + 100 = 160` | **NO!** |
| **Greedy by Highest Profit ($v_i$)** | Item 3 (`30`) + Item 1 (`10`) | `40 / 50` (**10 wasted!**) | `120 + 60 = 180` | **NO!** |
| **Greedy by Lightest Weight ($w_i$)** | Item 1 (`10`) + Item 2 (`20`) | `30 / 50` (**20 wasted!**) | `60 + 100 = 160` | **NO!** |
| **True Best Answer (DP / B&B)** | **Item 2 (`20`) + Item 3 (`30`)** | **`50 / 50` (Full!)** | **`100 + 120 = 220`** | **YES!** |

*(Study-notes example `W = 7 kg: Laptop(3,60), Headphones(2,100), Camera(4,120)` fails the exact same way—ratio greedy gets `160`, while `Headphones(2) + Camera(4)` gets `220`!)*

---

### 4. Optimal DP Algorithm
```text
KNAPSACK-01(W, wt, val, n):
  let K[0..n, 0..W] be a new table
  for i = 0 to n:
      for w = 0 to W:
          if i == 0 or w == 0:
              K[i, w] = 0
          else if wt[i] <= w:
              K[i, w] = max(val[i] + K[i-1, w - wt[i]], K[i-1, w])
          else:
              K[i, w] = K[i-1, w]
  return K[n, W]
```
- **Speed & Space:** **$O(n \cdot W)$** using DP (vs. $O(n \log n)$ for Fractional Knapsack).

---

### 5. Real-World Applications
- Choosing which whole company R&D projects to fund under a fixed yearly budget.
- Packing whole shipping crates or cloud servers to earn max money within weight/RAM limits.

---

### 6. Exam Memory Hook
- **Fractional Knapsack** $\to$ Greedy by $v_i/w_i$ works ($O(n \log n)$).
- **0/1 Knapsack** $\to$ **Greedy FAILS** (leaves wasted empty bag space!).
- **Easy Counterexample ($W=50$):** `(10,60), (20,100), (30,120)` $\to$ All 3 greedy rules earn `160` or `180`; **DP earns `220`** (`Item 2 + Item 3`).""",
        "examTip": "Show greedy fails under ALL 3 rules (**Ratio, Profit, Weight**) using the `W=50` 3-item example (`160` / `180` vs **optimal `220`**) plus the DP formula.",
    },
    {
        "id": "daa-18",
        "unitNumber": 4,
        "topics": ["Job Sequencing with Deadlines"],
        "coreRelevance": 9,
        "primaryQuestion": "Describe the Job Sequencing with Deadlines problem and explain the greedy solution approach.",
        "sources": [("Summer 2026", "Q.4 OR (a)")],
        "solution": r"""### 1. Introduction / Definition
In **Job Sequencing with Deadlines**, you have **1 CPU/worker** and $n$ jobs. Every job takes exactly **1 hour**, cannot be paused once started, and has a **deadline $d_i$** and **profit $p_i$**. You earn profit $p_i$ only if you finish that job on or before its deadline $d_i$. Using a **Greedy method**, you pick and order jobs to earn the **highest possible total profit**.

---

### 2. Detailed Explanation (From Unit-4 Study Notes)
1. **Basic Rules:**
   - Only **1 CPU** works on 1 job per hour.
   - Each job needs **1 time slot** (e.g., `[0-1]`, `[1-2]`, ...).
   - You only get money $p_i$ if the job finishes at or before slot $d_i$.
2. **Three Simple Greedy Steps:**
   - **Step 1 (Sort Highest Profit First):** Sort all jobs from biggest profit $p_i$ down to smallest.
   - **Step 2 (Make Empty Slots):** Look at the largest deadline $d_{\max}$ and draw that many empty time boxes: `[0-1], [1-2], ..., [d_max-1 .. d_max]`.
   - **Step 3 (Fill Latest Empty Slot $\le d_i$):** Take each job one by one and put it in the **latest open slot at or before its deadline** (as close to $d_i$ as possible). *Why as late as possible?* Saving early slots `[0-1]` keeps room open for later jobs that have tiny deadlines! If all slots up to $d_i$ are full, skip the job.

---

### 3. Pseudocode & Complexity

```text
JOB-SEQUENCING(jobs, n):
  sort jobs from highest profit to lowest profit
  max_d = max(d_i across all jobs)
  let slot[1..max_d] = FREE
  total_profit = 0
  for i = 1 to n:
      for t = min(max_d, jobs[i].d) downto 1:
          if slot[t] == FREE:
              slot[t] = jobs[i].id
              total_profit += jobs[i].profit
              break
  return slot, total_profit
```
- **Time Complexity:** **$O(n^2)$** overall ($O(n \log n)$ sort + inner slot check; can speed up to $O(n \log n)$ with Union-Find).
- **Space Complexity:** $O(d_{\max})$.

---

### 4. Step-by-Step Worked Example (From Study Material)
Given 6 jobs:

| Jobs | $J_1$ | $J_2$ | $J_3$ | $J_4$ | $J_5$ | $J_6$ |
|---|---|---|---|---|---|---|
| **Deadline ($d_i$)** | `5` | `3` | `3` | `2` | `4` | `2` |
| **Profit ($p_i$)** | `200` | `180` | `190` | `300` | `120` | `100` |

1. **Sort Biggest Profit First:** `J4(300, d=2), J1(200, d=5), J3(190, d=3), J2(180, d=3), J5(120, d=4), J6(100, d=2)`.
2. **Draw 5 Slots ($d_{\max}=5$):** `[0-1] [1-2] [2-3] [3-4] [4-5]`.
3. **Place Each Job in Its Latest Free Slot:**
   - **$J_4$ ($d=2$):** Put in `[1-2]` (`[ _, J4, _, _, _ ]`)
   - **$J_1$ ($d=5$):** Put in `[4-5]` (`[ _, J4, _, _, J1 ]`)
   - **$J_3$ ($d=3$):** Put in `[2-3]` (`[ _, J4, J3, _, J1 ]`)
   - **$J_2$ ($d=3$):** Slots `[2-3]` & `[1-2]` taken $\to$ put in `[0-1]` (`[ J2, J4, J3, _, J1 ]`)
   - **$J_5$ ($d=4$):** Put in `[3-4]` (`[ J2, J4, J3, J5, J1 ]`)
   - **$J_6$ ($d=2$):** Both `[1-2]` & `[0-1]` full $\to$ **Skip $J_6$**!

```text
Final Schedule (Gantt Chart):
  0       1       2       3       4       5
  +-------+-------+-------+-------+-------+
  |  J2   |  J4   |  J3   |  J5   |  J1   |
  +-------+-------+-------+-------+-------+
```
- **Winning Job Order:** **`J2 -> J4 -> J3 -> J5 -> J1`**
- **Maximum Total Profit:** $180 + 300 + 190 + 120 + 200 = \mathbf{990}$.

---

### 5. Real-World Applications
- Scheduling paid single-core server batch tasks before customer SLA deadlines.
- Picking high-profit freelance or factory orders with strict delivery dates.

---

### 6. Exam Memory Hook
- **3-Word Rule:** **Highest Profit First -> Latest Open Slot $\le d_i$**.
- **Speed:** **$O(n^2)$** standard ($O(n \log n)$ with Union-Find).
- **Example Check (`J1..J6`):** Schedule **`J2, J4, J3, J5, J1`**, total profit = **`990`**.""",
        "examTip": "Draw the `[0..5]` Gantt chart step-by-step for `J1..J6` showing why choosing the **latest open slot** lets `J2, J4, J3, J5, J1` fit for `990` profit.",
    },
    {
        "id": "daa-19",
        "unitNumber": 2,
        "topics": ["Hiring Problem & Randomized Algorithms"],
        "coreRelevance": 9,
        "primaryQuestion": "What is the Hiring Problem? Explain its analysis using a Probabilistic approach.",
        "sources": [("Summer 2026", "Q.2 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
The **Hiring Problem** (CLRS) teaches **Probabilistic Analysis** and **Randomized Algorithms** with a simple everyday example: you interview $n$ job candidates, one per day. Every interview costs a tiny fee $c_i$, while hiring a better candidate (and replacing your old assistant) costs a huge hiring fee $c_h$ ($c_h \gg c_i$). We want to find the **average (expected) number of hires** when candidates show up in random order!

---

### 2. Detailed Explanation
1. **Simple Rule (`HIRE-ASSISTANT`):** Interview candidates `1..n` one by one; whenever candidate `i` is **better than everyone seen so far**, hire `i` (paying $c_h$).
2. **Focus on Number of Hires ($m$):** All $n$ people get interviewed anyway (fixed $n \cdot c_i$), so total cost mainly depends on **$m$** (how many times you hire: $O(n c_i + m c_h)$).
3. **Worst Case vs. Random Case:**
   - *Unlucky Worst Case:* Candidates arrive from worst to best `[1, 2, 3, ..., n]`. Every single candidate beats the last, so you hire **all $n$ times** $\implies$ cost **$O(n c_h)$**!
   - *Random Order (Average Case):* If candidates arrive in any random order (or we shuffle the list first using `RANDOMIZE-IN-PLACE`), all $n!$ orders are equally likely—making repeated firing super rare!
4. **Using Indicator Random Variables (`0 or 1` Trick):**
   - Set $X_i = 1$ if candidate $i$ gets hired, and $0$ if not.
   - Then total hires $X = X_1 + X_2 + \dots + X_n$, and adding averages gives $E[X] = \sum_{i=1}^n E[X_i]$ cleanly!

---

### 3. Pseudocode & Step-by-Step Math Proof

```text
HIRE-ASSISTANT(n):
  best = 0                     // dummy weakest candidate
  for i = 1 to n:
      interview candidate i
      if candidate i is better than candidate best:
          best = i
          hire candidate i
```

**Why Expected Hires = $O(\ln n)$:**
1. Look at the first $i$ candidates (`1..i`). Because their order is completely random, **each of the $i$ candidates has the exact same $1/i$ chance** of being the best one so far!
2. Candidate $i$ gets hired **only if** candidate $i$ happens to be the best among those first $i$:
   $$E[X_i] = \Pr\{\text{candidate } i \text{ is hired}\} = \frac{1}{i}$$
3. Add up all chances from $i = 1$ to $n$:
   $$E[X] = \sum_{i=1}^{n} E[X_i] = \sum_{i=1}^{n} \frac{1}{i} = 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n} = \ln n + O(1)$$
   *(This sum $1 + 1/2 + \dots + 1/n$ is called the Harmonic Number $H_n \approx \ln n + 0.577$.)*
- **Average Hires:** **$O(\ln n)$** $\implies$ **Average Hiring Cost = $O(c_h \ln n)$** (way smaller than worst-case $O(c_h n)$!).

---

### 4. Concrete Number Example (From Study Notes)
Suppose 5 candidates arrive with skill scores `[3, 1, 4, 2, 5]`:
- Day 1 (`3`): Better than `0` $\to$ **Hire #1** (`best = 3`).
- Day 2 (`1`): $1 < 3$ $\to$ Skip.
- Day 3 (`4`): $4 > 3$ $\to$ **Hire #2** (`best = 4`).
- Day 4 (`2`): $2 < 4$ $\to$ Skip.
- Day 5 (`5`): $5 > 4$ $\to$ **Hire #3** (`best = 5`).
- With 100 random candidates, you hire on average only $\ln(100) + 0.58 \approx \mathbf{5.2}$ people instead of 100!

---

### 5. Randomized Algorithms & Real Uses
- **Why Shuffle Upfront?** Shuffling the list randomly before starting turns any lucky/unlucky input into a **Randomized Algorithm** guaranteed to run in $O(c_h \ln n)$ average hiring cost every time!
- **Real Uses:** Randomized QuickSort ($O(n \log n)$ average), Hash Tables ($O(1)$ lookup), and picking the highest online bid.

---

### 6. Exam Memory Hook
- **Worst Case:** Sorted worst-to-best $\implies$ hire everyone $\implies$ **$O(c_h n)$**.
- **Average Trick:** Candidate $i$ beats first $i-1$ with chance **$1/i$**.
- **Harmonic Sum Result:** $\sum_{i=1}^n \frac{1}{i} \approx \ln n \implies$ Average Hiring Cost = **$O(c_h \ln n)$**.""",
        "examTip": "Show why $\\Pr(\\text{hire } i) = 1/i$, sum $\\sum_{i=1}^n 1/i \\approx \\ln n$, and contrast $O(c_h n)$ worst case vs $O(c_h \\ln n)$ average cost.",
    },
    {
        "id": "daa-20",
        "unitNumber": 5,
        "topics": ["BFS vs. DFS Graph Traversals"],
        "coreRelevance": 10,
        "primaryQuestion": "What is Backtracking? Write the differences between Breadth-First Search (BFS) and Depth-First Search (DFS).",
        "sources": [("Summer 2026", "Q.5 (a)")],
        "solution": r"""### 1. Introduction / Definition
**Backtracking** is a systematic **Depth-First Search (DFS)** method that walks a **State Space Tree** (tree of choices) step by step to find valid answers to puzzle or constraint problems. Whenever a partial choice breaks a rule, Backtracking **cuts off that bad branch right away** and backs up to try the next choice—saving huge work compared to blind brute force.

---

### 2. Detailed Explanation
1. **State Space Tree & Pruning:**
   - Each tree level picks one decision. Instead of building every bad complete answer down to the bottom leaf, Backtracking checks a **rule function** at every step and skips illegal branches early!
   - *Example:* Ordering `{Blue, Orange, Yellow}` cylinders has $3! = 6$ ways; pruning wrong picks halfway avoids testing broken leaves.
2. **How BFS Searches:**
   - **Breadth-First Search (BFS)** searches **wide level-by-level** from the start node: visits all 1-step neighbors first, then 2-step neighbors, using a **FIFO Queue**.
3. **How DFS Searches:**
   - **Depth-First Search (DFS)** dives **straight down one branch** as deep as it can before backing up to try side paths, using a **LIFO Stack** (or normal recursion).
4. **Why Backtracking Picks DFS (while Branch & Bound Uses BFS/Heap):**
   - DFS only holds one active root-to-node path in RAM ($O(h)$ stack space), making it light and natural for recursive Backtracking; BFS keeps entire wide levels in RAM ($O(V)$) and shines in finding shortest unweighted hops or Branch-and-Bound routing.

---

### 3. Visual Tree & BFS vs. DFS Table

```text
      Graph:  A -- B -- D          BFS Order (Queue): A -> B -> C -> D -> E
              |    |               (Level 0: A | Level 1: B, C | Level 2: D, E)
              C -- E
                                   DFS Order (Stack): A -> B -> D -> E -> C
                                   (Dives deep down A -> B -> D before backing up)
```

| Feature | Breadth-First Search (BFS) | Depth-First Search (DFS) |
|---|---|---|
| **How It Walks** | **Wide first** (layer by layer) | **Deep first** (down one path, then backs up) |
| **Data Structure** | **Queue (FIFO)** | **Stack (LIFO)** / Recursion |
| **Speed** | **$O(V + E)$** (Adj. List) | **$O(V + E)$** (Adj. List) |
| **Memory Used** | Higher: $O(V)$ (holds whole level) | Lower: $O(h)$ (holds current path depth $h$) |
| **Shortest Path (No Weights)?** | **Yes — Always guaranteed** | Not guaranteed |
| **Best Used In** | **Branch & Bound**, shortest hops, crawlers | **Backtracking** (N-Queens, M-Coloring, Cycles) |

---

### 4. Step-by-Step Trace Example (From Unit-5 Notes: `R` to `G`)
- **BFS:** Visits Level 0 (`R`), then Level 1 (`A, B, C`), then Level 2 (`D, G`)—quickly finding the shortest hop `R -> B -> G` (or min cost `R -> B -> D -> G` via Branch & Bound).
- **DFS / Backtracking:** Dives straight down `R -> A -> D -> G` first before unwinding back up to check `R -> B`.

---

### 5. Advantages & Disadvantages
- **BFS:** *Pro:* Finds shortest unweighted path cleanly without getting lost down infinite loops; *Con:* Uses lots of RAM on wide trees.
- **DFS:** *Pro:* Saves RAM ($O(h)$) and fits recursive Backtracking easily; *Con:* Might explore long useless paths before noticing a simple shallow answer.

---

### 6. Exam Memory Hook
- **Backtracking = DFS + Choice Tree + Early Stop at Bad Choices**.
- **BFS = Queue (FIFO)**, level-by-level, shortest hops, $O(V+E)$.
- **DFS = Stack (LIFO) / Recursion**, deep-first, low RAM, $O(V+E)$.""",
        "examTip": "Define Backtracking via **Choice Tree + Early Pruning**, and draw a clean 6+ row comparison table of **BFS (Queue, level-wise)** vs **DFS (Stack, backtracking)**.",
    },
    {
        "id": "daa-21",
        "unitNumber": 5,
        "topics": ["8-Puzzle & 0/1 Knapsack (Branch & Bound)"],
        "coreRelevance": 9,
        "primaryQuestion": "Explain the 8-Puzzle problem using the Branch-and-Bound approach.",
        "sources": [("Winter 2025", "Q.5 OR (a)")],
        "solution": r"""### 1. Introduction / Definition
**Branch and Bound (B&B)** is a smart search method for finding the **best (lowest-cost) answer**. It generates next moves (**Branching**) and calculates an estimated total cost **$\hat{c}(x)$** for every waiting board (**Bounding**). In the **Least-Cost (LC) Branch and Bound** method for the **8-Puzzle** ($3 \times 3$ sliding tile board `1–8` + 1 blank `_`), we always expand the board with the **smallest estimated score** first so we reach the Goal in the fewest slides!

---

### 2. Detailed Explanation
1. **Board & Moves:** A $3 \times 3$ grid holds numbers `1..8` and one blank space `_`. Sliding the blank `Up`, `Down`, `Left`, or `Right` makes up to 4 child boards (never sliding right back to the parent).
2. **Why Plain BFS or DFS Struggles:** Plain DFS can loop endlessly; plain BFS checks huge numbers of bad boards blindly.
3. **Smart Score Formula $\hat{c}(x)$:**
   $$\hat{c}(x) = f(x) + g(x)$$
   - **$f(x)$ (Steps Taken So Far):** Number of slides already made from the Start board.
   - **$g(x)$ (Estimated Moves Left):** Count of **wrongly placed tiles** (not counting the blank `_`). Since every wrong tile needs at least 1 slide to reach home, $g(x)$ never lies by guessing too high!
4. **How LC Search Picks Moves:**
   - Keep all open boards inside a **Min-Heap** sorted by smallest $\hat{c}(x)$.
   - Always pick the lowest-score board (**E-node**). If $g(x) = 0$ (all tiles match Goal!), **stop—optimal answer found!**

---

### 3. Visual 2-Move Trace Tree & Search Table

```text
Goal Board:  [1 2 3]
             [4 5 6]
             [7 8 _]

Start (f=0): [1 2 3]    Tiles 5 and 6 are in wrong spots -> g = 2
             [4 _ 5]    c_hat(Start) = 0 + 2 = 2
             [7 8 6]
                |  Slide Blank (_): Left / Right / Down
     +----------+----------+------------+
     v                     v            v
Move Left:            Move Right:   Move Down:
[1 2 3]               [1 2 3]       [1 2 3]
[_ 4 5]               [4 5 _]       [4 8 5]
[7 8 6]               [7 8 6]       [7 _ 6]
f=1, g=3 (4,5,6 out)  f=1, g=1 (6!) f=1, g=3 (8,5,6 out)
c_hat = 1+3 = 4       c_hat = 2!    c_hat = 1+3 = 4
                           |
                 (Pick lowest c_hat = 2!)
                           v
                      Move Down -> [1 2 3 / 4 5 6 / 7 8 _]
                      f=2, g=0  ==> GOAL REACHED IN 2 MOVES!
```

| Search Type | Which Node Picked Next | Speed | Best Shortest Moves? |
|---|---|---|---|
| **FIFO B&B (BFS)** | Queue (level by level) | Slow (checks bad boards too) | Yes |
| **LIFO B&B (DFS)** | Stack (deep first) | Can get stuck or miss shortest path | No without cap |
| **LC Branch & Bound** | **Min-Heap on $\hat{c}(x) = f(x) + g(x)$** | **Fast (skips high-cost branches)** | **Yes!** |

---

### 4. Step-by-Step Working Walkthrough
1. **Root (`f = 0`):** Only tiles `5` and `6` are in the wrong place ($g = 2$) $\implies \hat{c} = 0 + 2 = 2$.
2. **Try Next Slides:** Sliding `Left` or `Down` spoils more tiles ($\hat{c} = 4$). Sliding **`Right`** puts tile `5` home, leaving only tile `6` out of place ($g = 1 \implies \hat{c} = 1 + 1 = \mathbf{2}$).
3. **Pick Best Board:** Min-Heap picks **`Move Right`** ($\hat{c} = 2$ beats $4$).
4. **Hit Goal:** Next, sliding **`Down`** puts `6` home ($g = 0$)! Optimal solution found in just **2 moves** while ignoring the $\hat{c}=4$ branches completely!

---

### 5. Limitations & Real Uses
- **Limitations:** On very scrambled puzzles, the open Min-Heap can still grow big in RAM.
- **Uses:** 8-Puzzle / 15-Puzzle AI (`A*` pathfinding), **0/1 Knapsack**, and **Travelling Salesman Problem (TSP)**.

---

### 6. Exam Memory Hook
- **Score Formula:** **$\hat{c}(x) = f(x) + g(x)$** = `(moves done) + (wrong tiles left)`.
- **LC Rule:** Always expand the open board with **lowest $\hat{c}(x)$** using a Min-Heap.
- **Goal Reached When:** **$g(x) = 0$** (0 wrong tiles!).""",
        "examTip": "State $\\hat{c}(x) = f(x) + g(x)$ clearly and draw the 2-step $3 \\times 3$ board tree showing why LC picks the minimum $\\hat{c}$ branch.",
    },
    {
        "id": "daa-22",
        "unitNumber": 5,
        "topics": ["Travelling Salesman Problem (TSP)"],
        "coreRelevance": 9,
        "primaryQuestion": "Explain the Travelling Salesman Problem (TSP) with a proper example.",
        "sources": [("Winter 2025", "Q.4 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
In the **Travelling Salesman Problem (TSP)**, you are given $n$ cities and a travel cost table $C[i][j]$ between every pair of cities. A salesman must start at a home city, **visit every other city once**, and **return home** with the **lowest possible total travel cost**. TSP is a famous **NP-Hard** problem solved cleanly using **Branch and Bound** or **Dynamic Programming**.

---

### 2. Detailed Explanation
1. **Why Trying Every Trip Is Too Slow:** With $n$ cities, checking every order tests **$(n - 1)!$** routes—for just 15 cities that is over 87 billion routes!
2. **How Branch & Bound Solves It (Row & Column Reduction):**
   - **Step 1 (Reduce Matrix for Starting Bound):** Subtract the smallest number from every row, then from every column, until every row and column has at least one `0`. Adding up all numbers you subtracted gives the **Minimum Starting Bound ($L$)**!
   - **Step 2 (Block Invalid Return Jumps):** When moving from city $i$ to $j$, cross out row $i = \infty$, column $j = \infty$, and block jumping back early (`C[j][1] = INF`). Reduce any leftover row/column needing a `0` (extra cost $r$).
   - **Step 3 (New Cost Bound):**
     $$\text{Bound}(j) = \text{Bound}(i) + C_{\text{reduced}}[i][j] + r$$
   - **Step 4 (Prune Expensive Branches):** Always explore the city with the **lowest Bound** first, and throw away any branch whose Bound $\ge$ the best complete trip already found!
3. **DP Speed:** Held–Karp Dynamic Programming solves TSP exactly in $O(n^2 2^n)$ time.

---

### 3. Step-by-Step 4-City Example

4 cities `{1, 2, 3, 4}` with travel cost table $C$:
$$C = \begin{pmatrix} \infty & 10 & 15 & 20 \\ 10 & \infty & 35 & 25 \\ 15 & 35 & \infty & 30 \\ 20 & 25 & 30 & \infty \end{pmatrix}$$

| Step | What We Do | Calculation | Bound / Cost |
|---|---|---|---|
| **1. Row Reduction** | Subtract min of each row (`10, 10, 15, 20`) | Sum subtracted $= 10 + 10 + 15 + 20 = \mathbf{55}$ | `55` |
| **2. Col Reduction** | Subtract min of each col (`0, 0, 5, 10`) | Sum subtracted $= 0 + 0 + 5 + 10 = \mathbf{15}$ | **Min Bound $L = 70$** |
| **3. Check Trips from City 1** | Test candidate tours:<br>• `1 -> 2 -> 3 -> 4 -> 1`<br>• **`1 -> 2 -> 4 -> 3 -> 1`**<br>• `1 -> 3 -> 2 -> 4 -> 1` | • $10 + 35 + 30 + 20 = 95$<br>• **$10 + 25 + 30 + 15 = \mathbf{80}$**<br>• $15 + 35 + 25 + 20 = 95$ | **Best Tour Cost = 80!** |

#### Study-Notes Real-Life Example (Newspaper Delivery Boy `H1..H8`)
- Visiting 8 houses starting and ending at $H_1$:
  `H1 -> H6(4) -> H7(3) -> H8(2) -> H5(4) -> H2(3) -> H3(2) -> H4(1) -> H1(6)` $\implies$ **Total Cost = `25`**.

---

### 4. Visual Branching Sketch
```text
             [Node 1: Start City 1 (Bound = 70)]
            /                 |                 \
   1->2 (Bound 80)     1->3 (Bound 95)     1->4 (Bound 95)
         |
   [Expand Lowest Bound = 80!] -> 2->4 -> 4->3 -> 3->1 (Total Cost = 80)
   (Branches 1->3 and 1->4 are pruned immediately since 95 > 80!)
```

---

### 5. Real-World Applications & Limitation
- **Uses:** Amazon/courier parcel delivery routes, school bus pickups, circuit board drilling paths, and DNA sequencing.
- **Limitation:** Because TSP is **NP-Hard**, exact solutions get slow for hundreds of cities—so giant maps use fast approximation heuristics.

---

### 6. Exam Memory Hook
- **Goal:** Visit every city **once** and return home at **minimum cost**.
- **Problem Class:** **NP-Hard** (`(n-1)!` brute force; $O(n^2 2^n)$ DP).
- **B&B Trick:** **Row min + Column min reduction** sets initial lower bound; forbid early loops via $C[j][1] = \infty$.
- **4-City Winner:** `1 -> 2 -> 4 -> 3 -> 1` = **80**.""",
        "examTip": "Show the **Row + Column reduction lower bound** on the 4-city matrix (`cost = 80`) and note **NP-Hard** complexity ($(n-1)!$ vs B&B / DP).",
    },
    {
        "id": "daa-23",
        "unitNumber": 5,
        "topics": ["M-Coloring & Hamiltonian Circuits"],
        "coreRelevance": 9,
        "primaryQuestion": "What is the Hamiltonian Circuit problem? Explain how backtracking is used to find a solution.",
        "sources": [("Summer 2026", "Q.5 OR (a)")],
        "solution": r"""### 1. Introduction / Definition
Given a graph with $n$ vertices, a **Hamiltonian Circuit (Cycle)** is a closed loop path that starts at vertex $1$, visits **every vertex in the graph exactly once**, and returns back to vertex $1$ over an existing edge. Checking if such a loop exists is an **NP-Complete** problem solved cleanly using **Backtracking**.

---

### 2. Detailed Explanation
1. **Path Array (`x[1..n]`):** Store the visited vertex order inside array `x[1..n]`. Because any loop can start anywhere, fix **`x[1] = 1`** and set `x[2..n] = 0`.
2. **Three Simple Rules at Step `k` (`NEXT-VALUE(k)`):** When picking the next vertex `x[k]`:
   - **Rule 1 (Connected Edge):** There must be a direct edge from the previous vertex `x[k-1]` to `x[k]` (`G[x[k-1]][x[k]] == 1`).
   - **Rule 2 (No Repeats):** Vertex `x[k]` must not already appear in `x[1..k-1]`.
   - **Rule 3 (Closes Loop at Last Step):** When $k == n$ (last city), there must ALSO be an edge going home to vertex `1` (`G[x[n]][x[1]] == 1`)!
3. **Turn Back at Dead Ends:** If no vertex satisfies all 3 rules (`x[k] == 0`), **backtrack** immediately to step $k - 1$ and pick another neighbor!

---

### 3. Pseudocode & Graph Trace

```text
HAMILTONIAN(k):
  // Assumes x[1] = 1 and x[2..n] = 0 at start
  repeat:
      NEXT-VALUE(k)
      if x[k] == 0: return            // Dead end -> backtrack!
      if k == n:
          print x[1..n], x[1]         // Found full Hamiltonian loop!
      else:
          HAMILTONIAN(k + 1)

NEXT-VALUE(k):
  repeat:
      x[k] = (x[k] + 1) mod (n + 1)
      if x[k] == 0: return            // Tried all n vertices
      if G[x[k-1]][x[k]] != 0:        // Rule 1: edge exists
          for j = 1 to k - 1:
              if x[j] == x[k]: break  // Rule 2: already used -> skip
          if j == k:                  // Safe new vertex!
              if k < n or (k == n and G[x[n]][x[1]] != 0):  // Rule 3: closes loop
                  return
```

```text
5-Vertex Graph Example:              Backtracking Tree (Start x[1] = 1):
  1 --- 2 --- 3                                [1]
  |   / |     |                            /         \
  |  /  |     |                         [2]           [4]
  4 --- 5 ----+                        /   \
                                    [3]    [5]
  Edges: (1,2),(1,4),(2,3),(2,4),    |      |
         (2,5),(3,5),(4,5)          [5]    Dead end (cannot close back to 1 cleanly)
                                     |
                                    [4] --> edge (4,1) exists!
  Loop Found: 1 -> 2 -> 3 -> 5 -> 4 -> 1
```

---

### 4. Step-by-Step Trace on the 5-Vertex Graph
1. Fix `x[1] = 1`.
2. `k = 2`: Pick neighbor `x[2] = 2` (edge `(1,2)` exists).
3. `k = 3`: Neighbors of `2` are `1 (used), 3, 4, 5` $\to$ try `x[3] = 3`.
4. `k = 4`: Unvisited neighbor of `3` is `5` $\to$ `x[4] = 5`.
5. `k = 5` (last step): Only unvisited vertex left is `4` (`(5,4)` exists), AND closing edge **`(4,1)`** exists!
- **Valid Circuit Found:** **`1 -> 2 -> 3 -> 5 -> 4 -> 1`**!
*(Notice: trying `1 -> 2 -> 4 -> 5 -> 3` gets stuck at `3` because edge `(3,1)` does NOT exist, so Rule 3 rejects it and backtracks!)*

---

### 5. Speed, Comparison & Applications
- **Worst-Case Time:** **$O(N!)$** (`NP-Complete`), **Extra Space:** $O(N)$.
- **Hamiltonian vs. Eulerian:** *Eulerian* walks every **edge** once (fast $O(E)$); *Hamiltonian* visits every **vertex** once (hard NP-Complete).
- **Applications:** Circuit board routing, TSP tour checks, token-ring networks, and DNA fragment assembly.

---

### 6. Exam Memory Hook
- **Definition:** Closed loop visiting **every vertex once** and returning to start.
- **3 `NEXT-VALUE` Rules:** **Edge from previous** + **Not visited before** + **Last node connects back to `x[1]`**.
- **Worst Speed:** **$O(N!)$** (NP-Complete).""",
        "examTip": "Include `HAMILTONIAN(k)` + `NEXT-VALUE(k)` code, draw the 5-vertex graph trace, and highlight the **closing edge check `G[x[n]][x[1]]`** at $k=n$.",
    },
    {
        "id": "daa-24",
        "unitNumber": 5,
        "topics": ["M-Coloring & Hamiltonian Circuits"],
        "coreRelevance": 9,
        "primaryQuestion": "Explain the M-Coloring Problem using backtracking. Illustrate with a small graph.",
        "sources": [("Summer 2026", "Q.5 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
Given a graph with $n$ vertices and $m$ colors `{1, 2, ..., m}`, the **M-Coloring Problem** asks us to color every vertex so that **no two touching vertices (connected by an edge) have the same color**. Checking whether $m$ colors are enough is an **NP-Complete** problem solved cleanly with **Backtracking** (the smallest number of colors needed is called the graph's **chromatic number**).

---

### 2. Detailed Explanation
1. **Color Array (`x[1..n]`):** Store each vertex's chosen color inside `x[1..n]` (initialized to `0` meaning uncolored).
2. **Safe Color Check (`NEXT-VALUE(k)`):** When coloring vertex `k`, try colors `1` through `m` one by one:
   - Scan neighbors `j = 1..n`. If an edge `(k, j)` exists AND `x[k] == x[j]`, that color clashes—try the next color!
3. **Go Forward or Backtrack (`M-COLORING(k)`):**
   - If a safe color fits and $k == n$, print the completed valid coloring `x[1..n]`.
   - If $k < n$, move to the next vertex `M-COLORING(k + 1)`.
   - If *all* $m$ colors clash with neighbors (`x[k] == 0`), **backtrack** to vertex $k - 1$ and change its color!

---

### 3. Pseudocode & Complexity

```text
M-COLORING(k):
  repeat:
      NEXT-VALUE(k)
      if x[k] == 0: return            // No safe color -> backtrack!
      if k == n: print x[1..n]        // All vertices colored safely!
      else:      M-COLORING(k + 1)

NEXT-VALUE(k):
  repeat:
      x[k] = (x[k] + 1) mod (m + 1)
      if x[k] == 0: return            // Tried all m colors
      for j = 1 to n:
          if G[k][j] == 1 and x[k] == x[j]:
              break                   // Clashes with neighbor j!
      if j == n + 1:
          return                      // Safe color found!
```
- **Worst-Case Time:** **$O(n \cdot m^n)$** (checks up to $m$ colors at each of $n$ levels, testing $n$ neighbors).
- **Extra Space:** **$O(n)$** for array `x[1..n]` and recursion depth.

---

### 4. Step-by-Step Graph Example ($n = 4$ Vertices, $m = 3$ Colors)
Consider 4 vertices with edges `(1-2), (1-3), (1-4), (2-3), (3-4)` and $m = 3$ colors (`1 = Red, 2 = Green, 3 = Blue`):

```text
     (1: Red) -------- (2: Green)
       |  \              |
       |    \            |
       |      \          |
     (4: Green) ------ (3: Blue)
```

| Step | Vertex | Neighbors Already Colored | Colors Tried | Chosen | Result |
|---|---|---|---|---|---|
| **1** | **Node 1** | None | `1 (Red)` | **`1 (Red)`** | Safe $\to$ move to `Node 2` |
| **2** | **Node 2** | `1: Red` | `1` (clash), `2 (Green)` | **`2 (Green)`** | Safe $\to$ move to `Node 3` |
| **3** | **Node 3** | `1: Red, 2: Green` | `1` (clash), `2` (clash), `3 (Blue)` | **`3 (Blue)`** | Safe $\to$ move to `Node 4` |
| **4** | **Node 4** | `1: Red, 3: Blue` | `1` (clash), `2 (Green)` | **`2 (Green)`** | Safe & $k == 4$ $\implies$ **Solved!** |

- **Final 3-Coloring:** **`{1: Red, 2: Green, 3: Blue, 4: Green}`** *(with only $m = 2$ colors, Node 3 hits a dead end because Red and Green are both taken by neighbors `1` and `2`!)*.

---

### 5. Real-World Applications
- **Map Coloring:** Coloring countries/states on a map so borders don't blur.
- **CPU Register Assignment in Compilers:** Giving non-clashing variables separate CPU registers.
- **Exam Timetables & Mobile Tower Frequencies:** Giving adjacent radio towers different frequencies so signals don't interfere.

---

### 6. Exam Memory Hook
- **Rule:** Two linked vertices must have **different colors** (`if G[k][j] == 1 && x[k] == x[j] -> clash`).
- **Two Helpers:** `M-COLORING(k)` (recursion) + `NEXT-VALUE(k)` (`(x[k] + 1) mod (m + 1)`).
- **Speed & Space:** **$O(n \cdot m^n)$** time, **$O(n)$** space.
- **Top Applications:** *Map coloring, Exam slots, Compiler registers, Radio towers*.""",
        "examTip": "Draw a 4-node graph with a triangle (`1-2-3`) so $m=2$ fails and $m=3$ succeeds cleanly, and write the $O(n \\cdot m^n)$ complexity.",
    },
]
