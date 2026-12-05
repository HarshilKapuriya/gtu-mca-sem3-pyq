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
**Asymptotic notation** is a mathematical notation used in Design and Analysis of Algorithms (DAA) to describe the efficiency, running time, or memory growth rate of an algorithm as the input size $n \to \infty$. By focusing on the dominant growth term and discarding constant coefficients and lower-order terms, it enables hardware-independent comparison of algorithms.

### 2. Detailed Explanation
The three standard asymptotic notations measure upper, lower, and tight bounds on algorithm complexity:

1. **Big-O Notation ($O$) — Upper Bound / Worst-Case Complexity:**
   - Provides an **upper limit** ("at most") on the growth rate of a function $f(n)$ as $n$ increases.
   - Formally: $f(n) = O(g(n))$ iff there exist positive constants $c > 0$ and $n_0 > 0$ such that $0 \le f(n) \le c \cdot g(n)$ for all $n \ge n_0$.
   - *Purpose:* Measures worst-case running time so we can guarantee an algorithm never runs slower than the bound.
2. **Big-Omega Notation ($\Omega$) — Lower Bound / Best-Case Complexity:**
   - Provides a **lower limit** ("at least") on the minimum number of operations an algorithm must perform.
   - Formally: $f(n) = \Omega(g(n))$ iff there exist positive constants $c > 0$ and $n_0 > 0$ such that $0 \le c \cdot g(n) \le f(n)$ for all $n \ge n_0$.
   - *Purpose:* Identifies the best-case floor or minimum work required regardless of input.
3. **Theta Notation ($\Theta$) — Tight Bound / Exact Growth Rate:**
   - Bounds $f(n)$ both from above and below, specifying the **exact asymptotic growth rate** when best-case and worst-case orders match.
   - Formally: $f(n) = \Theta(g(n))$ iff there exist positive constants $c_1, c_2 > 0$ and $n_0 > 0$ such that $0 \le c_1 g(n) \le f(n) \le c_2 g(n)$ for all $n \ge n_0$.
4. **Common Growth Functions (Order of Growth):**
   - From fastest to slowest: **Constant $O(1)$ < Logarithmic $O(\log n)$ < Linear $O(n)$ < Linearithmic $O(n \log n)$ < Quadratic $O(n^2)$ < Cubic $O(n^3)$ < Exponential $O(2^n)$ < Factorial $O(n!)$**.
   - *Library Analogy:* Finding a book when told *"shelf 5"* takes **$O(1)$** regardless of 10 or 1,000,000 books; checking books one-by-one takes **$O(n)$**.
5. **Why Asymptotic Analysis Matters:**
   - CPU clock speed and compiler flags change constant factors, whereas asymptotic order dictates scalability when $n$ reaches millions of records.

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
| **Bound Meaning** | Asymptotic **Upper Bound** ("at most") | Asymptotic **Lower Bound** ("at least") | Asymptotic **Tight Bound** ("exact order") |
| **Typical Case** | Worst-case complexity | Best-case complexity | When best and worst cases match |
| **Formal Inequality ($\forall n \ge n_0$)** | $0 \le f(n) \le c \cdot g(n)$ | $0 \le c \cdot g(n) \le f(n)$ | $0 \le c_1 g(n) \le f(n) \le c_2 g(n)$ |
| **Code / Real-World Example** | Linear search / checking every student notebook: $O(n)$ | Checking first array item `arr[0] == key`: $\Omega(1)$ | Attendance roll call of all $n$ students: $\Theta(n)$ |

### 4. Step-by-Step Code & Mathematical Examples
1. **Linear & Nested Loop Examples:**
   ```c
   // Single loop printing n student names -> always runs n times -> Theta(n)
   for (int i = 0; i < n; i++) {
       printf("%s\n", student[i]);
   }

   // Nested n x n loop -> always performs at least and at most n^2 ops -> Theta(n^2)
   for (int i = 0; i < n; i++) {
       for (int j = 0; j < n; j++) {
           printf("*");
       }
   }
   ```
2. **Formal Mathematical Proof:** Show $f(n) = 3n^2 + 5n + 2 = \Theta(n^2)$:
   - *Upper bound ($O$):* For $n \ge 1$, $3n^2 + 5n + 2 \le 3n^2 + 5n^2 + 2n^2 = 10n^2 \implies c_2 = 10, n_0 = 1$.
   - *Lower bound ($\Omega$):* For $n \ge 1$, $3n^2 + 5n + 2 \ge 3n^2 \implies c_1 = 3, n_0 = 1$.
   - Since $3n^2 \le f(n) \le 10n^2$ for all $n \ge 1$, **$f(n) = \Theta(n^2)$**.

### 5. Applications & Limitations
- **Applications:** Predicting worst-case runtime, comparing competing sorting/searching algorithms objectively, and selecting scalable data structures.
- **Limitations:** Ignores constant factors and lower-order terms, so for small input sizes $n$, an $O(n^2)$ algorithm with tiny constants (like Insertion Sort) can outperform an $O(n \log n)$ algorithm.

### 6. Exam Memory Hook
- **Big-O ($O$) $\to$ At Most (Upper Bound / Worst Case)**.
- **Big-Omega ($\Omega$) $\to$ At Least (Lower Bound / Best Case)**.
- **Big-Theta ($\Theta$) $\to$ Exact Tight Bound ($c_1 g(n) \le f(n) \le c_2 g(n)$)**.
- Order of growth: **$O(1) < O(\log n) < O(n) < O(n \log n) < O(n^2) < O(n^3) < O(2^n) < O(n!)$**.""",
        "examTip": "Draw all three asymptotic graphs ($O, \\Omega, \\Theta$), state formal inequalities with constants $c, n_0$, and include both code loop examples and the growth hierarchy.",
    },
    {
        "id": "daa-02",
        "unitNumber": 1,
        "topics": ["Role of Algorithms in Computing", "Insertion Sort & Algorithm Analysis"],
        "coreRelevance": 12,
        "primaryQuestion": "What is an Algorithm? Explain the role of algorithms in computing and demonstrate algorithm analysis using Insertion Sort.",
        "sources": [("Winter 2025", "Q.1 (a)"), ("Summer 2026", "Q.1 (a)")],
        "solution": r"""### 1. Introduction / Definition
An **algorithm** is a finite, well-defined sequence of unambiguous computational steps that accepts zero or more inputs, transforms them systematically, and produces a desired output in finite time. **Algorithm analysis** determines the computational resources (primarily **time** and **memory space**) required by an algorithm as a function of input size $n$.

### 2. Detailed Explanation

#### A. Five Essential Characteristics of an Algorithm
1. **Input:** Accepts zero or more well-specified inputs externally.
2. **Output:** Produces at least one clearly defined result.
3. **Definiteness:** Every instruction is crisp, exact, and unambiguous.
4. **Finiteness:** Always terminates after a finite number of steps on every valid input.
5. **Effectiveness:** Every step is basic enough to be executed accurately in finite time.

#### B. Role of Algorithms as a Technology in Computing
6. **Algorithms Equal Hardware Performance:** Just like faster CPUs, SSDs, or GPUs, efficient algorithms are a foundational technology—an $O(n \log n)$ sorting algorithm like Merge Sort running on a modest laptop easily beats an $O(n^2)$ Insertion Sort running on a supercomputer when $n = 10^6$.
7. **Ubiquitous Real-World Computing Infrastructure:** Algorithms power internet routing and Google Maps shortest paths (Dijkstra/Bellman-Ford), bioinformatics DNA alignment (LCS Dynamic Programming), search engine ranking, e-commerce cryptography, and data compression (Huffman coding).

#### C. Principles of Analyzing Insertion Sort (RAM Model)
8. **Line-by-Line Cost Analysis:** Under the single-processor **Random-Access Machine (RAM)** model, each primitive instruction executes sequentially with constant cost $c_k$, and total running time $T(n)$ equals the sum of `(cost of statement) × (execution count)` across input size $n$.

### 3. Insertion Sort Pseudocode & Cost Breakdown

```text
INSERTION-SORT(A, n)                         Cost   Times Executed
1. for j = 2 to n:                            c1    n
2.     key = A[j]                             c2    n - 1
3.     // Insert A[j] into sorted A[1..j-1]
4.     i = j - 1                              c4    n - 1
5.     while i > 0 and A[i] > key:            c5    sum(j=2..n) t_j
6.         A[i + 1] = A[i]                    c6    sum(j=2..n) (t_j - 1)
7.         i = i - 1                          c7    sum(j=2..n) (t_j - 1)
8.     A[i + 1] = key                         c8    n - 1
```

$$T(n) = c_1 n + c_2(n-1) + c_4(n-1) + c_5 \sum_{j=2}^{n} t_j + c_6 \sum_{j=2}^{n} (t_j - 1) + c_7 \sum_{j=2}^{n} (t_j - 1) + c_8(n-1)$$

| Case | Condition on Input Array | $t_j$ Value | Total Time $T(n)$ | Asymptotic Bound |
|---|---|---|---|---|
| **Best Case** | Already sorted in ascending order | $t_j = 1$ | $a n + b$ (linear) | **$\Theta(n)$** |
| **Worst Case** | Reverse sorted (descending order) | $t_j = j \implies \sum_{j=2}^n j = \frac{n(n+1)}{2} - 1$ | $a n^2 + b n + c$ (quadratic) | **$\Theta(n^2)$** |
| **Average Case** | Randomly ordered elements | $t_j \approx j/2$ | $\approx \frac{1}{2}$ worst-case work | **$\Theta(n^2)$** |

