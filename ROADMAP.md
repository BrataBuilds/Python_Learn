# DSA in Python — Roadmap

Scope: you already know core Python syntax/functions. This roadmap covers **(1)** the remaining standard-library tools that actually matter for DSA, **(2)** a full revision pass on data structures + their operations, and **(3)** a full revision pass on algorithms. Built for competitive programming / interview prep.

---

## Part 1 — Standard Library Toolkit

### `collections`
- [ ] `Counter` — frequency maps, `.most_common(k)`, counter arithmetic (`+`, `-`, `&`, `|`)
- [ ] `deque` — O(1) append/pop from both ends, `.rotate(n)`, `maxlen=` for fixed sliding windows
- [ ] `defaultdict` — clean adjacency lists (`defaultdict(list)`), default counters (`defaultdict(int)`)
- [ ] `OrderedDict` — `.move_to_end()`, `.popitem(last=False)` → building an LRU cache from scratch
- [ ] `namedtuple` — lightweight structs, e.g. `Edge(u, v, w)`

### `heapq`
- [ ] `heappush`, `heappop`, `heapify` (O(n) heapify vs O(n log n) repeated push)
- [ ] simulating a max-heap by negating values
- [ ] `heapq.nlargest(k, iterable)` / `nsmallest`
- [ ] pushing tuples `(dist, node)` for Dijkstra / k-way merge

### `bisect`
- [ ] `bisect_left` / `bisect_right` — binary search on sorted sequences
- [ ] `insort_left` / `insort_right` — insert while keeping order
- [ ] pattern: O(n log n) LIS using `bisect_left`
- [ ] pattern: coordinate compression

### `itertools`
- [ ] `permutations`, `combinations`, `combinations_with_replacement`, `product`
- [ ] `accumulate` — prefix sums, or pass a custom `func` (e.g. running max)
- [ ] `groupby` — needs sorted/consecutive input
- [ ] `chain`, `islice`, `pairwise` (3.10+)

### `functools`
- [ ] `lru_cache(maxsize=None)` / `cache` — turn recursive DP into memoized DP in one line
- [ ] `reduce`
- [ ] `cmp_to_key` — custom comparator sorting (e.g. "largest number" problem)
- [ ] `partial`

### `math`
- [ ] `gcd`, `lcm` (3.9+)
- [ ] `isqrt` — exact integer square root (avoids float precision bugs)
- [ ] `comb`, `perm`, `factorial`
- [ ] `inf` — clean initialization for distance/DP arrays

### `sys`
- [ ] `sys.setrecursionlimit(...)` — needed for deep recursion (trees, DFS on chains)
- [ ] `sys.stdin.readline()` / `sys.stdin.read().split()` — fast I/O for large inputs

### `operator`
- [ ] `itemgetter`, `attrgetter` — sort lists of tuples/objects by field without a lambda

### Good to know, lower priority
- [ ] `string` — `string.ascii_lowercase`, `string.digits`, etc.
- [ ] `array` — rarely beats `list` in CP, but useful for memory-tight problems
- [ ] `sortedcontainers` (3rd-party, not stdlib, but common in CP): `SortedList` / `SortedDict` give O(log n) insert/delete/search + O(1) indexing — fills the gap when `heapq` + `bisect` together aren't enough

---

## Part 2 — Data Structures & Operations