### 4. Step-by-Step Working Example of Insertion Sort
Sort $A = [5, 2, 4, 6, 1, 3]$:
- **$j=2$ (`key = 2`):** Compare with `5` $\to$ shift `5` right $\to$ `[2, 5, 4, 6, 1, 3]`
- **$j=3$ (`key = 4`):** Compare with `5`, insert before `5` $\to$ `[2, 4, 5, 6, 1, 3]`
- **$j=4$ (`key = 6`):** `6 > 5` (1 comparison, no shifts!) $\to$ `[2, 4, 5, 6, 1, 3]`
- **$j=5$ (`key = 1`):** Shifts `6, 5, 4, 2` right $\to$ `[1, 2, 4, 5, 6, 3]`
- **$j=6$ (`key = 3`):** Shifts `6, 5, 4` right $\to$ **Sorted: `[1, 2, 3, 4, 5, 6]`**.

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Simple to implement, **in-place** ($O(1)$ extra memory), **stable** (preserves equal keys' order), and **adaptive** ($O(n)$ on nearly sorted inputs).
- **Disadvantages:** Slow $\Theta(n^2)$ performance on large unsorted datasets.
- **Applications:** Used as the base-case subroutine inside hybrid sorts like **Timsort** (Python/Java) and **Introsort** for small subarrays ($n \le 32$).

### 6. Exam Memory Hook
- **5 Properties:** *Input, Output, Definiteness, Finiteness, Effectiveness*.
- **Algorithms = Technology:** Efficiency matters more than raw hardware speed at large $n$.
- **Insertion Sort Bounds:** Best **$\Theta(n)$** (sorted), Worst & Average **$\Theta(n^2)$** (reverse sorted), Space **$O(1)$**.
- Remember the **cost-times-frequency sum** using $t_j$ for the inner `while` loop.""",
        "examTip": "Include the 5 properties of an algorithm, explain *algorithms as a technology* with a sorting comparison, and derive **Best $\\Theta(n)$** and **Worst $\\Theta(n^2)$** from `INSERTION-SORT` line costs.",
    },
    {
        "id": "daa-03",
        "unitNumber": 2,
        "topics": ["Maximum-Subarray Problem"],
        "coreRelevance": 12,
        "primaryQuestion": "Explain the Maximum Subarray Problem. Describe how the Divide-and-Conquer approach is used to solve it with an example.",
        "sources": [("Winter 2025", "Q.1 (b)"), ("Summer 2026", "Q.2 (a)")],
        "solution": r"""### 1. Introduction / Definition
Given a one-dimensional array $A[low \dots high]$ containing positive, negative, or zero integers, the **Maximum Subarray Problem** asks us to find a **non-empty contiguous subarray** $A[i \dots j]$ ($low \le i \le j \le high$) whose elements yield the **largest possible sum**. Using **Divide-and-Conquer**, this problem improves from $\Theta(n^2)$ brute force down to **$\Theta(n \log n)$**.

### 2. Detailed Explanation: Divide-and-Conquer Paradigm
A divide-and-conquer algorithm breaks a problem into smaller similar subproblems (**Divide**), solves them recursively down to base cases (**Conquer**), and merges results (**Combine**).

1. **Divide Step:** Split array $A[low \dots high]$ as evenly as possible at the midpoint $mid = \lfloor (low + high) / 2 \rfloor$ into two subarrays: $A[low \dots mid]$ and $A[mid + 1 \dots high]$.
2. **Three Possible Locations of the Optimal Subarray:** Any maximum subarray $A[i \dots j]$ must lie in exactly one of three locations:
   - **Case 1 (Entirely Left):** $low \le i \le j \le mid$ (solved recursively).
   - **Case 2 (Entirely Right):** $mid + 1 \le i \le j \le high$ (solved recursively).
   - **Case 3 (Crossing Midpoint):** $low \le i \le mid < j \le high$.
3. **Conquer Step:** Recursively call `FIND-MAXIMUM-SUBARRAY` on the left half and right half. Base case: when `low == high`, return `(low, high, A[low])`.
4. **Combine Step (Handling the Crossing Subarray):**
   - Unlike the left/right subproblems, a crossing subarray is **not** a smaller independent instance of the original problem because it has the strict constraint that it **must contain indices $mid$ and $mid+1$**.
   - Therefore, we find it in linear **$\Theta(n)$** time by scanning outward from $mid$:
     - Scan left from $mid$ down to $low$ to find the maximum suffix sum `left_sum`.
     - Scan right from $mid+1$ up to $high$ to find the maximum prefix sum `right_sum`.
     - Combine them: `cross_sum = left_sum + right_sum`.
5. **Final Selection:** Return whichever of `(left_sum, right_sum, cross_sum)` has the greatest total sum.

### 3. Algorithm Pseudocode & Complexity Analysis

```text
FIND-MAX-CROSSING-SUBARRAY(A, low, mid, high):
  left_sum = -INF; sum = 0
  for i = mid downto low:
      sum = sum + A[i]
      if sum > left_sum:
          left_sum = sum
          max_left = i
  right_sum = -INF; sum = 0
  for j = mid + 1 to high:
      sum = sum + A[j]
      if sum > right_sum:
          right_sum = sum
          max_right = j
  return (max_left, max_right, left_sum + right_sum)

FIND-MAXIMUM-SUBARRAY(A, low, high):
  if high == low:
      return (low, high, A[low])                  // Base case: 1 element
  mid = floor((low + high) / 2)
  (l_low, l_high, l_sum) = FIND-MAXIMUM-SUBARRAY(A, low, mid)
  (r_low, r_high, r_sum) = FIND-MAXIMUM-SUBARRAY(A, mid + 1, high)
  (c_low, c_high, c_sum) = FIND-MAX-CROSSING-SUBARRAY(A, low, mid, high)
  if l_sum >= r_sum and l_sum >= c_sum: return (l_low, l_high, l_sum)
  else if r_sum >= l_sum and r_sum >= c_sum: return (r_low, r_high, r_sum)
  else: return (c_low, c_high, c_sum)
```

| Metric | Brute Force | Divide & Conquer | Kadane's Algorithm (Linear DP) |
|---|---|---|---|
| **Time Complexity** | $\Theta(n^2)$ | **$\Theta(n \log n)$** via $T(n) = 2T(n/2) + \Theta(n)$ | $\Theta(n)$ |
| **Auxiliary Space** | $O(1)$ | $O(\log n)$ recursion stack | $O(1)$ |

### 4. Step-by-Step Worked Examples
#### Example 1 (From Study Notes): $A = [-2, 1, -3, 4, -1, 2, 1, -5, 4]$ (indices $0 \dots 8$, $mid = 4$)
- **Left Half $[0 \dots 4]$ (`[-2, 1, -3, 4, -1]`):** Best subarray is `[4]` $\implies \text{sum} = 4$.
- **Right Half $[5 \dots 8]$ (`[2, 1, -5, 4]`):** Best subarray is `[4]` $\implies \text{sum} = 4$.
- **Crossing Midpoint (`mid = 4`, $A[4] = -1$):**
  - Scan left from index $4 \to 0$: sums are $-1, \mathbf{3} (=4-1), 0, 1, -1 \implies$ `left_sum = 3` at `max_left = 3` (`[4, -1]`).
  - Scan right from index $5 \to 8$: sums are $2, \mathbf{3} (=2+1), -2, 2 \implies$ `right_sum = 3` at `max_right = 6` (`[2, 1]`).
  - `cross_sum = 3 + 3 = 6` for subarray **`[4, -1, 2, 1]`**!
- **Final Output:** `max(4, 4, 6) = 6` for subarray **`[4, -1, 2, 1]`**.

#### Example 2: $A = [-2, -5, 6, -2, -3, 1, 5, -6]$
- The crossing subarray `{6, -2, -3, 1, 5}` yields the maximum sum **`7`**.

### 5. Applications & Limitations
- **Applications:** Stock market maximum single-buy/single-sell profit analysis (using daily price change differences), genomic sequence scoring, and image brightness strip detection.
- **Limitation:** While Divide-and-Conquer achieves $\Theta(n \log n)$, Kadane's DP algorithm achieves $\Theta(n)$ time and $O(1)$ space—though Divide-and-Conquer generalizes easily to parallel processing and 2D/segment-tree range queries.

### 6. Exam Memory Hook
- **Divide-and-Conquer = Divide, Conquer, Combine**.
- **3 Subarray Cases:** Entirely Left, Entirely Right, or **Crossing Midpoint** (found in $\Theta(n)$).
- **Recurrence:** $T(n) = 2T(n/2) + \Theta(n) \implies \mathbf{\Theta(n \log n)}$ (Master Theorem Case 2).
- Remember the worked array **`[-2, 1, -3, 4, -1, 2, 1, -5, 4]` → `[4, -1, 2, 1]` = 6**.""",
        "examTip": "State the **3 Divide-and-Conquer phases**, draw or trace the crossing midpoint scan on `[-2, 1, -3, 4, -1, 2, 1, -5, 4]`, and solve $T(n) = 2T(n/2) + \\Theta(n)$.",
    },
    {
        "id": "daa-04",
        "unitNumber": 2,
        "topics": ["Substitution, Recursion-Tree & Master Methods"],
        "coreRelevance": 13,
        "primaryQuestion": "What is a recurrence relation? Explain the methods for solving recurrences and solve T(n) = 2T(n/2) + n using the Substitution Method.",
        "sources": [("Winter 2025", "Q.2 OR (b)"), ("Summer 2026", "Q.2 (b)")],
        "solution": r"""### 1. Introduction / Definition
A **recurrence relation** is a mathematical equation or inequality that defines the running time $T(n)$ of a recursive algorithm on an input of size $n$ in terms of its running time on smaller inputs plus the non-recursive divide/combine work (for example, Merge Sort's $T(n) = 2T(n/2) + n$).

### 2. Detailed Explanation: Three Methods for Solving Recurrences
1. **Substitution Method ("Guess and Prove by Induction"):**
   - **Step 1:** Guess the asymptotic form of the solution (e.g., $O(n \log n)$).
   - **Step 2:** Assume the bound holds inductively for all smaller inputs (such as $\lfloor n/2 \rfloor$).
   - **Step 3:** Substitute the inductive hypothesis into the recurrence and prove algebraically that it holds for $n$ as well as the base cases.
   - *Strength:* Most general and rigorous method—works even when Master Theorem fails.
2. **Recursion-Tree Method (Level-by-Level Cost Tree):**
   - Expands the recurrence into a tree where each node represents the local cost of a recursive call and branches represent subproblems.
   - Sum the cost of each level ($n$ at level $0, 1, \dots$), count the total levels ($\log_2 n + 1$), add base-case leaf cost ($\Theta(n)$), and sum across all levels.
   - *Strength:* Great visual intuition for discovering the right guess before using Substitution.
3. **Master Method (Theorem for Divide-and-Conquer):**
   - Provides direct closed-form solutions for recurrences of the form $T(n) = aT(n/b) + f(n)$ where $a \ge 1, b > 1$:
     - **Case 1 ($f(n) = O(n^{\log_b a - \epsilon})$):** Leaf-heavy $\implies T(n) = \Theta(n^{\log_b a})$.
     - **Case 2 ($f(n) = \Theta(n^{\log_b a} \log^k n)$):** Balanced levels $\implies T(n) = \Theta(n^{\log_b a} \log^{k+1} n)$.
     - **Case 3 ($f(n) = \Omega(n^{\log_b a + \epsilon})$ + regularity):** Root-heavy $\implies T(n) = \Theta(f(n))$.

### 3. Visual Recursion Tree & Method Comparison

```text
Recursion Tree for T(n) = 2T(n/2) + n:
Level 0:               n                        -> Cost = n
                    /     \
Level 1:         n/2       n/2                  -> Cost = n/2 + n/2 = n
                /   \     /   \
Level 2:      n/4   n/4 n/4   n/4               -> Cost = 4 * (n/4) = n
               :     :   :     :
Level log2(n): T(1) T(1) ... T(1) (n leaves)    -> Cost = n * T(1) = Theta(n)
--------------------------------------------------------------------------------
Total Work = (log2 n) levels * n + Theta(n) = Theta(n log n)
```

| Method | Core Idea | Best Used When |
|---|---|---|
| **Substitution** | Guess bound + prove via Mathematical Induction | Rigorous proof or irregular recurrences |
| **Recursion Tree** | Sum costs level-by-level across tree height | Visualizing work distribution & forming guesses |
| **Master Method** | Compare $f(n)$ vs. $n^{\log_b a}$ directly | Standard $T(n) = aT(n/b) + f(n)$ divide-and-conquer |

---

### 4. Step-by-Step Solution of $T(n) = 2T(n/2) + n$ via Substitution Method
*(Given $T(n) = 2T(\lfloor n/2 \rfloor) + n$, with base case $T(1) = 1$ or $T(n) = \Theta(1)$ for small $n$.)*

#### Part A: Prove Upper Bound $T(n) = O(n \log n)$
1. **Guess:** We claim $T(n) \le c \cdot n \log_2 n$ for a suitable constant $c > 0$ and all $n \ge n_0$.
2. **Inductive Hypothesis:** Assume the inequality holds for all positive integers $m < n$ (specifically $m = \lfloor n/2 \rfloor$):
   $$T(\lfloor n/2 \rfloor) \le c \lfloor n/2 \rfloor \log_2(\lfloor n/2 \rfloor) \le c \frac{n}{2} \log_2 \frac{n}{2}$$
3. **Inductive Step:** Substitute into the recurrence:
   $$T(n) = 2T(\lfloor n/2 \rfloor) + n$$
   $$T(n) \le 2 \left( c \frac{n}{2} \log_2 \frac{n}{2} \right) + n$$
   Using $\log_2(n/2) = \log_2 n - \log_2 2 = \log_2 n - 1$:
   $$T(n) \le c n (\log_2 n - 1) + n = c n \log_2 n - c n + n$$
   $$T(n) \le c n \log_2 n - (c - 1)n$$
   Whenever **$c \ge 1$**, $(c - 1)n \ge 0$, so:
   $$T(n) \le c n \log_2 n$$
4. **Boundary (Base Case) Check:**
   - Note that at $n = 1$, $c \cdot 1 \log_2 1 = 0$, which fails to bound $T(1) = 1$.
   - Fix this by picking base cases **$n = 2$ and $n = 3$** ($n_0 = 2$): for $n \ge 4$, $\lfloor n/2 \rfloor \ge 2$, so the induction never touches $n = 1$! Choosing $c \ge \max\left(1,\; \frac{T(2)}{2 \log_2 2},\; \frac{T(3)}{3 \log_2 3}\right)$ validates the base cases.
   - Hence **$T(n) = O(n \log n)$**.

#### Part B: Lower Bound & Final Tight Bound
- By identical induction proving $T(n) \ge c' n \log_2 n$ for $0 < c' \le 1$, **$T(n) = \Omega(n \log n)$**.
- Combining both bounds: **$T(n) = \Theta(n \log n)$**.

### 5. Applications
- Solving recurrences determines the exact efficiency of classic divide-and-conquer algorithms including **Merge Sort** ($T(n)=2T(n/2)+n \implies \Theta(n \log n)$), **Binary Search** ($T(n)=T(n/2)+1 \implies \Theta(\log n)$), and **Strassen's Matrix Multiplication** ($T(n)=7T(n/2)+n^2 \implies \Theta(n^{2.81})$).

### 6. Exam Memory Hook
- **3 Solving Methods:** *Substitution (Induction), Recursion-Tree (Level sums), Master Theorem ($a$ vs $b^k$)*.
- **Substitution Steps:** Guess $c n \log n$ $\to$ Substitute $n/2$ $\to$ Simplify $\log(n/2) = \log n - 1$ $\to$ Require $c \ge 1$ $\to$ Set base cases $n_0 = 2, 3$ (to skip $\log 1 = 0$).
- **Master Theorem Quick Check on $T(n)=2T(n/2)+n$:** $a=2, b=2, n^{\log_2 2}=n = f(n)$ (Case 2) $\implies \mathbf{\Theta(n \log n)}$.""",
        "examTip": "Show the algebraic simplification $\\log_2(n/2) = \\log_2 n - 1$ and explicitly justify shifting base cases to $n=2,3$ because $\\log_2 1 = 0$.",
    },
    {
        "id": "daa-05",
        "unitNumber": 3,
        "topics": ["Elements of Dynamic Programming"],
        "coreRelevance": 13,
        "primaryQuestion": "What is Dynamic Programming? State and explain the elements of dynamic programming and steps to solve a DP problem.",
        "sources": [("Winter 2025", "Q.2 (b)"), ("Summer 2026", "Q.3 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
**Dynamic Programming (DP)** is a powerful algorithm design technique used primarily for **optimization problems**. It solves complex problems by breaking them into simpler subproblems, solving each subproblem **only once**, and storing its result in a table (**memoization** or **tabulation**) so identical subproblems never need to be recomputed.

### 2. Detailed Explanation

#### A. Key Elements of Dynamic Programming
A problem is suitable for Dynamic Programming when it exhibits these foundational elements:

1. **Optimal Substructure:**
   - A problem exhibits *optimal substructure* if an optimal solution to the entire problem contains within it optimal solutions to its subproblems.
   - *Example (Shortest Path vs. Longest Simple Path):* If $u \to v \to w$ is the shortest path from $u$ to $w$, then $u \to v$ must also be the shortest path from $u$ to $v$. (By contrast, unweighted *longest simple path* lacks independent optimal substructure because subpaths cannot share vertices.)
2. **Overlapping Subproblems:**
   - A recursive algorithm revisits the **same small subproblems repeatedly** rather than generating brand-new subproblems at every step (unlike Merge Sort, where divide-and-conquer creates disjoint halves).
   - *Fibonacci Example:* In naive recursive `fib(5)`:
     `fib(5)` calls `fib(4) + fib(3)`; `fib(4)` calls `fib(3) + fib(2)`—computing `fib(3)` twice and `fib(2)` three times! Caching results collapses exponential $O(2^n)$ to linear $O(n)$.
3. **Memoization (Top-Down) vs. Tabulation (Bottom-Up):**
   - **Top-Down Memoization:** Maintains the natural recursive structure and checks a lookup table (`lookup[n] == -1`) before computing; if already solved, returns the cached value immediately.
   - **Bottom-Up Tabulation:** Solves the smallest subproblems first and iteratively fills an array/DP table up to the final goal—avoiding recursion stack overhead.

#### B. Four Standard Steps to Develop a DP Algorithm (CLRS)
1. **Characterize the structure** of an optimal solution.
2. **Recursively define the value** of an optimal solution (derive the DP recurrence relation).
3. **Compute the value** of an optimal solution, typically in a **bottom-up** iterative manner.
4. **Construct an optimal solution** from the stored choice pointers/tables (e.g., backtracking `b[i,j]` in LCS or `s[i,j]` in Matrix-Chain).

### 3. Visual Recursion Overlap & Memoization Code

```text
Naive Recursive Call Tree for fib(5) (Overlapping Subproblems highlighted):
                    fib(5)
                 /          \
            fib(4)          [fib(3)]
           /      \         /      \
      [fib(3)]   [fib(2)] [fib(2)]  fib(1)
      /     \
   [fib(2)] fib(1)
-> fib(3) computed 2 times; fib(2) computed 3 times! DP computes each ONCE.
```

| Aspect | Divide & Conquer | Dynamic Programming | Greedy Method |
|---|---|---|---|
| **Subproblems** | **Disjoint / independent** | **Overlapping** (shared subproblems) | Single greedy choice shrinks problem |
| **Table / Storage** | Not needed | Stores subproblem results in table | No table; decision is irrevocable |
| **Optimality** | Exact via combine step | Always **globally optimal** (tries all choices) | Optimal only if greedy-choice holds |
| **Examples** | Merge Sort, Binary Search | Rod Cutting, LCS, Matrix Chain, OBST | Prim's, Kruskal's, Activity Selection |

```c
// Top-Down Memoized Fibonacci from Unit-3 Study Notes
#define MAX 50
int lookup[MAX]; // initialized to -1

int fib(int n) {
    if (lookup[n] == -1) {
        if (n <= 1) lookup[n] = n;
        else lookup[n] = fib(n - 1) + fib(n - 2);
    }
    return lookup[n];
}
```

### 4. Practical Working Comparison (Fibonacci `n = 5`)
- **Naive Recursion:** Makes 15 recursive calls ($O(2^n)$ exponential blowup).
- **Memoization (`lookup[0..5]`):** Computes `fib(0)=0`, `fib(1)=1`, `fib(2)=1`, `fib(3)=2`, `fib(4)=3`, `fib(5)=5` **exactly once each**, requiring only $O(n)$ time and $O(n)$ space.

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Converts exponential brute-force algorithms into fast polynomial-time solutions and guarantees global optimality.
- **Disadvantages:** Requires extra memory ($O(n)$ or $O(n^2)$ DP tables) and fails when subproblems do not overlap or lack optimal substructure.
- **Applications:** Sequence alignment (LCS/bioinformatics), optimal resource cutting (Rod Cutting), Matrix Chain ordering, 0/1 Knapsack, and shortest-path routing (Floyd-Warshall/Bellman-Ford).

### 6. Exam Memory Hook
- **2 Core Pillars:** **Optimal Substructure** + **Overlapping Subproblems**.
- **2 Implementation Styles:** **Top-Down Memoization** (recursion + `lookup[]`) vs **Bottom-Up Tabulation** (iterative DP table).
- **4 CLRS Steps:** *Characterize structure → Define recurrence → Compute bottom-up → Reconstruct solution*.
- Contrast clearly against Divide & Conquer (**disjoint vs overlapping subproblems**).""",
        "examTip": "Always explain **Optimal Substructure** and **Overlapping Subproblems** with the `fib(5)` overlap tree, contrast **Memoization vs Tabulation**, and list all **4 DP steps**.",
    },
    {
        "id": "daa-06",
        "unitNumber": 3,
        "topics": ["Rod Cutting Problem"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain the Rod Cutting problem using Dynamic Programming. Find the optimal profit for length n = 4 with lengths Li = {1, 2, 3, 4} and prices Pi = {10, 24, 30, 40}.",
        "sources": [("Winter 2025", "Q.4 (b)"), ("Summer 2026", "Q.3 (a)")],
        "solution": r"""### 1. Introduction / Definition
The **Rod Cutting Problem** is a classic **Dynamic Programming (DP)** optimization problem (closely related to Unbounded Knapsack). Given a rod of length $n$ inches and a price table $P_i$ specifying the selling price for every piece length $i \in \{1, 2, \dots, n\}$, determine the **maximum revenue $r_n$** obtainable by cutting the rod into integer-length pieces (or leaving it uncut) and selling them.

### 2. Detailed Explanation
1. **Exponential Brute Force ($2^{n-1}$ Ways):** A rod of length $n$ has $n - 1$ potential integer cut positions; trying every subset of cuts checks $2^{n-1}$ combinations, which becomes intractable as $n$ grows.
2. **Optimal Substructure:** Suppose the optimal cut makes a **first piece of length $i$** ($1 \le i \le n$) earning $P_i$, leaving a remaining rod of length $n - i$. Then the remaining rod of length $n - i$ must itself be cut optimally to earn $r_{n-i}$!
3. **DP Recurrence Relation:**
   $$r_0 = 0, \qquad r_n = \max_{1 \le i \le n} \big( P_i + r_{n-i} \big)$$
   *(Here $i = n$ corresponds to making **no cut** at all and earning $P_n + r_0 = P_n$.)*
4. **Overlapping Subproblems:** Computing $r_4$ needs $r_3, r_2, r_1, r_0$; computing $r_3$ also needs $r_2, r_1, r_0$. Using **Bottom-Up Tabulation**, we compute $r_0, r_1, r_2, \dots, r_n$ once in order and reuse stored values.
5. **Tracking Optimal Cuts (`s[j]`):** Maintaining an auxiliary array $s[1 \dots n]$ storing the optimal *first cut length* $i$ at each length $j$ lets us print the exact sequence of pieces.

### 3. Bottom-Up DP Algorithm & Complexity

```text
EXTENDED-BOTTOM-UP-CUT-ROD(P, n):
  let r[0..n] and s[0..n] be new arrays
  r[0] = 0
  for j = 1 to n:
      q = -INF
      for i = 1 to j:
          if q < P[i] + r[j - i]:
              q = P[i] + r[j - i]
              s[j] = i               // record optimal first piece length
      r[j] = q
  return r, s

PRINT-CUT-ROD-SOLUTION(P, n):
  (r, s) = EXTENDED-BOTTOM-UP-CUT-ROD(P, n)
  while n > 0:
      print s[n]
      n = n - s[n]
```
- **Time Complexity:** $\Theta(n^2)$ (two nested loops: $\sum_{j=1}^n j = \frac{n(n+1)}{2}$ iterations vs. $\Theta(2^n)$ naive recursion).
- **Space Complexity:** $\Theta(n)$ for arrays `r[0..n]` and `s[0..n]`.

---

### 4. Step-by-Step Numerical Working
#### Problem Input (Winter 2025 Exam): $n = 4$, $L_i = \{1, 2, 3, 4\}$, $P_i = \{10, 24, 30, 40\}$

| Rod Length $j$ | All Candidate First Cuts ($P_i + r_{j-i}$ for $i = 1 \dots j$) | Max Revenue $r_j$ | Optimal First Cut $s[j]$ |
|---|---|---|---|
| **$j = 0$** | Base case (zero-length rod) | **$0$** | — |
| **$j = 1$** | $i=1: P_1 + r_0 = 10 + 0 = 10$ | **$10$** | `1` |
| **$j = 2$** | $i=1: 10 + r_1 = 10 + 10 = 20$<br>$i=2: 24 + r_0 = 24 + 0 = \mathbf{24}$ | **$24$** | `2` |
| **$j = 3$** | $i=1: 10 + r_2 = 10 + 24 = \mathbf{34}$<br>$i=2: 24 + r_1 = 24 + 10 = \mathbf{34}$<br>$i=3: 30 + r_0 = 30 + 0 = 30$ | **$34$** | `1` (or `2`) |
| **$j = 4$** | $i=1: 10 + r_3 = 10 + 34 = 44$<br>**$i=2: 24 + r_2 = 24 + 24 = 48$**<br>$i=3: 30 + r_1 = 30 + 10 = 40$<br>$i=4: 40 + r_0 = 40 + 0 = 40$ | **$48$** | **`2`** |

- **Reconstructing Optimal Cuts via `s[]`:** Start at $n = 4 \implies$ cut $s[4] = \mathbf{2}$, remaining length $= 4 - 2 = 2 \implies$ cut $s[2] = \mathbf{2}$, remaining $= 0$.
- **Maximum Obtainable Profit ($r_4$):** **48** (cut rod into two pieces of lengths **2 and 2**, yielding $24 + 24 = 48$ vs. selling uncut for $40$).

*(Note: For the alternative study-notes example $L=\{1,2,3,4\}, P=\{2,5,7,8\}$, the exact same DP table yields $r_4 = 10$ by cutting $2 + 2$.)*

### 5. Real-World Applications
- **Industrial Material Cutting:** Cutting metal rods, electrical cables, timber, or fabric rolls to minimize waste and maximize revenue.
- **Operating Systems & Cloud Scheduling:** Partitioning fixed memory blocks or compute budgets into highest-value allocations.

### 6. Exam Memory Hook
- **Recurrence:** $r_0 = 0$, $r_n = \max_{1 \le i \le n}(P_i + r_{n-i})$.
- **Complexity:** Improves exponential $O(2^n)$ to **$\Theta(n^2)$ time** and **$\Theta(n)$ space**.
- **Exam Calculation Check (`Pi = {10, 24, 30, 40}`):** $r_1=10, r_2=24, r_3=34, \mathbf{r_4=48}$ via cuts **2 + 2**.""",
        "examTip": "Write out every candidate calculation $P_i + r_{j-i}$ row-by-row for $j=1..4$ and trace `s[j]` back to show the final cuts (`2 + 2`) earning `48`.",
    },
    {
        "id": "daa-07",
        "unitNumber": 3,
        "topics": ["Longest Common Subsequence (LCS)"],
        "coreRelevance": 13,
        "primaryQuestion": "Define the Longest Common Subsequence (LCS) problem, write its recurrence and DP algorithm, and find the LCS of X = {A, B, C, B} and Y = {B, D, C, A, B}.",
        "sources": [("Winter 2025", "Q.3 OR (a)"), ("Summer 2026", "Q.3 (b)")],
        "solution": r"""### 1. Introduction / Definition
A **subsequence** of a sequence $X$ is derived by deleting zero or more elements from $X$ without altering the relative left-to-right order of the remaining elements (elements need not be contiguous). Given two sequences $X = \langle x_1, x_2, \dots, x_m \rangle$ and $Y = \langle y_1, y_2, \dots, y_n \rangle$, the **Longest Common Subsequence (LCS)** problem finds a common subsequence $Z$ of both $X$ and $Y$ having the **maximum possible length**.

### 2. Detailed Explanation
1. **Why Brute Force Fails:** A sequence of length $m$ has $2^m$ distinct subsequences. Checking each subsequence of $X$ against $Y$ takes $\Theta(n \cdot 2^m)$ exponential time, which is infeasible for long DNA strings or files.
2. **Prefix Definition:** Define $X_i = \langle x_1, \dots, x_i \rangle$ as the $i$-th prefix of $X$ ($X_0$ is empty).
3. **Optimal Substructure (Two Cases):** Let $c[i, j]$ be the LCS length of prefixes $X_i$ and $Y_j$:
   - **Match ($x_i = y_j$):** The common character must belong to the LCS; append it to the LCS of $X_{i-1}$ and $Y_{j-1}$ $\implies c[i, j] = c[i-1, j-1] + 1$.
   - **Mismatch ($x_i \neq y_j$):** The LCS of $(X_i, Y_j)$ cannot end with both $x_i$ and $y_j$, so it is the longer of $\text{LCS}(X_{i-1}, Y_j)$ and $\text{LCS}(X_i, Y_{j-1})$ $\implies c[i, j] = \max(c[i-1, j], c[i, j-1])$.
4. **DP Recurrence Relation:**
   $$c[i, j] = \begin{cases} 0 & \text{if } i = 0 \text{ or } j = 0 \\ c[i-1, j-1] + 1 & \text{if } i, j > 0 \text{ and } x_i = y_j \\ \max\big(c[i-1, j],\; c[i, j-1]\big) & \text{if } i, j > 0 \text{ and } x_i \neq y_j \end{cases}$$
5. **Reconstructing the LCS Sequence:** Alongside value table `c[0..m, 0..n]`, maintain direction table `b[1..m, 1..n]` storing arrows (`DIAG ↖`, `UP ↑`, `LEFT ←`) to trace back the actual common characters in $O(m + n)$ time.

### 3. Dynamic Programming Algorithm & Complexity

```text
LCS-LENGTH(X, Y):
  m = X.length;  n = Y.length
  let c[0..m, 0..n] and b[1..m, 1..n] be new tables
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
  else if b[i, j] == "UP":
      PRINT-LCS(b, X, i - 1, j)
  else:
      PRINT-LCS(b, X, i, j - 1)
```
- **Time Complexity:** $\Theta(m \cdot n)$ (fills an $(m+1)\times(n+1)$ table in $O(1)$ per cell).
- **Space Complexity:** $\Theta(m \cdot n)$ (reducible to $O(\min(m, n))$ if only length is needed).

---

### 4. Step-by-Step DP Table for $X = \{A, B, C, B\}$ ($m=4$) and $Y = \{B, D, C, A, B\}$ ($n=5$)

| $c[i,j]$ | $0\ (\varepsilon)$ | $1\ (B)$ | $2\ (D)$ | $3\ (C)$ | $4\ (A)$ | $5\ (B)$ |
|---|---|---|---|---|---|---|
| **$0\ (\varepsilon)$** | `0` | `0` | `0` | `0` | `0` | `0` |
| **$1\ (A)$** | `0` | `0 ↑` | `0 ↑` | `0 ↑` | **`1 ↖`** | `1 ←` |
| **$2\ (B)$** | `0` | **`1 ↖`** | `1 ←` | `1 ←` | `1 ↑` | **`2 ↖`** |
| **$3\ (C)$** | `0` | `1 ↑` | `1 ↑` | **`2 ↖`** | `2 ←` | `2 ↑` |
| **$4\ (B)$** | `0` | `1 ↖` | `1 ↑` | `2 ↑` | `2 ↑` | **`3 ↖`** |

**Backtracking from $c[4, 5] = 3$:**
1. At `(4, 5)`: $X[4]=B == Y[5]=B$ (`↖`) $\to$ output **`B`**, move to `(3, 4)`.
2. At `(3, 4)`: $X[3]=C \neq Y[4]=A$, $c[3,3]=2, c[2,4]=2$ (`←` or `↑` depending on tie-break; following `←` goes to `(3, 3)`).
3. At `(3, 3)`: $X[3]=C == Y[3]=C$ (`↖`) $\to$ output **`C`**, move to `(2, 2)`.
4. At `(2, 2)`: `←` moves to `(2, 1)`, where $X[2]=B == Y[1]=B$ (`↖`) $\to$ output **`B`**, move to `(1, 0)` $\to$ stop.

- **LCS Result:** **Length = `3`**, Sequence = **`{B, C, B}`** *(note: `↑` at `(3,4)` also yields valid alternate LCS `{A, C, B}` of length 3)*.
*(Study-notes example: `"AGGTAB"` & `"GXTXAYB"` gives LCS `"GTAB"` of length `4`.)*

### 5. Applications
- **Version Control (`git diff`):** Finds minimal line insertions/deletions between two versions of a file.
- **Bioinformatics:** Compares DNA/RNA/protein sequences to measure genetic similarity.
- **Plagiarism & Spell Checkers:** Measures structural text similarity.

### 6. Exam Memory Hook
- **Recurrence:** Match $\implies 1 + c[i-1,j-1]$ (`↖`); Mismatch $\implies \max(c[i-1,j], c[i,j-1])$ (`↑` or `←`).
- **Complexity:** **$\Theta(mn)$ time** and **$\Theta(mn)$ space**.
- **Exam Answer Check (`{A,B,C,B}` & `{B,D,C,A,B}`):** LCS length = **3** (**`{B, C, B}`**).""",
        "examTip": "Always write the 3-case piecewise recurrence, full DP table with arrows (`↖`, `↑`, `←`), and trace the backtracking steps to print `{B, C, B}`.",
    },
    {
        "id": "daa-08",
        "unitNumber": 4,
        "topics": ["Kruskal's & Prim's MST Algorithms"],
        "coreRelevance": 13,
        "primaryQuestion": "Write and explain Prim's Algorithm for finding a Minimum Spanning Tree (MST) with an example.",
        "sources": [("Winter 2025", "Q.4 OR (a)"), ("Summer 2026", "Q.4 (a)")],
        "solution": r"""### 1. Introduction / Definition
Given a connected, undirected, weighted graph $G = (V, E)$, a **Spanning Tree** is an acyclic subgraph connecting all $|V|$ vertices using $|V|-1$ edges. A **Minimum Spanning Tree (MST)** is a spanning tree whose sum of edge weights is minimized. **Prim's Algorithm** is a **greedy** algorithm that starts at an arbitrary root vertex $r$ and grows a single connected tree $A$ step-by-step by repeatedly adding the **lightest safe edge** connecting a vertex inside $A$ to a vertex outside $A$.

### 2. Detailed Explanation: How Prim's Algorithm Works
1. **Cut Property (Greedy Choice):** At each step, the set of selected vertices $V_A$ and unvisited vertices $V - V_A$ form a cut. Choosing the minimum-weight edge crossing this cut is provably safe for an MST.
2. **Vertex Keys & Predecessors:** Every vertex $v \in V$ maintains two fields:
   - `v.key`: Minimum weight of any edge connecting $v$ to a vertex already in the growing MST (initialized to $\infty$, except root `r.key = 0`).
   - `v.pi`: Parent vertex in the MST (initialized to `NIL`).
3. **Min-Priority Queue (`Q`):** Initially contains all vertices `G.V`. Each iteration calls `EXTRACT-MIN(Q)` to pick the lightest frontier vertex $u$, permanently adding `(u.pi, u)` to the MST.
4. **Key Relaxation (Decrease-Key):** For every neighbor $v$ of $u$ still in $Q$, if $w(u, v) < v.\text{key}$, update `v.pi = u` and `v.key = w(u, v)`.
5. **Termination:** Repeats until $Q$ is empty, yielding $|V| - 1$ MST edges `{ (v, v.pi) : v in V - {r} }`.

### 3. Algorithm Pseudocode & Complexity

```text
MST-PRIM(G, w, r):
  for each u in G.V:
      u.key = INF
      u.pi = NIL
  r.key = 0
  Q = G.V                        // Min-priority queue keyed by .key
  while Q is not empty:
      u = EXTRACT-MIN(Q)         // Vertex closest to current tree
      for each v in G.Adj[u]:
          if v in Q and w(u, v) < v.key:
              v.pi = u
              v.key = w(u, v)    // DECREASE-KEY in min-heap
```

| Priority Queue Implementation | Time Complexity | Best Suited Graph |
|---|---|---|
| **Unsorted Array / Adj. Matrix** | **$O(V^2)$** | Dense graphs ($E \approx V^2$) |
| **Binary Min-Heap + Adj. List** | **$O((V + E) \log V) = O(E \log V)$** | Standard sparse/medium graphs |
| **Fibonacci Heap + Adj. List** | **$O(E + V \log V)$** | Very large dense graphs |

---

### 4. Step-by-Step Worked Example
Consider a 5-vertex undirected weighted graph with vertices `{A, B, C, D, E}` and edges:
`(A-B: 2), (A-C: 3), (B-C: 1), (B-D: 4), (C-D: 5), (C-E: 6), (D-E: 7)`. Start at root `r = A`:

```text
      2         4
  A ----- B -------- D
   \      |1       / |7
   3\     |    5 /   |
     \--- C -------- E
               6
```

| Step | Extracted $u$ | Edge Added to MST | Updated Neighbor Keys in $Q$ (`key (parent)`) |
|---|---|---|---|
| **Init** | — | — | `A:0, B:INF, C:INF, D:INF, E:INF` |
| **1** | **`A`** (`0`) | (Root `A`) | `B:2(A), C:3(A), D:INF, E:INF` |
| **2** | **`B`** (`2`) | **`(A, B)` [wt 2]** | `C:1(B)` *(improved from 3!)*, `D:4(B)`, `E:INF` |
| **3** | **`C`** (`1`) | **`(B, C)` [wt 1]** | `D:4(B)` *(5 > 4, unchanged)*, `E:6(C)` |
| **4** | **`D`** (`4`) | **`(B, D)` [wt 4]** | `E:6(C)` *(7 > 6, unchanged)* |
| **5** | **`E`** (`6`) | **`(C, E)` [wt 6]** | Queue empty — Done! |

- **Selected MST Edges:** `(A, B), (B, C), (B, D), (C, E)` (4 edges $= |V| - 1$).
- **Minimum Total Cost:** $2 + 1 + 4 + 6 = \mathbf{13}$.

### 5. Applications & Comparison with Kruskal's
- **Real-World Applications (Study Notes):** Laying optical fiber telecom cables across towns, electrical power grid wiring, water pipeline layout, and cluster analysis.
- **Prim's vs. Kruskal's:** Prim's grows **one connected tree** from a root ($O(V^2)$ or $O(E \log V)$ — great for **dense** graphs), whereas Kruskal's sorts edges globally and merges **disjoint forest trees** using Union-Find ($O(E \log V)$ — great for **sparse** graphs).

### 6. Exam Memory Hook
- **Strategy:** Greedy **vertex-centric** growth from root $r$ (`r.key = 0`).
- **Loop:** `EXTRACT-MIN(Q)` + update adjacent `v.key = w(u,v)` if smaller.
- **Complexity:** **$O(E \log V)$** (binary heap) or **$O(V^2)$** (adjacency matrix).
- An MST of $|V|$ vertices always has **$|V| - 1$ edges** and **no cycles**.""",
        "examTip": "Include the complete `MST-PRIM` pseudocode, trace a 5-node graph step-by-step showing a key improvement (like `C` dropping from `3` to `1`), and state both $O(E \\log V)$ and $O(V^2)$ complexities.",
    },
    {
        "id": "daa-09",
        "unitNumber": 4,
        "topics": ["Activity-Selection Problem"],
        "coreRelevance": 13,
        "primaryQuestion": "What is the Activity-Selection Problem? Explain how the greedy strategy is used to solve it with an example.",
        "sources": [("Winter 2025", "Q.5 OR (b)"), ("Summer 2026", "Q.4 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
Given a set $S = \{a_1, a_2, \dots, a_n\}$ of $n$ proposed activities sharing a single non-shareable resource (such as a lecture hall or machine), where each activity $a_i$ has a fixed start time $s_i$ and finish time $f_i$ ($0 \le s_i < f_i$), the **Activity-Selection Problem** seeks a **maximum-size subset** of **mutually compatible (non-overlapping)** activities. Two activities $i$ and $j$ are compatible iff their half-open intervals $[s_i, f_i)$ and $[s_j, f_j)$ do not overlap—i.e., $s_i \ge f_j$ or $s_j \ge f_i$.

### 2. Detailed Explanation: Greedy Strategy
1. **Why Greedy Works (Greedy-Choice Property + Optimal Substructure):**
   - Instead of computing a DP table over all pairs of intervals, we can always make one locally best choice that leaves the **maximum remaining unscheduled time** for future activities.
2. **Earliest Finish Time Criterion:**
   - **Rule:** Sort all activities in **ascending order of finish time** ($f_1 \le f_2 \le \dots \le f_n$) and always pick the compatible activity with the **earliest finish time**.
   - *Why Not Earliest Start or Shortest Duration?* Selecting earliest start can pick a 10-hour activity blocking 5 shorter ones; picking shortest duration can straddle two adjacent compatible activities. Only **earliest finish time** guarantees an optimal global subset!
3. **Iterative Selection Procedure (From Unit-4 Notes):**
   - **Step 1:** Sort `act[]` in ascending order of finish time `f[]`.
   - **Step 2:** Select the first activity (`A = {a_1}`) and record its finish time `f[1]`.
   - **Step 3:** Scan remaining activities $m = 2 \dots n$; if `s[m] >= f[last_selected]`, append $a_m$ to `A` and update `last_selected = m`.
   - **Step 4:** Return the optimal compatible schedule `A`.

### 3. Greedy Algorithm Pseudocode & Complexity

```text
GREEDY-ACTIVITY-SELECTOR(s, f, n):
  // Prerequisite: activities sorted so f[1] <= f[2] <= ... <= f[n]
  A = {a_1}
  k = 1                       // index of most recently selected activity
  for m = 2 to n:
      if s[m] >= f[k]:        // compatible (non-overlapping) check
          A = A union {a_m}
          k = m
  return A
```
- **Selection Loop Time Complexity:** $\Theta(n)$ when activities are pre-sorted by finish time.
- **Total Time Including Sorting:** **$O(n \log n)$** (dominated by sorting finish times).
- **Space Complexity:** $O(1)$ auxiliary (besides output set $A$).

---

### 4. Step-by-Step Worked Example (From Study Material)
Given 6 activities (`a1..a6`) with start and finish times:
`a1: (5, 9)`, `a2: (1, 2)`, `a3: (3, 4)`, `a4: (0, 6)`, `a5: (5, 7)`, `a6: (8, 9)`.

**Step 1: Sort in Ascending Order of Finish Time ($f$):**

| Activity | $a_2$ | $a_3$ | $a_4$ | $a_5$ | $a_1$ | $a_6$ |
|---|---|---|---|---|---|---|
| **Start ($s_i$)** | 1 | 3 | 0 | 5 | 5 | 8 |
| **Finish ($f_i$)** | **2** | **4** | **6** | **7** | **9** | **9** |

**Step 2 & 3: Greedy Scan:**
1. Pick **$a_2$ `[1, 2)`** (earliest finish time `2`) $\implies \text{sol} = \{a_2\}$, `lastFinish = 2`.
2. Check $a_3$ `[3, 4)`: $s = 3 \ge 2$ (compatible!) $\implies$ **Select $a_3$**, `sol = {a2, a3}`, `lastFinish = 4`.
3. Check $a_4$ `[0, 6)`: $s = 0 < 4$ (overlaps!) $\implies$ **Skip $a_4$**.
4. Check $a_5$ `[5, 7)`: $s = 5 \ge 4$ (compatible!) $\implies$ **Select $a_5$**, `sol = {a2, a3, a5}`, `lastFinish = 7`.
5. Check $a_1$ `[5, 9)`: $s = 5 < 7$ (overlaps!) $\implies$ **Skip $a_1$**.
6. Check $a_6$ `[8, 9)`: $s = 8 \ge 7$ (compatible!) $\implies$ **Select $a_6$**, `sol = {a2, a3, a5, a6}`, `lastFinish = 9`.

- **Optimal Schedule:** **`{a2, a3, a5, a6}`** $\to$ `(1,2), (3,4), (5,7), (8,9)` (**4 activities**).

### 5. Applications & Difference from Job Sequencing
- **Applications:** Meeting room booking, CPU/GPU interval job scheduling, and single-runway airport slot allocation.
- **Activity Selection vs. Job Sequencing:** Activity Selection has **fixed start/finish intervals** and maximizes the **count** of activities; Job Sequencing allows unit-time jobs anywhere before a **deadline** and maximizes **total profit**.

### 6. Exam Memory Hook
- **Greedy Criterion:** Always sort by **ascending Finish Time ($f_i$)**—never start time or duration!
- **Compatibility Check:** `s[m] >= f[k]`.
- **Complexity:** **$O(n \log n)$** with sorting, **$\Theta(n)$** if pre-sorted.
- **Exam Table Check:** `a2(1,2), a3(3,4), a5(5,7), a6(8,9)` $\implies$ **4 activities**.""",
        "examTip": "Explicitly justify **earliest finish time** (leaves maximum remaining interval) and walk step-by-step through the sorted 6-activity trace table.",
    },
    {
        "id": "daa-10",
        "unitNumber": 5,
        "topics": ["N-Queens (4-Queens & 8-Queens)"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain the Backtracking method and the N-Queens (4-Queens / 8-Queens) problem. Solve 4-Queens and explain the steps for 8-Queens.",
        "sources": [("Winter 2025", "Q.5 (a)"), ("Summer 2026", "Q.5 (b)")],
        "solution": r"""### 1. Introduction / Definition
**Backtracking** is a systematic, modified brute-force search strategy built on **Depth-First Search (DFS)** over a **State Space Tree** to solve decision and constraint-satisfaction problems. Instead of blindly generating every possible combination, it constructs partial solutions incrementally and immediately prunes ("backtracks" from) any branch whose constraints are violated by a **feasibility (bounding) function**. The **N-Queens Problem** asks us to place $N$ chess queens on an $N \times N$ chessboard so that no two queens attack each other.

### 2. Detailed Explanation

#### A. Rules & Constraints of N-Queens
Two queens attack each other if they lie on the **same row**, **same column**, or **same diagonal**.
1. **Implicit Constraint (One Queen per Row):** Assign queen $k$ strictly to row $k$, storing only its column choice `x[k] in {1..N}` (a tuple `(x[1], x[2], ..., x[N])`).
2. **Explicit Column Constraint:** No two queens may share a column: $x[i] \neq c$ for all previously placed queens $i < k$.
3. **Explicit Diagonal Constraint:** Two queens at $(i, x[i])$ and $(k, c)$ share a diagonal iff the row distance equals the column distance:
   $$|i - k| = |x[i] - c|$$
4. **State Space Tree & Pruning:** If placing a queen at $(k, c)$ violates either constraint, the bounding function `PLACE(k, c)` returns `FALSE` and backtracks immediately—pruning an entire subtree of $(N - k)!$ invalid configurations.

#### B. Extending from 4-Queens to 8-Queens
5. For **8-Queens**, the state space has $8^8 = 16,777,216$ raw placements (or $8! = 40,320$ permutations), yet backtracking visits only a tiny fraction of nodes before finding solutions (there are **92 total solutions**, or **12 fundamental solutions** up to symmetry).
6. For example, starting row 1 at `(1, 1)`, row 2 checks columns `1..8` (`1, 2` fail $\to$ picks `5`), continuing recursively with `NQUEENS(k+1, 8)` and backtracking whenever a row has no valid column.

### 3. Backtracking Algorithm & State Space Visual

```text
PLACE(k, c):                           // Can queen k be placed at column c?
  for i = 1 to k - 1:
      if x[i] == c or abs(x[i] - c) == abs(i - k):
          return FALSE
  return TRUE

NQUEENS(k, n):
  for c = 1 to n:
      if PLACE(k, c):
          x[k] = c
          if k == n:
              print x[1..n]            // Valid solution found!
          else:
              NQUEENS(k + 1, n)
```

```text
4-Queens State Space Pruning Sketch (Partial Trace):
                 Root
         /        |        \
      x1=1       x1=2       ...
      /  \         |
  x2=3   x2=4    x2=4
   |      |        |
 Dead!  x3=2     x3=1
          |        |
        Dead!    x4=3  --> SOLUTION: (2, 4, 1, 3)

  Final 4-Queens Board (2, 4, 1, 3)         8-Queens Verified Solution (1, 5, 8, 6, 3, 7, 2, 4)
      1   2   3   4                           Row 1: Col 1  |  Row 5: Col 3
    +---+---+---+---+                         Row 2: Col 5  |  Row 6: Col 7
  1 | . | Q | . | . |                         Row 3: Col 8  |  Row 7: Col 2
  2 | . | . | . | Q |                         Row 4: Col 6  |  Row 8: Col 4
  3 | Q | . | . | . |
  4 | . | . | Q | . |
    +---+---+---+---+
```

### 4. Step-by-Step 4-Queens Trace
1. **Try `x[1] = 1`:**
   - Row 2: col 1 (same col), col 2 (diagonal `|1-2|=|1-2|`) invalid $\to$ try `x[2] = 3` $\to$ Row 3 has NO safe column $\to$ **backtrack** to Row 2!
   - Try `x[2] = 4` $\to$ `x[3] = 2` is safe $\to$ Row 4 (`1,2,3,4`) all attacked $\to$ **backtrack** all the way to Row 1!
2. **Try `x[1] = 2`:**
   - Row 2: cols 1, 2, 3 attacked $\to$ **`x[2] = 4`** is safe!
   - Row 3: **`x[3] = 1`** is safe (`|1-3|=2 \neq |2-1|=1`, `|2-3|=1 \neq |4-1|=3`)!
   - Row 4: cols 1, 2, 4 attacked $\to$ **`x[4] = 3`** is safe!
   - **Solution Reached:** **`(2, 4, 1, 3)`**! *(Mirror solution: `(3, 1, 4, 2)`.)*

### 5. Complexity, Advantages & Applications
- **Worst-Case Time Complexity:** $O(N!)$ (drastically pruned in practice by `PLACE(k, c)`). **Space Complexity:** $O(N)$ recursion stack + solution array `x[1..N]`.
- **Applications:** Constraint-satisfaction solvers, Sudoku, VLSI routing, Hamiltonian cycles, and M-Coloring.

### 6. Exam Memory Hook
- **Backtracking = DFS + State Space Tree + Feasibility Pruning**.
- **N-Queens Bounding Condition:** Reject if `x[i] == c` OR `abs(x[i] - c) == abs(i - k)`.
- **4-Queens Solution:** **`(2, 4, 1, 3)`** and **`(3, 1, 4, 2)`**.
- **8-Queens Facts:** 92 total solutions (12 fundamental); sample solution **`(1, 5, 8, 6, 3, 7, 2, 4)`**.""",
        "examTip": "Draw the **4-Queens state-space tree showing dead-end backtracking from `x1=1`** AND the **4x4 solved board `(2, 4, 1, 3)`**, plus `PLACE(k,c)` and `NQUEENS(k,n)`.",
    },
    {
        "id": "daa-11",
        "unitNumber": 2,
        "topics": ["Strassen's Matrix Multiplication"],
        "coreRelevance": 11,
        "primaryQuestion": "Write and explain Strassen's algorithm for matrix multiplication.",
        "sources": [("Winter 2025", "Q.2 (a)")],
        "solution": r"""### 1. Introduction / Definition
**Strassen's Algorithm** (Volker Strassen, 1969) is an efficient **Divide-and-Conquer** algorithm for multiplying two $n \times n$ square matrices (where $n = 2^k$) faster than traditional $\Theta(n^3)$ multiplication. By algebraically rearranging quadrant multiplications, it reduces the number of recursive submatrix multiplications per level from **8 down to 7**, improving asymptotic time complexity to **$\Theta(n^{\log_2 7}) \approx \Theta(n^{2.8074})$**.

### 2. Detailed Explanation
1. **Standard Matrix Multiplication ($\Theta(n^3)$):** Computing each of $n^2$ entries takes $n$ scalar multiplications ($O(n^3)$ total).
2. **Naive Divide-and-Conquer ($\Theta(n^3)$):** Partitioning $A, B, C$ into four $n/2 \times n/2$ submatrices computes $C_{11} = A_{11}B_{11} + A_{12}B_{21}$, etc., requiring **8 recursive matrix multiplications** and 4 matrix additions:
   $$T(n) = 8T(n/2) + \Theta(n^2) \implies \Theta(n^{\log_2 8}) = \Theta(n^3) \text{ (no asymptotic speedup!)}$$
3. **Strassen's Key Insight (7 Products, 18 Additions/Subtractions):**
   - Since matrix addition/subtraction takes only $\Theta(n^2)$ while recursive multiplications dominate the exponent, trading **1 multiplication** for extra additions shrinks the recurrence branching factor from $8$ to $7$:
     $$T(n) = 7T(n/2) + \Theta(n^2)$$
4. **Power-of-2 Padding:** If $n$ is not a power of 2, pad matrices with trailing rows and columns of zeros up to the next $2^k$.

### 3. Strassen's 7 Equations & Complexity Comparison

Partition $A, B, C$ into $n/2 \times n/2$ quadrants:
$$A = \begin{pmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{pmatrix}, \quad B = \begin{pmatrix} B_{11} & B_{12} \\ B_{21} & B_{22} \end{pmatrix}, \quad C = \begin{pmatrix} C_{11} & C_{12} \\ C_{21} & C_{22} \end{pmatrix}$$

**Compute the 7 Recursive Products ($P_1 \dots P_7$):**
- $P_1 = A_{11}(B_{12} - B_{22})$
- $P_2 = (A_{11} + A_{12})B_{22}$
- $P_3 = (A_{21} + A_{22})B_{11}$
- $P_4 = A_{22}(B_{21} - B_{11})$
- $P_5 = (A_{11} + A_{22})(B_{11} + B_{22})$
- $P_6 = (A_{12} - A_{22})(B_{21} + B_{22})$
- $P_7 = (A_{11} - A_{21})(B_{11} + B_{12})$

**Combine into Result Quadrants ($C_{ij}$):**
- $C_{11} = P_5 + P_4 - P_2 + P_6$
- $C_{12} = P_1 + P_2$
- $C_{21} = P_3 + P_4$
- $C_{22} = P_5 + P_1 - P_3 - P_7$

| Method | Recursive Calls per Level | Recurrence | Time Complexity |
|---|---|---|---|
| **Traditional / Naive D&C** | 8 multiplications | $T(n) = 8T(n/2) + \Theta(n^2)$ | $\Theta(n^3)$ |
| **Strassen's Algorithm** | **7 multiplications** | $T(n) = 7T(n/2) + \Theta(n^2)$ | **$\Theta(n^{\log_2 7}) \approx \Theta(n^{2.8074})$** |

### 4. Step-by-Step $2 \times 2$ Numerical Example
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
- **Result:** $\begin{pmatrix} 19 & 22 \\ 43 & 50 \end{pmatrix}$ (matches standard multiplication identically!).

### 5. Limitations in Practical Applications (From Unit-2 Study Notes)
1. **High Constant Factors:** For small/typical matrices ($n < 128$), the overhead of 18 additions/subtractions makes Strassen slower than standard multiplication.
2. **Not Ideal for Sparse Matrices:** Specialized sparse algorithms are much faster when most entries are zero.
3. **Extra Recursion Memory:** Temporary submatrices consume extra heap/stack space.
4. **Numerical Stability Issues:** Subtracting large floating-point entries introduces greater rounding error than naive multiplication.

### 6. Exam Memory Hook
- **7 Multiplications instead of 8:** $T(n) = 7T(n/2) + \Theta(n^2) \implies \mathbf{\Theta(n^{\log_2 7}) \approx \Theta(n^{2.81})}$.
- **Quick check on $C_{ij}$ signs:** $C_{12} = P_1 + P_2$, $C_{21} = P_3 + P_4$; $C_{11}$ has $+P_5 + P_4 - P_2 + P_6$; $C_{22}$ has $+P_5 + P_1 - P_3 - P_7$.
- Remember **4 practical limitations** from notes (*high constants, sparse matrices, extra space, floating-point errors*).""",
        "examTip": "Write all 7 $P_1..P_7$ equations, verify with a quick $2 \\times 2$ numeric example, derive $\\Theta(n^{\\log_2 7})$, and list the 4 practical drawbacks.",
    },
    {
        "id": "daa-12",
        "unitNumber": 3,
        "topics": ["Matrix-Chain Multiplication"],
        "coreRelevance": 11,
        "primaryQuestion": "What is the Matrix Chain Multiplication problem? Write and explain the dynamic programming algorithm to find the optimal parenthesization.",
        "sources": [("Winter 2025", "Q.3 (a)")],
        "solution": r"""### 1. Introduction / Definition
Given a chain of $n$ compatible matrices $\langle A_1, A_2, \dots, A_n \rangle$ where matrix $A_i$ has dimensions $p_{i-1} \times p_i$, matrix multiplication is **associative**—meaning all valid parenthesizations yield the exact same product matrix, yet differ wildly in the total number of **scalar multiplications**. The **Matrix Chain Multiplication (MCM)** problem uses **Dynamic Programming** to find a parenthesization that **minimizes total scalar multiplications**.

### 2. Detailed Explanation
1. **Cost of Multiplying Two Matrices:** Multiplying a $(p \times q)$ matrix by a $(q \times r)$ matrix requires **$p \cdot q \cdot r$** scalar multiplications.
2. **Why Brute Force Fails:** The number of ways to parenthesize $n$ matrices equals the Catalan number $\Omega(4^n / n^{3/2})$—exponentially large!
3. **Optimal Substructure:** Any optimal parenthesization of $A_i \cdots A_j$ splits at some index $k$ ($i \le k < j$) into $(A_i \cdots A_k)$ and $(A_{k+1} \cdots A_j)$, where both sub-chains must themselves be parenthesized optimally.
4. **DP Recurrence Relation:** Let $m[i, j]$ be the minimum scalar multiplications for $A_i \cdots A_j$:
   $$m[i, j] = \begin{cases} 0 & \text{if } i = j \\ \min_{i \le k < j} \big( m[i, k] + m[k+1, j] + p_{i-1} p_k p_j \big) & \text{if } i < j \end{cases}$$
5. **Diagonal Bottom-Up Evaluation:** Because $m[i, j]$ depends on shorter chains, initialize the main diagonal $m[i, i] = 0$ (chain length $l = 1$), then fill diagonals in increasing chain length $l = 2, 3, \dots, n$, recording the optimal split point $s[i, j] = k$ to reconstruct parentheses.

### 3. Algorithm Pseudocode & Complexity

```text
MATRIX-CHAIN-ORDER(p):
  n = p.length - 1                     // number of matrices
  let m[1..n, 1..n] and s[1..n-1, 2..n] be new tables
  for i = 1 to n:
      m[i, i] = 0                      // length-1 chains cost 0
  for l = 2 to n:                      // l = chain length
      for i = 1 to n - l + 1:
          j = i + l - 1
          m[i, j] = INF
          for k = i to j - 1:
              q = m[i, k] + m[k + 1, j] + p[i - 1] * p[k] * p[j]
              if q < m[i, j]:
                  m[i, j] = q
                  s[i, j] = k          // optimal split point
  return m, s

PRINT-OPTIMAL-PARENS(s, i, j):
  if i == j: print "A_" + i
  else:
      print "("
      PRINT-OPTIMAL-PARENS(s, i, s[i, j])
      PRINT-OPTIMAL-PARENS(s, s[i, j] + 1, j)
      print ")"
```
- **Time Complexity:** **$\Theta(n^3)$** (3 nested loops over $l, i, k$).
- **Space Complexity:** **$\Theta(n^2)$** for tables $m$ and $s$.

---

### 4. Step-by-Step Worked Example (From Study Material)
Consider 3 matrices with dimension array $p = [10, 100, 5, 50]$:
$A_1(10 \times 100)$, $A_2(100 \times 5)$, $A_3(5 \times 50)$ ($n = 3$).
- **Chain Length $l = 1$:** $m[1,1] = m[2,2] = m[3,3] = 0$.
- **Chain Length $l = 2$:**
  - $m[1,2] = p_0 p_1 p_2 = 10 \times 100 \times 5 = \mathbf{5,000}$ ($s[1,2] = 1$)
  - $m[2,3] = p_1 p_2 p_3 = 100 \times 5 \times 50 = \mathbf{25,000}$ ($s[2,3] = 2$)
- **Chain Length $l = 3$ ($m[1, 3]$):** Compare $k = 1$ vs. $k = 2$:
  - $k = 1 \implies A_1(A_2 A_3)$: $m[1,1] + m[2,3] + 10 \cdot 100 \cdot 50 = 0 + 25000 + 50000 = 75,000$.
  - $k = 2 \implies (A_1 A_2)A_3$: $m[1,2] + m[3,3] + 10 \cdot 5 \cdot 50 = 5000 + 0 + 2500 = \mathbf{7,500}$ ($s[1,3] = 2$)!
- **Optimal Parenthesization:** **`((A1 A2) A3)`** taking **7,500 multiplications** (10x faster than `75,000`!).
*(Study-notes 5-matrix chain `[4, 10, 3, 12, 20, 7]` follows the exact same diagonal table: $m[1,2]=120, m[2,3]=360, m[3,4]=720, m[4,5]=1680$, then $m[1,3]=\min(120+0+4\cdot 3\cdot 12=264,\; 0+360+4\cdot 10\cdot 12=840)=264$, etc.)*

### 5. Applications
- **Database Query Optimizers:** Determining the cheapest join order across multiple relational tables.
- **Compilers & Tensor Frameworks (PyTorch/TensorFlow):** Optimizing chained matrix/tensor contractions in deep learning graphs and 3D computer graphics pipelines.

### 6. Exam Memory Hook
- **Split Cost Formula:** $m[i,k] + m[k+1,j] + p_{i-1} p_k p_j$.
- **Table Fill Order:** Main diagonal $m[i,i] = 0$, then increasing chain length **$l = 2 \dots n$**.
- **Complexity:** **$\Theta(n^3)$ time**, **$\Theta(n^2)$ space**.
- Classic 3-matrix proof: `(A1 A2)A3 = 7,500` vs `A1(A2 A3) = 75,000` (10x difference!).""",
        "examTip": "Always include the **cost recurrence**, **`MATRIX-CHAIN-ORDER` + `PRINT-OPTIMAL-PARENS`**, and a **numeric 3-matrix comparison** showing why order saves 10x operations.",
    },
    {
        "id": "daa-13",
        "unitNumber": 3,
        "topics": ["Optimal Binary Search Trees (OBST)"],
        "coreRelevance": 10,
        "primaryQuestion": "What is an Optimal Binary Search Tree (OBST)? Explain the role of Dynamic Programming in constructing it.",
        "sources": [("Summer 2026", "Q.3 OR (a)")],
        "solution": r"""### 1. Introduction / Definition
Given a sorted sequence of $n$ distinct keys $K = \langle k_1 < k_2 < \dots < k_n \rangle$ along with known search probabilities/frequencies $p_i$ (for successful searches of $k_i$) and optional dummy probabilities $q_i$ (for unsuccessful searches falling into intervals $d_0 \dots d_n$), an **Optimal Binary Search Tree (OBST)** is a Binary Search Tree arranged so that its **expected total search cost** (weighted average number of key comparisons) is minimized.

### 2. Detailed Explanation
1. **Why a Standard Height-Balanced BST Isn't Always Optimal:**
   - A standard AVL/height-balanced BST minimizes worst-case height ($\log n$), treating every key as equally likely. However, in dictionaries or compilers, keywords like `if` or `for` are searched far more often than rare keywords—placing high-frequency keys near the root drastically lowers average search time!
2. **Exponential Catalan Search Space:**
   - With $n$ keys, the number of distinct BST structures is the Catalan number $C_n = \frac{1}{n+1}\binom{2n}{n} = \Omega(4^n / n^{3/2})$ (e.g., 3 keys form 5 BSTs). Exhaustive enumeration is exponential.
3. **Expected Search Cost Formula:**
   $$E[\text{search cost in } T] = \sum_{i=1}^{n} (\text{depth}_T(k_i) + 1) p_i + \sum_{i=0}^{n} (\text{depth}_T(d_i) + 1) q_i$$
4. **Role of Dynamic Programming (Optimal Substructure + Overlapping Subproblems):**
   - Suppose key $k_r$ ($i \le r \le j$) is chosen as the root of the optimal subtree covering keys $k_i \dots k_j$.
   - Its left subtree ($k_i \dots k_{r-1}$) and right subtree ($k_{r+1} \dots k_j$) **must themselves be OBSTs**!
   - Crucially, pushing both subtrees down by 1 level increases the depth of every key and dummy node inside them by `+1`, adding their total probability sum $w(i, j)$ to the subtree cost.

### 3. DP Recurrence, Algorithm & Complexity

Define $w(i, j) = \sum_{l=i}^{j} p_l + \sum_{l=i-1}^{j} q_l$ (if only frequencies $f_i$ are given, $w(i,j) = \sum_{l=i}^j f_l$).
$$e[i, j] = \begin{cases} q_{i-1} & \text{if } j = i - 1 \quad (\text{or } 0 \text{ when ignoring dummy keys}) \\ \min_{i \le r \le j} \big( e[i, r-1] + e[r+1, j] + w(i, j) \big) & \text{if } i \le j \end{cases}$$

```text
OPTIMAL-BST(p, q, n):
  for i = 1 to n + 1:
      e[i, i - 1] = q[i - 1]
      w[i, i - 1] = q[i - 1]
  for l = 1 to n:                       // subtree length l
      for i = 1 to n - l + 1:
          j = i + l - 1
          e[i, j] = INF
          w[i, j] = w[i, j - 1] + p[j] + q[j]
          for r = i to j:               // try every root r
              t = e[i, r - 1] + e[r + 1, j] + w[i, j]
              if t < e[i, j]:
                  e[i, j] = t
                  root[i, j] = r
  return e, root
```
- **Time Complexity:** **$\Theta(n^3)$** (reducible to $\Theta(n^2)$ using Knuth's monotonicity optimization: $root[i,j-1] \le root[i,j] \le root[i+1,j]$).
- **Space Complexity:** **$\Theta(n^2)$**.

---

### 4. Step-by-Step Worked Example (From Unit-3 Study Notes)
Given 4 sorted keys with search frequencies ($q_i = 0$):

| Index | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **Keys ($k_i$)** | `10` | `20` | `30` | `40` |
| **Frequency ($f_i$)** | `4` | `2` | `6` | `3` |

*(Using 0-based boundary indexing `c[i, j]` for keys `i+1 .. j` from study notes:)*
- **Length 0 ($j - i = 0$):** `c[0,0] = c[1,1] = c[2,2] = c[3,3] = c[4,4] = 0`.
- **Length 1 ($j - i = 1$):** Single key costs equal their frequencies:
  `c[0,1] = 4`, `c[1,2] = 2`, `c[2,3] = 6`, `c[3,4] = 3`.
- **Length 2 ($j - i = 2$):**
  - `c[0,2]` (`{10, 20}`, $w=4+2=6$): try root `10` ($0+2+6=8$) vs root `20` ($4+0+6=10$) $\implies$ **`c[0,2] = 8`** (root `10`).
  - `c[1,3]` (`{20, 30}`, $w=2+6=8$): root `20` ($0+6+8=14$) vs root `30` ($2+0+8=10$) $\implies$ **`c[1,3] = 10`** (root `30`).
  - `c[2,4]` (`{30, 40}`, $w=6+3=9$): root `30` ($0+3+9=12$) vs root `40` ($6+0+9=15$) $\implies$ **`c[2,4] = 12`** (root `30`).
- **Length 3 & 4:** Continue filling diagonally up to `c[0,4]`, selecting **`30`** (highest frequency `6`) as global root, with left subtree `{10, 20}` (`10` root, `20` right) and right child `40` $\implies$ **Minimum Total Cost = $1(6) + 2(4+3) + 3(2) = 26$**.

### 5. Applications
- **Compiler Symbol Tables:** Fast lookup of frequent language keywords (`if`, `return`, `int`).
- **Static Dictionaries & Auto-Complete:** Searching fixed lexicons ordered by real query frequency.

### 6. Exam Memory Hook
- **OBST minimizes expected search cost** (NOT always minimum tree height!).
- **Why add $+w(i, j)$?** Moving left/right subtrees one level deeper under root $k_r$ adds $+1$ comparison to every node in the range.
- **Complexity:** **$\Theta(n^3)$** standard DP (**$\Theta(n^2)$** space).""",
        "examTip": "Explain why **frequency-weighted OBST differs from a balanced BST**, write the $e[i,j] + w(i,j)$ recurrence clearly, and trace the small 4-key `[10,20,30,40]` example.",
    },
    {
        "id": "daa-14",
        "unitNumber": 4,
        "topics": ["Kruskal's & Prim's MST Algorithms"],
        "coreRelevance": 11,
        "primaryQuestion": "What is a Minimum Spanning Tree (MST)? Write and explain Kruskal's algorithm to find an MST.",
        "sources": [("Winter 2025", "Q.4 (a)")],
        "solution": r"""### 1. Introduction / Definition
For a connected, undirected, weighted graph $G = (V, E)$, a **Spanning Tree** is an acyclic subgraph connecting all $|V|$ vertices using exactly $|V| - 1$ edges. A **Minimum Spanning Tree (MST)** is a spanning tree whose sum of edge weights $\sum_{(u,v) \in T} w(u, v)$ is as small as possible. **Kruskal's Algorithm** is an edge-centric **greedy** algorithm that sorts all edges by ascending weight and adds the lightest edge that **does not create a cycle**.

### 2. Detailed Explanation
1. **Forest Initialization:** Initially treat each vertex $v \in V$ as its own single-vertex tree (`MAKE-SET(v)`), forming $|V|$ disjoint components.
2. **Global Edge Sorting:** Sort all $|E|$ edges in non-decreasing order of weight $w(u, v)$.
3. **Greedy Cycle-Free Selection:** Iterate over sorted edges `(u, v)`. Using **Disjoint-Set (Union-Find)**, check `FIND-SET(u) != FIND-SET(v)`:
   - If $u$ and $v$ belong to **different components**, adding `(u, v)` cannot create a cycle $\to$ add `(u, v)` to MST $A$ and merge their trees via `UNION(u, v)`.
   - If $u$ and $v$ are already in the **same component**, adding `(u, v)` would create a cycle $\to$ **discard it**.
4. **Termination:** Stop once $|V| - 1$ edges have been added (or all edges examined), leaving one single minimum spanning tree.

### 3. Pseudocode & Prim's vs. Kruskal's Comparison

```text
MST-KRUSKAL(G, w):
  A = empty set
  for each vertex v in G.V:
      MAKE-SET(v)
  sort the edges of G.E into non-decreasing order by weight w
  for each edge (u, v) in G.E (in sorted order):
      if FIND-SET(u) != FIND-SET(v):
          A = A union {(u, v)}
          UNION(u, v)
  return A
```

| Feature | Kruskal's Algorithm | Prim's Algorithm |
|---|---|---|
| **Approach** | **Edge-centric** (sorts all edges globally) | **Vertex-centric** (grows tree from root $r$) |
| **Intermediate State** | Disconnected **forest** of trees merging together | Single **connected tree** growing vertex-by-vertex |
| **Key Data Structure** | **Disjoint-Set (Union-Find)** + Edge Sorting | **Min-Priority Queue** |
| **Time Complexity** | **$O(E \log E) = O(E \log V)$** | $O(E \log V)$ (binary heap) / $O(V^2)$ (matrix) |
| **Best Graph Type** | **Sparse graphs** ($E \ll V^2$) | **Dense graphs** ($E \approx V^2$) |

---

### 4. Step-by-Step Worked Example
Consider 5 vertices `{A, B, C, D, E}` with 7 edges:
Sorted edges by weight:
1. `(B-C: 1)`
2. `(A-B: 2)`
3. `(A-C: 3)`
4. `(B-D: 4)`
5. `(C-D: 5)`
6. `(C-E: 6)`
7. `(D-E: 7)`

| Iteration | Candidate Edge | Sets Before Check | Cycle Formed? | Action |
|---|---|---|---|---|
| **1** | `(B, C)` wt 1 | `{A}, {B}, {C}, {D}, {E}` | No | **Add** $\to$ `{A}, {B,C}, {D}, {E}` |
| **2** | `(A, B)` wt 2 | `{A}, {B,C}, {D}, {E}` | No | **Add** $\to$ `{A,B,C}, {D}, {E}` |
| **3** | `(A, C)` wt 3 | `{A,B,C}, {D}, {E}` | **Yes!** (`A, C` in same set) | **Reject** |
| **4** | `(B, D)` wt 4 | `{A,B,C}, {D}, {E}` | No | **Add** $\to$ `{A,B,C,D}, {E}` |
| **5** | `(C, D)` wt 5 | `{A,B,C,D}, {E}` | **Yes!** | **Reject** |
| **6** | `(C, E)` wt 6 | `{A,B,C,D}, {E}` | No | **Add** $\to$ `{A,B,C,D,E}` (4 edges = $|V|-1$, Stop!) |

- **MST Edges:** `(B,C), (A,B), (B,D), (C,E)` | **Total MST Cost:** $1 + 2 + 4 + 6 = \mathbf{13}$.

### 5. Applications & Complexity Notes
- **Time Analysis:** Sorting takes $O(E \log E)$; Union-Find with *path compression* and *union by rank* takes $O((V + E)\alpha(V)) \approx O(E)$. Overall: **$O(E \log V)$** (since $E \le V^2 \implies \log E = O(\log V)$).
- **Real-World Applications (Study Notes):** Laying least-cost fiber-optic telecom cables, electrical grids, water/road networks connecting towns, and image segmentation.

### 6. Exam Memory Hook
- **Rule:** Sort edges ascending $\to$ add cheapest edge iff **`FIND-SET(u) != FIND-SET(v)`**.
- **Cycle Detector:** Disjoint-Set **Union-Find** (`MAKE-SET`, `FIND-SET`, `UNION`).
- **Complexity:** **$O(E \log V)$**—ideal for **sparse graphs**.
- Always verify final MST has **$|V| - 1$ edges**.""",
        "examTip": "Emphasize **Disjoint-Set (Union-Find)** for $O(\\alpha(V))$ cycle checks, trace sorted edges showing at least one rejected cycle edge, and compare Kruskal vs Prim.",
    },
    {
        "id": "daa-15",
        "unitNumber": 4,
        "topics": ["Bellman-Ford & Dijkstra's Shortest Paths"],
        "coreRelevance": 11,
        "primaryQuestion": "Write and explain Dijkstra's Single-Source Shortest Path algorithm.",
        "sources": [("Winter 2025", "Q.3 (b)")],
        "solution": r"""### 1. Introduction / Definition
**Dijkstra's Algorithm** (Edsger Dijkstra, 1959) is a **greedy** algorithm that solves the **Single-Source Shortest Path (SSSP)** problem on a weighted directed or undirected graph $G = (V, E)$ with **non-negative edge weights** ($w(u, v) \ge 0$). Given a source vertex $s$, it computes the exact minimum path distance $d[v]$ and shortest-path parent $\pi[v]$ from $s$ to every reachable vertex $v \in V$.

### 2. Detailed Explanation
1. **Initialization:** Set tentative distance `dist[s] = 0` for the source and `dist[v] = INF` (plus `v.pi = NIL`) for all other vertices. Maintain a set $S$ of finalized vertices and a **Min-Priority Queue $Q$** containing unvisited vertices keyed by `dist`.
2. **Greedy Selection:** At each step, `EXTRACT-MIN(Q)` selects the unvisited vertex $u$ with the smallest known tentative distance `dist[u]` and locks it into $S$. Because all edge weights are non-negative, no future path through other unvisited vertices can shorten `dist[u]`.
3. **Edge Relaxation (`RELAX`):** For every outgoing neighbor $v$ of $u$, test whether routing through $u$ gives a shorter path:
   $$\text{if } dist[v] > dist[u] + w(u, v) \implies dist[v] = dist[u] + w(u, v),\; \pi[v] = u$$
4. **Why Non-Negative Weights Are Mandatory:** If a negative-weight edge exists downstream after a vertex $u$ is finalized into $S$, a longer-looking path could suddenly become cheaper later—breaking Dijkstra's greedy assumption.

### 3. Algorithm Pseudocode & Complexity Table

```text
INITIALIZE-SINGLE-SOURCE(G, s):
  for each vertex v in G.V:
      v.d = INF
      v.pi = NIL
  s.d = 0

RELAX(u, v, w):
  if v.d > u.d + w(u, v):
      v.d = u.d + w(u, v)
      v.pi = u

DIJKSTRA(G, w, s):
  INITIALIZE-SINGLE-SOURCE(G, s)
  S = empty
  Q = G.V                         // Min-heap keyed by v.d
  while Q is not empty:
      u = EXTRACT-MIN(Q)
      S = S union {u}
      for each v in G.Adj[u]:
          RELAX(u, v, w)          // performs DECREASE-KEY in Q
```

| Implementation | Time Complexity | Negative Weights? |
|---|---|---|
| **Adjacency Matrix + Linear Scan** | $O(V^2)$ | No ($w \ge 0$ required) |
| **Adjacency List + Binary Min-Heap** | **$O((V + E) \log V) = O(E \log V)$** | No ($w \ge 0$ required) |
| **Fibonacci Heap** | $O(E + V \log V)$ | No |

---

### 4. Step-by-Step Worked Example
Directed weighted graph with source **`A`**, edges: `A->B(4), A->C(2), B->C(1), C->B(1), B->D(5), C->D(8), C->E(10), D->E(2)`.

| Step | Finalized $u$ | `dist[A]` | `dist[B]` | `dist[C]` | `dist[D]` | `dist[E]` | Relaxations Performed |
|---|---|---|---|---|---|---|---|
| **Init** | — | **0** | $\infty$ | $\infty$ | $\infty$ | $\infty$ | — |
| **1** | **`A` (`0`)** | 0 | **4** (`A`) | **2** (`A`) | $\infty$ | $\infty$ | `B: 0+4=4`, `C: 0+2=2` |
| **2** | **`C` (`2`)** | 0 | **3** (`C`) | 2 | **10** (`C`) | **12** (`C`) | `B: min(4, 2+1)=3`, `D=10`, `E=12` |
| **3** | **`B` (`3`)** | 0 | 3 | 2 | **8** (`B`) | 12 | `D: min(10, 3+5)=8` |
| **4** | **`D` (`8`)** | 0 | 3 | 2 | 8 | **10** (`D`) | `E: min(12, 8+2)=10` |
| **5** | **`E` (`10`)** | 0 | 3 | 2 | 8 | 10 | Done! |

- **Shortest Distances from `A`:** `A=0, C=2, B=3 (A->C->B), D=8 (A->C->B->D), E=10 (A->C->B->D->E)`.

### 5. Applications & Limitations
- **Applications:** GPS/Google Maps navigation, OSPF internet packet routing, airline flight scheduling, and network latency optimization.
- **Limitation:** Fails on negative-weight edges (use **Bellman-Ford** instead).

### 6. Exam Memory Hook
- **Greedy SSSP** using **Min-Heap (`EXTRACT-MIN`)** + **`RELAX(u, v, w)`**.
- **Strict Constraint:** Requires **non-negative edge weights ($w \ge 0$)**.
- **Complexity:** **$O(E \log V)$** (Min-Heap + Adj. List) or **$O(V^2)$** (Adj. Matrix).""",
        "examTip": "Include `INITIALIZE-SINGLE-SOURCE`, `RELAX`, `DIJKSTRA` pseudocode, trace a 5-vertex distance table, and explain why negative weights break Dijkstra.",
    },
    {
        "id": "daa-16",
        "unitNumber": 4,
        "topics": ["Bellman-Ford & Dijkstra's Shortest Paths"],
        "coreRelevance": 10,
        "primaryQuestion": "Write and explain the Bellman-Ford algorithm for single-source shortest paths.",
        "sources": [("Winter 2025", "Q.3 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
The **Bellman-Ford Algorithm** solves the **Single-Source Shortest Path (SSSP)** problem on general weighted directed graphs where **edge weights may be negative**. Unlike Dijkstra's greedy algorithm, Bellman-Ford uses Dynamic Programming-style repeated relaxation across all edges $|V|-1$ times and **detects reachable negative-weight cycles** (returning `FALSE` if shortest paths are undefined).

### 2. Detailed Explanation
1. **Overestimate & Iteratively Relax:** Initialize `dist[s] = 0` and all other `dist[v] = INF`. Repeatedly relax every edge $(u, v) \in E$ to tighten upper-bound distance estimates toward true shortest paths.
2. **Why Exactly $|V| - 1$ Passes?**
   - Any shortest simple path in a graph of $|V|$ vertices contains **at most $|V| - 1$ edges**.
   - After pass $k$, every shortest path of length $\le k$ edges is guaranteed to have converged; hence $|V| - 1$ passes converge all shortest paths when no negative cycles exist.
3. **Negative-Weight Cycle Detection ($|V|$-th Check):**
   - Run one extra scan over all edges $(u, v) \in E$. If `v.d > u.d + w(u, v)` is *still* true for any edge, a reachable **negative-weight cycle** exists (since looping around it drops cost infinitely), so return `FALSE`.

### 3. Algorithm Pseudocode & Complexity Table

```text
BELLMAN-FORD(G, w, s):
  // Step 1: Initialization
  for each vertex v in G.V:
      v.d = INF;  v.pi = NIL
  s.d = 0

  // Step 2: Relax all edges |V| - 1 times
  for i = 1 to |G.V| - 1:
      for each edge (u, v) in G.E:
          if v.d > u.d + w(u, v):
              v.d = u.d + w(u, v)
              v.pi = u

  // Step 3: Negative-weight cycle check (|V|-th pass)
  for each edge (u, v) in G.E:
      if v.d > u.d + w(u, v):
          return FALSE           // Negative-weight cycle detected!
  return TRUE
```

| Metric | Complexity | Reason |
|---|---|---|
| **Initialization** | $O(V)$ | Sets `d` and `pi` for $|V|$ vertices |
| **Main Relaxation Loop** | **$O(V \cdot E)$** | $|V|-1$ iterations $\times$ $|E|$ edges |
| **Negative Cycle Check** | $O(E)$ | One final scan over $|E|$ edges |
| **Overall Time / Space** | **Time: $O(V \cdot E)$**, **Space: $O(V)$** | Slower than Dijkstra ($O(E \log V)$), handles negative edges |

---

### 4. Step-by-Step Worked Example (From Unit-4 Study Notes)
Directed graph with 5 vertices `{A, B, C, D, E}` (source `A`) and edges:
`A->B(4), A->C(2), B->C(3), C->B(1), B->D(2), B->E(3), C->D(4), C->E(5), E->D(-5)`.

| Iteration | `dist[A]` | `dist[B]` | `dist[C]` | `dist[D]` | `dist[E]` | Key Relaxations |
|---|---|---|---|---|---|---|
| **Init** | **0** | $\infty$ | $\infty$ | $\infty$ | $\infty$ | Source `A = 0` |
| **Pass 1** | 0 | **3** | **2** | **2** | **7** | `A->B(4), A->C(2), C->B(2+1=3), C->D(6), B->D(5), B->E(6), E->D(2)` |
| **Pass 2** | 0 | 3 | 2 | **1** | **6** | `B->E` improves `E` to `3+3=6`; **`E->D` relaxes `D` to `6 + (-5) = 1`!** |
| **Pass 3** | 0 | 3 | 2 | 1 | 6 | No distances change |
| **Pass 4** | 0 | 3 | 2 | 1 | 6 | No distances change |
| **Pass 5 (Cycle Check)** | 0 | 3 | 2 | 1 | 6 | No edge satisfies `v.d > u.d + w` $\implies$ **No negative cycle (`TRUE`)**! |

### 5. Real-World Applications (From Study Notes)
- **Distance-Vector Network Routing Protocols:** Used in **RIP (Routing Information Protocol)**.
- **Financial Arbitrage Detection:** Modeling currency exchange log-rates as edge weights to detect profitable negative-cost currency loops.
- **GIS / Map Routing with Incentives:** Finding optimal routes where certain segments carry tolls (positive) or energy-recovery/rebate credits (negative).

### 6. Exam Memory Hook
- **3 Phases:** Init ($O(V)$) $\to$ Relax all edges **$|V|-1$ times** ($O(VE)$) $\to$ **Check $|V|$-th pass** for negative cycles ($O(E)$).
- **Dijkstra vs Bellman-Ford:** Dijkstra = $O(E \log V)$ ($w \ge 0$ only); Bellman-Ford = **$O(VE)$** (handles negative edges + detects negative cycles).
- Remember the **RIP routing** and **currency arbitrage** applications.""",
        "examTip": "Explain both **why $|V|-1$ passes suffice** and **how the $|V|$-th pass detects negative-weight cycles**, plus trace the 5-node negative-edge table (`E->D(-5)`).",
    },
    {
        "id": "daa-17",
        "unitNumber": 4,
        "topics": ["Fractional vs. 0/1 Knapsack"],
        "coreRelevance": 11,
        "primaryQuestion": "Explain the 0/1 Knapsack Problem and show how the greedy method fails to produce an optimal solution in some cases.",
        "sources": [("Summer 2026", "Q.4 (b)")],
        "solution": r"""### 1. Introduction / Definition
Given $n$ items—where each item $i$ has weight $w_i > 0$ and value (profit) $v_i > 0$—and a knapsack with maximum weight capacity $W$, the **0/1 Knapsack Problem** asks us to select a subset of items maximizing total profit $\sum v_i x_i$ subject to $\sum w_i x_i \le W$, where **$x_i \in \{0, 1\}$** (each item is either taken completely `1` or left behind `0`; no fractions allowed).

### 2. Detailed Explanation
1. **0/1 Knapsack vs. Fractional Knapsack:**
   - In **Fractional Knapsack** ($0 \le x_i \le 1$), sorting items by descending value-to-weight ratio ($v_i / w_i$) greedily fills the bag to 100% capacity and **always** produces the optimal profit.
   - In **0/1 Knapsack**, items are indivisible (like laptops, cameras, or servers).
2. **Why Greedy Fails for 0/1 Knapsack:**
   - A greedy strategy picking by **highest value**, **lowest weight**, or **highest value/weight ratio ($v_i / w_i$)** makes irrevocable local choices that can leave **wasted slack capacity** in the bag—blocking a heavier pair of items whose combined value is higher!
   - Therefore, 0/1 Knapsack lacks the greedy-choice property and must be solved optimally using **Dynamic Programming** or **Branch & Bound**.
3. **Optimal Dynamic Programming Formulation:**
   Define $K[i, w]$ as maximum profit using first $i$ items within capacity $w$:
   $$K[i, w] = \begin{cases} 0 & \text{if } i = 0 \text{ or } w = 0 \\ K[i-1, w] & \text{if } w_i > w \\ \max\big(v_i + K[i-1, w - w_i],\; K[i-1, w]\big) & \text{if } w_i \le w \end{cases}$$

### 3. Counterexample Table & 0/1 vs. Fractional Comparison

#### Classic Counterexample: Capacity $W = 50$
| Item | Weight ($w_i$) | Value ($v_i$) | Value/Weight Ratio ($v_i / w_i$) |
|---|---|---|---|
| **Item 1** | `10` | `60` | **`6.0` (Highest Ratio)** |
| **Item 2** | `20` | `100` | `5.0` |
| **Item 3** | `30` | `120` | `4.0` |

| Greedy Strategy Tried | Items Picked (No Fractions Allowed) | Weight Used | Profit Achieved | Optimal? |
|---|---|---|---|---|
| **Greedy by Ratio ($v_i/w_i$)** | Item 1 (`10`) + Item 2 (`20`) | `30 / 50` (20 wasted!) | `60 + 100 = 160` | **NO!** |
| **Greedy by Max Value ($v_i$)** | Item 3 (`30`) + Item 1 (`10`) | `40 / 50` (10 wasted!) | `120 + 60 = 180` | **NO!** |
| **Greedy by Min Weight ($w_i$)** | Item 1 (`10`) + Item 2 (`20`) | `30 / 50` (20 wasted!) | `60 + 100 = 160` | **NO!** |
| **Optimal (DP / B&B)** | **Item 2 (`20`) + Item 3 (`30`)** | **`50 / 50` (Full!)** | **`100 + 120 = 220`** | **YES!** |

*(Notice: Study-notes example `W = 7 kg: Laptop(3,60), Headphones(2,100), Camera(4,120)` exhibits the exact same failure—ratio greedy picks `Headphones(50) + Laptop(20) = 160`, whereas optimal `Headphones(2) + Camera(4) = 220`!)*

### 4. Optimal DP Algorithm & Trace Sketch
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
- **DP Complexity:** **$O(n \cdot W)$** pseudo-polynomial time and space (vs. $O(n \log n)$ for Fractional Knapsack).

### 5. Applications
- **Capital Budgeting & Project Selection:** Choosing whole R&D projects under a fixed annual budget.
- **Cargo & Cloud VM Packing:** Selecting whole containers/VMs to maximize revenue within server RAM/weight limits.

### 6. Exam Memory Hook
- **Fractional Knapsack** ($0 \le x_i \le 1$) $\to$ Greedy by $v_i/w_i$ works in $O(n \log n)$.
- **0/1 Knapsack** ($x_i \in \{0, 1\}$) $\to$ **Greedy FAILS** because whole items leave wasted slack space!
- **Counterexample ($W=50$):** `(10,60), (20,100), (30,120)` $\to$ Greedy gets `160` or `180`, **Optimal gets `220`** (`Item 2 + Item 3`).
- Solve optimally with DP in **$O(nW)$** time.""",
        "examTip": "Prove greedy fails across ALL THREE greedy criteria (**Ratio, Value, Weight**) using the 3-item `W=50` counterexample (`160` vs `180` vs **optimal `220`**) and include the DP recurrence.",
    },
    {
        "id": "daa-18",
        "unitNumber": 4,
        "topics": ["Job Sequencing with Deadlines"],
        "coreRelevance": 9,
        "primaryQuestion": "Describe the Job Sequencing with Deadlines problem and explain the greedy solution approach.",
        "sources": [("Summer 2026", "Q.4 OR (a)")],
        "solution": r"""### 1. Introduction / Definition
**Job Sequencing with Deadlines** is a classic greedy optimization problem on a single non-preemptive processor. Given $n$ jobs where each job $J_i$ requires **1 unit of execution time**, has an integer deadline $d_i \ge 1$, and earns a profit $p_i > 0$ **only if completed on or before its deadline $d_i$**, the objective is to find an optimal feasible subset and schedule maximizing **total earned profit**.

### 2. Detailed Explanation (From Unit-4 Study Notes)
1. **Assumptions:**
   - Only **one processor** is available.
   - Each job takes exactly **1 unit of time** and is **non-preemptive**.
   - Profit $p_i$ is earned iff $J_i$ finishes by slot $t \le d_i$.
2. **Feasible vs. Optimal Solution:** Any subset of jobs that can all finish within their respective deadlines is *feasible*; the feasible subset yielding maximum total profit is *optimal*.
3. **Three Greedy Steps to Solve:**
   - **Step 1:** Sort all jobs in **decreasing order of profit** ($p_1 \ge p_2 \ge \dots \ge p_n$).
   - **Step 2:** Find the **maximum deadline** $d_{\max} = \max(d_i)$ and create a Gantt chart of empty unit time slots `[0..1], [1..2], ..., [d_max-1 .. d_max]`.
   - **Step 3:** Pick sorted jobs one-by-one and place each job $J_i$ into the **latest empty slot before its deadline** (as far right from `0` as possible at or before $d_i$). *Why latest slot?* Leaving earlier slots free allows subsequent tight-deadline jobs to still fit! If all slots $1 \dots d_i$ are occupied, skip $J_i$.

### 3. Algorithm Pseudocode & Complexity

```text
JOB-SEQUENCING(jobs, n):
  sort jobs in descending order of profit p_i
  max_d = max(d_i for all jobs)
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
- **Time Complexity:** Sorting takes $O(n \log n)$ + nested slot search takes **$O(n^2)$** $\implies$ **$O(n^2)$ overall** (can be optimized to **$O(n \log n)$** using Disjoint-Set Union-Find to locate the latest free slot).
- **Space Complexity:** $O(d_{\max})$.

---

### 4. Step-by-Step Worked Example (From Study Material)
Given 6 jobs:

| Jobs | $J_1$ | $J_2$ | $J_3$ | $J_4$ | $J_5$ | $J_6$ |
|---|---|---|---|---|---|---|
| **Deadline ($d_i$)** | `5` | `3` | `3` | `2` | `4` | `2` |
| **Profit ($p_i$)** | `200` | `180` | `190` | `300` | `120` | `100` |

1. **Sort Descending by Profit:** `J4(300, d=2), J1(200, d=5), J3(190, d=3), J2(180, d=3), J5(120, d=4), J6(100, d=2)`.
2. **Create Gantt Chart:** $d_{\max} = 5 \implies$ 5 empty slots `[0-1], [1-2], [2-3], [3-4], [4-5]`.
3. **Assign Latest Free Slots:**
   - **$J_4$ ($d=2$):** Place in slot `[1-2]`. (`[ _, J4, _, _, _ ]`)
   - **$J_1$ ($d=5$):** Place in slot `[4-5]`. (`[ _, J4, _, _, J1 ]`)
   - **$J_3$ ($d=3$):** Place in slot `[2-3]`. (`[ _, J4, J3, _, J1 ]`)
   - **$J_2$ ($d=3$):** Slot `[2-3]` & `[1-2]` full $\to$ place in `[0-1]`. (`[ J2, J4, J3, _, J1 ]`)
   - **$J_5$ ($d=4$):** Place in slot `[3-4]`. (`[ J2, J4, J3, J5, J1 ]`)
   - **$J_6$ ($d=2$):** Slots `[1-2]` & `[0-1]` both occupied $\to$ **cannot schedule $J_6$**.

```text
Final Gantt Chart:
  0       1       2       3       4       5
  +-------+-------+-------+-------+-------+
  |  J2   |  J4   |  J3   |  J5   |  J1   |
  +-------+-------+-------+-------+-------+
```
- **Optimal Schedule:** **`J2 → J4 → J3 → J5 → J1`**
- **Maximum Earned Profit:** $180 + 300 + 190 + 120 + 200 = \mathbf{990\text{ units}}$.

### 5. Applications
- **CPU / Batch Job Scheduling:** Maximizing SLA value on single-core batch workers.
- **Manufacturing & Freelance Task Selection:** Prioritizing high-revenue orders with hard delivery deadlines.

### 6. Exam Memory Hook
- **Rule:** Sort by **descending profit**, create Gantt chart up to **$d_{\max}$**, place each job at the **latest empty slot $\le d_i$**.
- **Complexity:** **$O(n^2)$** standard ($O(n \log n)$ with Union-Find).
- **Study Notes Check:** `J1..J6` gives schedule **`J2, J4, J3, J5, J1`** with profit **`990`**. """,
        "examTip": "Draw the Gantt chart `[0..5]` step-by-step for `J1..J6` showing why placing in the **latest free slot** makes `J2, J4, J3, J5, J1` fit together for `990` profit.",
    },
    {
        "id": "daa-19",
        "unitNumber": 2,
        "topics": ["Hiring Problem & Randomized Algorithms"],
        "coreRelevance": 9,
        "primaryQuestion": "What is the Hiring Problem? Explain its analysis using a Probabilistic approach.",
        "sources": [("Summer 2026", "Q.2 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
The **Hiring Problem** (CLRS) is a classic problem demonstrating **Probabilistic Analysis** and **Randomized Algorithms**. Imagine interviewing $n$ secretary candidates one per day in sequential order: interviewing costs a small fee $c_i$, while hiring a better-qualified candidate (and firing the previous assistant) incurs a large hiring fee $c_h$ ($c_h \gg c_i$). The objective is to analyze the **expected hiring cost** when candidates arrive in random order (or are randomly permuted upfront).

### 2. Detailed Explanation
1. **Strategy (`HIRE-ASSISTANT`):** Interview candidate $i = 1 \dots n$; if candidate $i$ is strictly better than the best candidate seen so far, hire $i$ (paying $c_h$).
2. **Total Cost Model:** Since all $n$ candidates are always interviewed, interviewing cost is fixed at $n \cdot c_i$. If $m$ candidates are hired, total cost is $O(n c_i + m c_h)$, so we focus on $m$ (the number of hires).
3. **Worst Case vs. Typical Input:**
   - *Worst Case:* Candidates arrive in strictly increasing quality `[1, 2, 3, ..., n]`. Every candidate is hired ($m = n$), yielding hiring cost **$O(n c_h)$**.
   - *Random Input Order:* In reality (or by running `RANDOMIZE-IN-PLACE` before interviewing), all $n!$ permutations of candidate quality are **equally likely**—avoiding worst-case bias.
4. **Role of Indicator Random Variables ($I\{A\}$):**
   - An indicator random variable converts probability directly into expectation:
     $$I\{A\} = \begin{cases} 1 & \text{if event } A \text{ occurs} \\ 0 & \text{if event } A \text{ does not occur} \end{cases}, \qquad E[I\{A\}] = \Pr\{A\}$$
   - Defining $X_i = I\{\text{candidate } i \text{ is hired}\}$ lets us compute $E[X] = \sum_{i=1}^n E[X_i]$ effortlessly via **Linearity of Expectation** even though $X_i$'s are interdependent.

### 3. Pseudocode & Probabilistic Derivation

```text
HIRE-ASSISTANT(n):
  best = 0                     // least-qualified dummy candidate
  for i = 1 to n:
      interview candidate i
      if candidate i is better than candidate best:
          best = i
          hire candidate i
```

#### Step-by-Step Mathematical Analysis
Let $X$ be the total number of candidates hired, and define indicator variable $X_i = 1$ if candidate $i$ is hired, else $0$:
$$X = \sum_{i=1}^{n} X_i$$
Under a uniformly random arrival order, among the first $i$ candidates interviewed ($1 \dots i$), each candidate is **equally likely** to be the most qualified so far. Candidate $i$ is hired **iff** candidate $i$ is the best among the first $i$:
$$\Pr\{\text{candidate } i \text{ is hired}\} = \frac{1}{i} \implies E[X_i] = \frac{1}{i}$$

By **Linearity of Expectation**:
$$E[X] = E\left[\sum_{i=1}^{n} X_i\right] = \sum_{i=1}^{n} E[X_i] = \sum_{i=1}^{n} \frac{1}{i} = H_n = \ln n + \gamma + O(1)$$
*(where $H_n$ is the $n$-th Harmonic number and $\gamma \approx 0.577$ is Euler's constant.)*

- **Expected Number of Hires:** **$O(\ln n) = O(\log n)$**.
- **Expected Hiring Cost:** **$O(c_h \ln n)$** (exponentially smaller than the $O(c_h n)$ worst case!).

### 4. Concrete Numerical Example (From Unit-2 Study Notes)
Suppose $n = 5$ candidates arrive with quality scores `[3, 1, 4, 2, 5]`:
- Candidate 1 (`3`): Better than dummy `0` $\to$ **Hire #1** (`best = 3`).
- Candidate 2 (`1`): $1 < 3$ $\to$ Skip.
- Candidate 3 (`4`): $4 > 3$ $\to$ **Hire #2** (`best = 4`).
- Candidate 4 (`2`): $2 < 4$ $\to$ Skip.
- Candidate 5 (`5`): $5 > 4$ $\to$ **Hire #3** (`best = 5`).
- Total hires $= 3$. When $n = 100$ in random order, expected hires $\approx \ln(100) + 0.577 \approx \mathbf{5.2}$ hires instead of $100$!

### 5. Randomized Algorithms Connection & Applications
- **Randomized `HIRE-ASSISTANT`:** Permuting the input array randomly upfront turns a probabilistic assumption on inputs into a **Las Vegas Randomized Algorithm** guaranteeing $O(c_h \ln n)$ expected hiring cost for *every* input.
- **Applications:** Online secretary/auction selection, Randomized QuickSort ($O(n \log n)$ expected), Hashing ($O(1)$ expected), and Skip Lists.

### 6. Exam Memory Hook
- **Worst Case:** Strictly increasing order $\implies n$ hires $\implies O(c_h n)$.
- **Probabilistic Key:** Indicator Random Variable $X_i \implies E[X_i] = \Pr(\text{hire } i) = \frac{1}{i}$.
- **Harmonic Sum:** $E[X] = \sum_{i=1}^n \frac{1}{i} = \ln n + O(1) \implies$ Expected Hiring Cost = **$O(c_h \ln n)$**.""",
        "examTip": "Define Indicator Random Variables $X_i$, prove $E[X_i] = 1/i$, apply Linearity of Expectation to derive the Harmonic sum $\\ln n$, and contrast $O(c_h n)$ worst case vs $O(c_h \\ln n)$ expected cost.",
    },
    {
        "id": "daa-20",
        "unitNumber": 5,
        "topics": ["BFS vs. DFS Graph Traversals"],
        "coreRelevance": 10,
        "primaryQuestion": "What is Backtracking? Write the differences between Breadth-First Search (BFS) and Depth-First Search (DFS).",
        "sources": [("Summer 2026", "Q.5 (a)")],
        "solution": r"""### 1. Introduction / Definition
**Backtracking** is a systematic **Depth-First Search (DFS)**-based algorithm design technique that searches a **State Space Tree** for solutions to decision and constraint-satisfaction problems. It constructs partial candidate solutions step-by-step and immediately discards (*prunes*) any branch that violates problem constraints, backtracking to explore alternative valid choices.

### 2. Detailed Explanation
1. **State Space Tree & Feasibility Pruning:**
   - Every decision level branches into candidate choices. Unlike naive brute force (which generates all $k^n$ terminal leaves before testing), backtracking evaluates a **feasibility function** at each intermediate node—halving or dramatically shrinking the search tree.
   - Example: Coloring 3 cylinders with `{Blue, Orange, Yellow}` has $3! = 6$ brute-force permutations, whereas backtracking prunes invalid partial assignments instantly.
2. **How BFS Explores Graphs / Trees:**
   - **Breadth-First Search (BFS)** explores level-by-level starting from a source root $s$: visits all distance-1 neighbors first, then distance-2 vertices, using a **FIFO Queue**.
3. **How DFS Explores Graphs / Trees:**
   - **Depth-First Search (DFS)** plunges as deep as possible down a single branch before unwinding to try unvisited sibling edges, using a **LIFO Stack** (or recursion).
4. **Why Backtracking Uses DFS (While Branch & Bound Often Uses BFS/LC):**
   - Backtracking keeps only the current active path from root to node in memory ($O(h)$ stack space) and quickly reaches valid complete leaf solutions, whereas BFS stores an entire frontier level ($O(V)$ memory) and is used in Branch-and-Bound optimization (e.g., shortest route `R -> B -> D -> G` in Unit-5 notes).

### 3. Visual Comparison & BFS vs. DFS Table

```text
      Graph:  A -- B -- D          BFS Order (Queue): A -> B -> C -> D -> E
              |    |               (Level 0: A | Level 1: B, C | Level 2: D, E)
              C -- E
                                   DFS Order (Stack): A -> B -> D -> E -> C
                                   (Plunges deep down A -> B -> D before backtracking)
```

| Parameter | Breadth-First Search (BFS) | Depth-First Search (DFS) |
|---|---|---|
| **Traversal Strategy** | Level-by-level (wide exploration first) | Depth-first (deep branch before backtracking) |
| **Data Structure Used** | **Queue (FIFO)** | **Stack (LIFO)** / Recursion |
| **Time Complexity** | **$O(V + E)$** (Adjacency List) | **$O(V + E)$** (Adjacency List) |
| **Memory Space** | Higher: $O(V)$ (stores wide frontier) | Lower: $O(h)$ where $h$ is max recursion depth |
| **Shortest Path (Unweighted)** | **Guaranteed** minimum-edge path | Not guaranteed |
| **Edge Classification (Directed)** | Tree edges & Cross edges | Tree, Back, Forward & Cross edges |
| **Optimality / Goal Type** | Finds goal closest to root (used in **Branch & Bound**) | Ideal for exhaustive constraint search (**Backtracking**) |
| **Applications** | Shortest unweighted paths, peer-to-peer crawling, 8-Puzzle | **N-Queens, M-Coloring, Hamiltonian cycle**, topological sort, cycle detection |

### 4. Step-by-Step Trace Example (From Unit-5 Notes: `R` to `G`)
- **BFS Traversal:** Level 0: `R` $\to$ Level 1: `R->A, R->B, R->C` $\to$ Level 2: `R->A->D, R->B->D, R->B->G, R->C->G` $\to$ finds `R->B->G` (2 hops) or lowest-cost `R->B->D->G (3+2+1=6)` via Branch & Bound.
- **DFS / Backtracking:** Explores `R -> A -> D -> G` completely down to leaf `G` before backing up to inspect `R -> B`.

### 5. Advantages & Limitations
- **BFS Pros/Cons:** *Pro:* Finds shortest unweighted path and avoids getting trapped in infinite branches; *Con:* High memory consumption on wide trees.
- **DFS Pros/Cons:** *Pro:* Low memory footprint ($O(h)$) and natural recursion for Backtracking; *Con:* May explore deep fruitless paths before finding shallow solutions.

### 6. Exam Memory Hook
- **Backtracking = DFS + State Space Tree + Feasibility Function** (for decision problems: N-Queens, M-Coloring, Hamiltonian).
- **BFS = Queue (FIFO)**, level-by-level, guarantees shortest unweighted path, $O(V+E)$.
- **DFS = Stack (LIFO) / Recursion**, depth-first, low $O(h)$ memory, $O(V+E)$.""",
        "examTip": "Define Backtracking cleanly via **State Space Tree + Feasibility Pruning**, and include a 7+ row comparison table contrasting **BFS (Queue, level-order, shortest path)** vs **DFS (Stack/recursion, backtracking)**.",
    },
    {
        "id": "daa-21",
        "unitNumber": 5,
        "topics": ["8-Puzzle & 0/1 Knapsack (Branch & Bound)"],
        "coreRelevance": 9,
        "primaryQuestion": "Explain the 8-Puzzle problem using the Branch-and-Bound approach.",
        "sources": [("Winter 2025", "Q.5 OR (a)")],
        "solution": r"""### 1. Introduction / Definition
**Branch and Bound (B&B)** is an optimization search technique that systematically generates candidate states (**Branching**) over a State Space Tree while computing an estimated **cost / lower-bound function $\hat{c}(x)$** for every live node (**Bounding**). Unlike blind BFS or DFS, **Least-Cost (LC) Branch and Bound** always expands the live node with the lowest estimated total cost first and prunes suboptimal branches. In the **8-Puzzle**, tiles `1–8` on a $3 \times 3$ grid must reach a target goal layout in the **minimum number of blank-tile slides**.

### 2. Detailed Explanation
1. **Problem Representation:** A $3 \times 3$ board contains tiles `1..8` and one blank `_`. Valid moves slide the blank `Up`, `Down`, `Left`, or `Right` (up to 4 children per node, skipping immediate parent reversal).
2. **Why Blind Search Fails:** Blind DFS may wander infinitely through cycles; blind FIFO BFS expands exponentially ($O(4^d)$ nodes) without prioritizing promising boards.
3. **Least-Cost Cost Function $\hat{c}(x)$:**
   $$\hat{c}(x) = f(x) + g(x)$$
   - **$f(x)$:** Actual number of moves (tree depth) taken from the initial board to node $x$.
   - **$g(x)$:** Heuristic lower bound on remaining moves to reach Goal—most commonly **count of misplaced non-blank tiles** (or Manhattan distance). Since every misplaced tile takes at least 1 slide, $g(x)$ never overestimates!
4. **LC Search Algorithm Flow:**
   - Start with root initial state $x_0$ in a **Min-Heap (Live Nodes)** ordered by $\hat{c}(x)$.
   - Repeatedly extract the **E-node** (minimum $\hat{c}(x)$). If $g(x) = 0$ (Goal reached!), stop and output the path.
   - Otherwise branch all valid tile moves, compute $\hat{c}(\text{child}) = f(\text{child}) + g(\text{child})$, and insert into the Min-Heap.

### 3. Visual State Space Tree & Cost Calculation

```text
Initial Board (f=0, g=4 misplaced: 2,3,6,5? Let's trace exact tiles!)
Goal:    [1 2 3]
         [4 5 6]
         [7 8 _]

Level 0 (Root):  [1 2 3]    f=0, misplaced(5,6,_)=2 (tiles 5 & 6 wrong? 5,6 -> g=2)
                 [4 _ 5]    c_hat(0) = 0 + 2 = 2
                 [7 8 6]
                    |  Branch Blank (_): Up / Down / Left / Right
       +------------+------------+------------+
       v                         v            v
  Move Left:                Move Right:   Move Down:
  [1 2 3]                   [1 2 3]       [1 2 3]
  [_ 4 5]                   [4 5 _]       [4 8 5]
  [7 8 6]                   [7 8 6]       [7 _ 6]
  f=1, g=3 (4,5,6 wrong)    f=1, g=1 (6!) f=1, g=3 (8,5,6 wrong)
  c_hat = 1+3 = 4           c_hat = 1+1=2! c_hat = 1+3 = 4
                                 |
                         (Expand min c_hat = 2!)
                                 v
                           Move Down -> [1 2 3 / 4 5 6 / 7 8 _]
                           f=2, g=0 -> c_hat = 2  ==> GOAL REACHED!
```

| Search Method | Node Selection Rule | Memory / Speed | Guarantees Minimum Moves? |
|---|---|---|---|
| **FIFO B&B (BFS)** | Queue (level-by-level) | Slow; explores all depth-$d$ nodes | Yes (unweighted moves) |
| **LIFO B&B (DFS)** | Stack (depth-first) | Can loop or find non-optimal path | No without depth bound |
| **LC Branch & Bound** | **Min-Heap on $\hat{c}(x) = f(x) + g(x)$** | Fast; expands only lowest-cost nodes | **Yes** (when $g(x)$ is admissible) |

### 4. Step-by-Step Working Trace (From Diagram Above)
1. **Root ($f=0$):** Tiles `5` and `6` are out of place ($g = 2$) $\implies \hat{c} = 2$.
2. **Level 1 Branching:** Moving blank `Left` increases misplaced tiles to `3` ($\hat{c}=4$); moving `Down` gives $\hat{c}=4$; moving **`Right`** puts `5` into place leaving only `6` misplaced ($g=1 \implies \hat{c} = 1 + 1 = \mathbf{2}$).
3. **Select E-Node:** Min-heap extracts `Move Right` ($\hat{c} = 2$ beats $4$).
4. **Level 2 Branching:** Moving blank **`Down`** places `6` into position $\implies g = 0$ (all 8 tiles match Goal!) in **2 optimal moves**—while `Left` and `Down` subtrees at $\hat{c} = 4$ are completely pruned!

### 5. Limitations & Applications
- **Limitations of Branch-and-Bound:** In worst-case inputs, state-space size still grows exponentially ($O(b^d)$), and storing large open-node heaps consumes substantial RAM.
- **Applications:** 8-Puzzle / 15-Puzzle solvers, **0/1 Knapsack**, **Travelling Salesman Problem (TSP)**, and automated AI planning (`A*` search).

### 6. Exam Memory Hook
- **Formula:** **$\hat{c}(x) = f(x) + g(x)$** (moves so far + misplaced tiles heuristic).
- **LC Search Rule:** Always expand the live node (**E-node**) with **minimum $\hat{c}(x)$** using a Min-Heap.
- **Prune:** Discard branches whose lower bound exceeds current best goal cost (and never reverse directly back to parent).""",
        "examTip": "Define $\\hat{c}(x) = f(x) + g(x)$ explicitly and draw a concrete 2-level $3 \\times 3$ board branching tree showing how LC B&B selects the minimum $\\hat{c}$ node.",
    },
    {
        "id": "daa-22",
        "unitNumber": 5,
        "topics": ["Travelling Salesman Problem (TSP)"],
        "coreRelevance": 9,
        "primaryQuestion": "Explain the Travelling Salesman Problem (TSP) with a proper example.",
        "sources": [("Winter 2025", "Q.4 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
Given $n$ cities and a cost/distance matrix $C[i][j]$ representing the travel cost from city $i$ to city $j$, the **Travelling Salesman Problem (TSP)** asks us to find a **minimum-cost Hamiltonian tour**—a closed route that starts at a home city, visits **every other city exactly once**, and returns to the starting city. TSP is a classic **NP-Hard** optimization problem solved using **Branch and Bound** or **Dynamic Programming**.

### 2. Detailed Explanation
1. **Brute Force Complexity:** Enumerating every permutation of the remaining $n - 1$ cities checks **$(n - 1)!$** routes—completely impractical beyond ~$12$ cities ($10! = 3,628,800$).
2. **Branch-and-Bound (Reduced Cost Matrix Method):**
   - **Step 1 (Row & Column Reduction):** Subtract the minimum entry from every row, then from every column, until every row and column contains at least one `0`. The sum of all subtracted values gives the **initial lower bound ($L$)** for any tour!
   - **Step 2 (Branching):** From current city $i$ to unvisited city $j$, mark row $i = \infty$, column $j = \infty$, and reverse return edge $C[j][\text{start}] = \infty$ (preventing premature subtours). Re-reduce the matrix to obtain reduction cost $r$.
   - **Step 3 (Lower Bound Formula):**
     $$\text{Bound}(j) = \text{Bound}(i) + C_{\text{reduced}}[i][j] + r$$
   - **Step 4 (Pruning):** Expand the lowest-bound city node (LC B&B); prune any branch whose lower bound $\ge$ best complete tour cost found so far.
3. **Held–Karp DP Complexity:** Dynamic Programming solves TSP optimally in $O(n^2 2^n)$ time and $O(n 2^n)$ space.

### 3. Worked Numerical Example (4-City Reduced Matrix Trace)

Consider 4 cities `{1, 2, 3, 4}` with cost matrix $C$:
$$C = \begin{pmatrix} \infty & 10 & 15 & 20 \\ 10 & \infty & 35 & 25 \\ 15 & 35 & \infty & 30 \\ 20 & 25 & 30 & \infty \end{pmatrix}$$

| Step | Action | Matrix Reduction / Tour Calculation | Lower Bound / Cost |
|---|---|---|---|
| **1. Row Reduction** | Subtract row mins: `10, 10, 15, 20` | Row sum subtracted $= 10+10+15+20 = \mathbf{55}$ | $55$ |
| **2. Col Reduction** | Col 1 needs `0` (`-0`), Col 2 (`-0`), Col 3 (`-5`), Col 4 (`-10`) | Col sum subtracted $= 0+0+5+10 = \mathbf{15}$ | **Initial Lower Bound $L = 70$** |
| **3. Check Tours from City 1** | Evaluate candidate tours:<br>• `1 → 2 → 3 → 4 → 1`<br>• **`1 → 2 → 4 → 3 → 1`**<br>• `1 → 3 → 2 → 4 → 1` | • $10 + 35 + 30 + 20 = 95$<br>• **$10 + 25 + 30 + 15 = \mathbf{80}$**<br>• $15 + 35 + 25 + 20 = 95$ | Optimal Tour Cost = **80**! |

#### Real-Life Study-Material Example (Newspaper Agent `H1..H8` from Unit-4 Notes)
- A newspaper agent starts at house $H_1$ and visits all 8 houses $\{H_1 \dots H_8\}$ before returning to $H_1$ using nearest minimum-cost hops:
  `H1 → H6 (4) → H7 (3) → H8 (2) → H5 (4) → H2 (3) → H3 (2) → H4 (1) → H1 (6)` $\implies$ **Minimum Tour Cost = `25`**.

### 4. Visual Reduced-Matrix Branching Sketch
```text
             [Node 1: Start City 1 (Bound = 70)]
            /                 |                 \
   1->2 (Bound 80)     1->3 (Bound 95)     1->4 (Bound 95)
         |
   [Expand Lowest Bound = 80!] -> 2->4 -> 4->3 -> 3->1 (Total Cost = 80)
   (Prunes 1->3 and 1->4 since their bounds >= 80!)
```

### 5. Applications & Limitations
- **Applications:** E-commerce logistics & last-mile delivery routing (UPS/Amazon), PCB microchip drilling paths, school bus routing, and genome sequencing.
- **Limitation:** Because TSP is **NP-Hard**, exact methods (B&B, DP) become slow for huge $n$, requiring approximation/metaheuristic algorithms (Christofides, Genetic Algorithms, Simulated Annealing).

### 6. Exam Memory Hook
- **Definition:** Minimum-cost closed tour visiting every city **once** and returning to start.
- **Complexity Class:** **NP-Hard**; Brute force = $(n-1)!$; Held-Karp DP = $O(n^2 2^n)$.
- **Branch & Bound Trick:** **Row + Column Reduction** sets initial lower bound; forbid subtours via $C[j][1] = \infty$.
- **4-City Solution:** `1 → 2 → 4 → 3 → 1` = **80**.""",
        "examTip": "Show both the **Row/Column Reduction lower-bound formula** on the 4-city matrix (`cost = 80`) and note that TSP is **NP-Hard** ($(n-1)!$ brute force vs B&B / $O(n^2 2^n)$ DP).",
    },
    {
        "id": "daa-23",
        "unitNumber": 5,
        "topics": ["M-Coloring & Hamiltonian Circuits"],
        "coreRelevance": 9,
        "primaryQuestion": "What is the Hamiltonian Circuit problem? Explain how backtracking is used to find a solution.",
        "sources": [("Summer 2026", "Q.5 OR (a)")],
        "solution": r"""### 1. Introduction / Definition
Given an undirected or directed graph $G = (V, E)$ with $n$ vertices, a **Hamiltonian Circuit (Cycle)** is a simple closed path that starts at vertex $v_1$, visits **every vertex in $V$ exactly once**, and returns to $v_1$ via an edge $(v_n, v_1) \in E$. Finding whether a Hamiltonian Circuit exists is a classic **NP-Complete decision problem** solved using **Backtracking**.

### 2. Detailed Explanation
1. **Path Representation:** Maintain a solution vector `x[1..n]` where `x[k]` stores the $k$-th vertex visited on the cycle. By symmetry of a cycle, fix the starting vertex **`x[1] = 1`** and initialize `x[2..n] = 0`.
2. **Incremental DFS Construction:** At position $k$ ($2 \le k \le n$), procedure `NEXT-VALUE(k)` cycles through candidate vertices `1..n` to find a vertex satisfying three strict feasibility rules:
   - **Rule 1 (Adjacency):** There must be an edge in $G$ between the previous vertex `x[k-1]` and candidate `x[k]` (`G[x[k-1]][x[k]] == 1`).
   - **Rule 2 (No Duplicates):** `x[k]` has not already been visited in `x[1..k-1]`.
   - **Rule 3 (Cycle Closure on Last Vertex):** When $k == n$, there must also be a closing edge back to the starting vertex (`G[x[n]][x[1]] == 1`).
3. **Pruning & Backtracking:** If no candidate vertex passes all three rules (`x[k] == 0`), `HAMILTONIAN(k)` immediately returns to step $k - 1$ to try the next neighbor of `x[k-1]`.

### 3. Backtracking Algorithm & State Space Visual

```text
HAMILTONIAN(k):
  // Assumes x[1] = 1 and x[2..n] = 0 initially
  repeat:
      NEXT-VALUE(k)
      if x[k] == 0: return            // Dead end -> backtrack!
      if k == n:
          print x[1..n], x[1]         // Complete Hamiltonian Circuit found!
      else:
          HAMILTONIAN(k + 1)

NEXT-VALUE(k):
  repeat:
      x[k] = (x[k] + 1) mod (n + 1)
      if x[k] == 0: return            // Exhausted all n vertices
      if G[x[k-1]][x[k]] != 0:        // Edge exists from previous vertex
          for j = 1 to k - 1:
              if x[j] == x[k]: break  // Already visited -> skip
          if j == k:                  // Distinct vertex!
              if k < n or (k == n and G[x[n]][x[1]] != 0):
                  return
```

```text
Graph Example (5 Vertices):          Backtracking Tree (Start x[1] = 1):
  1 --- 2 --- 3                                [1]
  |   / |     |                            /         \
  |  /  |     |                         [2]           [4]
  4 --- 5 ----+                        /   \
                                    [3]    [5]
  Edges: (1,2),(1,4),(2,3),(2,4),    |      |
         (2,5),(3,5),(4,5)          [5]    Dead (cant visit 3 then 4->1 cleanly)
                                     |
                                    [4] --> edge (4,1) exists!
  Circuit Found: 1 -> 2 -> 3 -> 5 -> 4 -> 1
```

### 4. Step-by-Step Trace on the 5-Vertex Graph
1. `x[1] = 1`.
2. `k = 2`: Try `x[2] = 2` (edge `(1, 2)` exists).
3. `k = 3`: Neighbors of `2` are `1 (used), 3, 4, 5` $\to$ try `x[3] = 3`.
4. `k = 4`: Neighbor of `3` is `5` $\to$ `x[4] = 5`.
5. `k = 5` ($k == n$): Unvisited neighbor of `5` is `4` (`(5, 4)` exists), and closing edge **`(4, 1)`** exists!
- **Valid Hamiltonian Circuit:** **`1 → 2 → 3 → 5 → 4 → 1`**!
*(If we had branched `1 → 2 → 4 → 5 → 3`, at $k=5$ edge `(3, 1)` does NOT exist, so Rule 3 fails and backtracks!)*

### 5. Complexity, Comparison & Applications
- **Worst-Case Time Complexity:** **$O(N!)$** (exponential, since Hamiltonian Circuit is NP-Complete). **Space Complexity:** $O(N)$.
- **Hamiltonian vs. Eulerian Circuit:** *Eulerian* traverses every **edge** once ($O(E)$ polynomial); *Hamiltonian* visits every **vertex** once (NP-Complete).
- **Applications:** Circuit board routing, TSP feasibility checks, DNA fragment assembly, and network token-ring topologies.

### 6. Exam Memory Hook
- **Definition:** Closed cycle visiting **every vertex exactly once** and returning to start.
- **3 `NEXT-VALUE` Rules:** **Adjacent to `x[k-1]`**, **Not in `x[1..k-1]`**, and **Edge `(x[n], x[1])` exists when $k=n$**.
- **Complexity:** **$O(N!)$** worst case (NP-Complete).""",
        "examTip": "Include both `HAMILTONIAN(k)` and `NEXT-VALUE(k)` pseudocode, draw a small 4- or 5-vertex graph trace, and highlight the **closing edge check `G[x[n]][x[1]]`** at $k=n$.",
    },
    {
        "id": "daa-24",
        "unitNumber": 5,
        "topics": ["M-Coloring & Hamiltonian Circuits"],
        "coreRelevance": 9,
        "primaryQuestion": "Explain the M-Coloring Problem using backtracking. Illustrate with a small graph.",
        "sources": [("Summer 2026", "Q.5 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
Given an undirected graph $G = (V, E)$ with $n$ vertices and a palette of $m$ colors $\{1, 2, \dots, m\}$, the **M-Coloring Problem** asks us to assign one color to every vertex such that **no two adjacent vertices (connected by an edge) share the same color**. Determining whether a valid $m$-coloring exists is an **NP-Complete decision problem** solved systematically using **Backtracking** (the minimum $m$ required is the graph's **chromatic number** $\chi(G)$).

### 2. Detailed Explanation
1. **Solution Vector:** Maintain an array `x[1..n]` initialized to `0`, where `x[k] in {1..m}` stores the color assigned to vertex $k$.
2. **Feasibility Check (`NEXT-VALUE(k)`):** When assigning a color to vertex $k$, increment `x[k]` through `1..m` and check every vertex $j$ ($1 \le j \le n$, or $1 \le j < k$): if an edge `(k, j)` exists AND `x[k] == x[j]`, that color is invalid—try the next color!
3. **Depth-First Search & Backtracking:**
   - If a valid color `x[k] != 0` is found and $k == n$, print the complete valid coloring `x[1..n]`.
   - If $k < n$, recurse to `M-COLORING(k + 1)`.
   - If all $m$ colors conflict with already-colored neighbors (`x[k] == 0`), **backtrack** to vertex $k - 1$ and reassign its color!

### 3. Backtracking Algorithm & Complexity

```text
M-COLORING(k):
  // Finds all valid m-colorings of graph G[1..n, 1..n]
  repeat:
      NEXT-VALUE(k)
      if x[k] == 0: return            // No valid color left -> backtrack!
      if k == n:
          print x[1..n]               // Valid coloring found
      else:
          M-COLORING(k + 1)

NEXT-VALUE(k):
  repeat:
      x[k] = (x[k] + 1) mod (m + 1)
      if x[k] == 0: return            // Tried all m colors
      for j = 1 to n:
          if G[k][j] == 1 and x[k] == x[j]:
              break                   // Adjacent vertex already uses this color
      if j == n + 1:
          return                      // Safe color found!
```
- **Worst-Case Time Complexity:** The state space tree has up to $\sum_{i=0}^{n} m^i = O(m^n)$ nodes, and each `NEXT-VALUE` scans $n$ neighbors $\implies$ **$O(n \cdot m^n)$**.
- **Space Complexity:** **$O(n)$** for array `x[1..n]` and recursion depth.

---

### 4. Step-by-Step Graph Illustration ($n = 4$ Vertices, $m = 3$ Colors)
Consider a 4-vertex graph with edges `(1-2), (1-3), (1-4), (2-3), (3-4)` and $m = 3$ colors: `1 = Red, 2 = Green, 3 = Blue`.

```text
     (1: Red) -------- (2: Green)
       |  \              |
       |    \            |
       |      \          |
     (4: Green) ------ (3: Blue)
```

| Step | Vertex $k$ | Neighbors' Colors | Colors Tried | Chosen Color | Action |
|---|---|---|---|---|---|
| **1** | **Vertex 1** | None yet | `1 (Red)` | **`1 (Red)`** | Safe $\to$ recurse to `k=2` |
| **2** | **Vertex 2** | `1: Red` | `1` (conflict), `2 (Green)` | **`2 (Green)`** | Safe $\to$ recurse to `k=3` |
| **3** | **Vertex 3** | `1: Red, 2: Green` | `1` (conflict), `2` (conflict), `3 (Blue)` | **`3 (Blue)`** | Safe $\to$ recurse to `k=4` |
| **4** | **Vertex 4** | `1: Red, 3: Blue` | `1` (conflict), `2 (Green)` | **`2 (Green)`** | Safe & $k == 4$ $\implies$ **Solution!** |

- **Valid 3-Coloring Found:** **`{1: Red, 2: Green, 3: Blue, 4: Green}`** *(if $m=2$, Vertex 3 cannot pick Red or Green, causing immediate backtracking and showing the graph is not 2-colorable!)*.

### 5. Applications
- **Compiler Register Allocation:** Coloring interference graphs so simultaneously live variables never share the same CPU register.
- **Exam Timetable & Frequency Scheduling:** Assigning non-conflicting exam slots or radio tower frequencies to neighboring transmitters.
- **Map Coloring & Sudoku:** Coloring adjacent regions with distinct colors.

### 6. Exam Memory Hook
- **Rule:** Adjacent vertices cannot share the same color (`G[k][j] == 1 && x[k] == x[j]`).
- **Two Procedures:** `M-COLORING(k)` (DFS recursion) + `NEXT-VALUE(k)` (cycles colors `1..m` via `(x[k] + 1) mod (m + 1)`).
- **Complexity:** **$O(n \cdot m^n)$** worst-case time, **$O(n)$** space.
- Classic application: **Compiler Register Allocation** & **Map Coloring**.""",
        "examTip": "Draw a 4-vertex graph containing a triangle (`1-2-3`) so $m=2$ fails and $m=3$ succeeds cleanly, and state the $O(n \\cdot m^n)$ complexity.",
    },
]