### Linear
| Structure | Key Ops to Revise | Notes |
|---|---|---|
| **Array / List** | index, slice, append, pop(i), insert, reverse, 2D grid traversal | know real complexity of `insert(0, x)` (O(n)) vs `append` (amortized O(1)) |
| **String** | immutability implications, `join` vs repeated `+=`, slicing, `.split()`/`.strip()` | building strings with `+=` in a loop is O(n²) — use a list + `join` |
| **Linked List** | singly, doubly, circular; reverse; detect/find cycle start (Floyd's); merge two sorted lists | implement Node class from scratch at least once |
| **Stack** | push/pop via `list`, monotonic stack pattern (next greater/smaller element) | |
| **Queue** | `deque` as queue, circular queue, priority queue via `heapq` | |

### Hash-Based
| Structure | Key Ops to Revise |
|---|---|
| **Hash Map (`dict`)** | O(1) avg lookup/insert, hashing custom objects (`__hash__`/`__eq__`), grouping patterns |
| **Hash Set (`set`)** | union/intersection/difference, `frozenset` for hashable sets |

### Tree-Based
- [ ] **Binary Tree** — pre/in/post-order + level-order (BFS) traversals, both recursive and iterative
- [ ] **BST** — insert/search/delete, in-order gives sorted order, validate BST
- [ ] **Heap / Priority Queue** — array representation, sift-up/down, k-th largest problems
- [ ] **Trie** — prefix search, autocomplete, word search II
- [ ] **Segment Tree** — range query + point update; lazy propagation for range updates
- [ ] **Fenwick Tree (BIT)** — prefix sums in O(log n), range-update variants
- [ ] **Sparse Table** — O(n log n) build, O(1) query for idempotent ops (RMQ)
- [ ] **AVL / balanced BST** — know rotations conceptually; rarely hand-implemented in CP

### Graph
- [ ] Adjacency list vs adjacency matrix vs edge list — when to use which
- [ ] Directed vs undirected, weighted vs unweighted representations

### Disjoint Set (Union-Find)
- [ ] Path compression + union by rank/size → near O(1) amortized ops
- [ ] Applications: Kruskal's MST, cycle detection, connectivity queries

### Advanced / Composite
- [ ] Monotonic stack / monotonic queue (sliding window maximum)
- [ ] LRU Cache — `OrderedDict`, or `dict` + manual doubly linked list
- [ ] Sqrt decomposition — blocks for range queries when segment tree is overkill

---

## Part 3 — Algorithms

### Sorting
- [ ] Merge Sort — stable, O(n log n), understand the merge step cold
- [ ] Quick Sort — average O(n log n), worst O(n²), randomized pivot to avoid worst case
- [ ] Heap Sort
- [ ] Counting / Radix / Bucket Sort — non-comparison sorts, when input range is bounded
- [ ] Know Python's `sorted()`/`.sort()` (Timsort) is stable — matters for multi-key sorts

### Searching
- [ ] Binary Search — standard form + "binary search on the answer" pattern
- [ ] Ternary Search — for unimodal functions

### Two Pointers & Sliding Window
- [ ] Fixed-size window
- [ ] Variable-size window (expand/shrink)
- [ ] Fast/slow pointers

### Recursion & Backtracking
- [ ] Generate subsets/permutations/combinations
- [ ] Constraint problems (N-Queens, Sudoku)
- [ ] Pruning to cut search space early

### Divide & Conquer
- [ ] Merge sort / quick sort as canonical examples
- [ ] Closest pair of points
- [ ] Fast exponentiation (binary exponentiation)

### Greedy
- [ ] Interval scheduling / activity selection
- [ ] Huffman coding (concept)
- [ ] Practice justifying greedy choice with an exchange argument — this is what separates "it worked" from "I know why it works"

### Dynamic Programming
- [ ] 1D DP (climbing stairs, house robber, Fibonacci)
- [ ] 2D DP (grid paths, edit distance, LCS)
- [ ] Knapsack family (0/1, unbounded, subset sum, partition)
- [ ] Bitmask DP (TSP-style, assignment problems)
- [ ] Digit DP
- [ ] Tree DP
- [ ] Interval DP (matrix chain multiplication, palindrome partitioning)
- [ ] Optional/advanced: convex hull trick, divide & conquer DP optimization

### Graph Algorithms
- [ ] BFS/DFS + applications (connected components, bipartite check, flood fill)
- [ ] Dijkstra's (via `heapq`)
- [ ] Bellman-Ford (handles negative weights, detects negative cycles)
- [ ] Floyd-Warshall (all-pairs shortest path)
- [ ] MST — Kruskal (with DSU) and Prim (with heap)
- [ ] Topological Sort — Kahn's (BFS) and DFS-based
- [ ] SCC — Kosaraju's and Tarjan's
- [ ] Articulation points & bridges
- [ ] 0-1 BFS (for edge weights restricted to 0/1)

### String Algorithms
- [ ] KMP (prefix function / failure function)
- [ ] Z-function
- [ ] Rabin-Karp / rolling hash
- [ ] Manacher's algorithm (longest palindromic substring in O(n))
- [ ] Trie-based multi-pattern matching

### Bit Manipulation
- [ ] Bitmasks for subset representation
- [ ] XOR tricks (find unique element, swap without temp)
- [ ] `bin()`, `bit_length()`, `int.bit_count()` (3.10+)

### Number Theory
- [ ] Sieve of Eratosthenes (+ smallest prime factor sieve)
- [ ] Modular exponentiation, modular inverse (Fermat's little theorem)
- [ ] Euclidean algorithm for GCD/LCM
- [ ] Primality testing

### Advanced / Niche (nice to have once the above is solid)
- [ ] MEX-based problems
- [ ] Offline query techniques
- [ ] Mo's algorithm (sqrt decomposition on queries)
- [ ] Persistent segment trees

---

## Part 4 — Suggested Practice Flow

Since you're roughly three months out from placement season, a rough 10–12 week pacing (adjust freely — this is a guide, not a schedule to force):

| Weeks | Focus |
|---|---|
| 1–2 | Finish stdlib gaps (Part 1) while revising Arrays, Strings, Linked Lists, Stacks, Queues |
| 3–4 | Hashing, Trees, Heaps, Tries — pair each with 10–15 problems |
| 5–6 | Sorting, Searching, Two Pointers/Sliding Window, Recursion/Backtracking |
| 7–8 | Graphs (traversal → shortest path → MST → topo sort/SCC) |
| 9–10 | Dynamic Programming, start to finish |
| 11 | String algorithms, Bit Manipulation, Number Theory |
| 12 | Mixed timed contests (Codeforces Div 3/4, LeetCode weekly) + weak-topic cleanup |

### Platforms
- **LeetCode** — interview-pattern problems, good for company-tagged practice closer to placements
- **Codeforces** — Div 3/4 for building speed, rating as a progress signal
- **AtCoder** — clean problem statements, strong for DP practice (ABC/DP contest)
- **GeeksforGeeks** — good as a reference when a concept needs a second explanation

### A note on your workflow
Since you already default to clean, comment-free, short-variable solutions with explanations written after — keep that pattern through this revision. It doubles as both the DS/algo refresher and contest-speed muscle memory at the same time.
