complexity: matrix O(n²) memory and O(1) edge test; lists / sets O(n + m) memory
==== en
## How it works

Every graph algorithm starts by **storing the graph**. Three structures cover almost everything:

```diagram
edges: 0-1, 0-2, 1-2, 2-3

adjacency matrix              adjacency lists            adjacency sets
     0 1 2 3                  0: 1 2                     0: {1, 2}
  0  . 1 1 .                  1: 0 2                     1: {0, 2}
  1  1 . 1 .                  2: 0 1 3                   2: {0, 1, 3}
  2  1 1 . 1                  3: 2                       3: {2}
  3  . . 1 .
row i = neighbours of i       only the edges that exist  sorted, no duplicates
```

| structure | "is a–b an edge?" | list the neighbours of a | add / remove | memory | use when |
|---|---|---|---|---|---|
| matrix `vector<vector<bool>>` | O(1) | O(n) | O(1) | O(n²) | n up to a few thousand, many edges |
| lists `vector<vector<int>>` | O(degree) | O(degree) | add O(1) | O(n + m) | BFS / DFS / Dijkstra (the default) |
| sets `vector<set<int>>` | O(log degree) | O(degree) | O(log degree) | O(n + m) | edges are added **and** removed, n large |

Undirected edges are stored **twice** (a → b and b → a). A grid is a graph you never store: the neighbours of a cell are computed.

## Why the choice matters

:::key Pick by the operation you repeat
The structure decides the cost of the operation the problem repeats most. With n = 100 000, a matrix needs 10¹⁰ cells: impossible, so lists or sets. With n = 5 000 and a matrix given as input, the degree of a node is simply the number of 1s in its row, and you never need to store anything.
:::

## The pattern

```cpp
// ① choose the container by the operation you repeat
vector<vector<int>> neighbors(n);
// ② store every edge (both directions when undirected)
for (int edge = 0; edge < m; edge++) {
    int a, b;
    cin >> a >> b;
    neighbors[a].push_back(b);
    neighbors[b].push_back(a);
}
// ③ the questions: does a-b exist, list neighbours, degree = neighbors[a].size()
// ④ whole-graph operations: transpose, count degrees, traverse (BFS / DFS)
```

## The map

| step | problem | ① container | ② update | ③ query | ④ whole graph |
|---|---|---|---|---|---|
| 1 | d57_q1_dense | `vector<vector<bool>> hasEdge` | set / clear one cell | read one cell | transpose = mirror the matrix |
| 2 | d57_q1_sparse | `vector<set<int>> outgoing` | `insert` / `erase` | `count` | walk every stored edge once |
| 3 | a65_q0_degrees | none: the matrix is read row by row | | degree = number of `'1'` in the row | count nodes per degree |

## Problem by problem

{{prob:d57_q1_dense}}

**The matrix.** Every possible edge has its own cell, so add, remove and query are one write or read, and duplicates cannot happen. The transpose mirrors the matrix: the edge from → to becomes to → from.

- ① `hasEdge[a][b]`
- ② `AddEdge` / `RemoveEdge`: one assignment
- ③ `DoesEdgeExist`: one read
- ④ `Transpose`: every cell once, O(n²)

{{map:d57_q1_dense @densegraph.h 1=7-9,13,39-41 2=17-23 3=25-27 4=29-37}}

{{prob:d57_q1_sparse}}

**New: store only the edges that exist.** With n up to 100 000 a matrix is impossible. One `set` of out-neighbours per vertex uses O(n + m) memory, ignores duplicates by itself and answers a query in O(log degree). In `Transpose`, `from` only grows, so inserting at `end()` is amortised O(1).

- ① `vector<set<int>> outgoing`
- ② `insert` / `erase` (both do nothing when not needed)
- ③ `count(b) > 0`
- ④ every stored edge once, reversed, with the `end()` hint

{{map:d57_q1_sparse @sparsegraph.h 1=8-11,15,43-45 2=19-25 3=27-29 4=31-41}}

{{prob:a65_q0_degrees}}

**New: you do not always need to store the graph.** The input already **is** an adjacency matrix, and in an undirected matrix, row i lists the neighbours of i. So the degree is the number of `'1'` characters in row i: count while reading, store only n degrees, then count how many nodes have each degree.

- ① `degree[node]` (the matrix itself is never kept)
- ③ `degree[row] = count(line, '1')`, reading each row with `getline`
- ④ `nodesWithDegree[d]`, printed for d = 0..max

{{map:a65_q0_degrees 1=16-21 3=22-27 4=29-34}}

## Traps

:::warn Mistakes that cost points
- **A matrix for a large n.** 10⁵ × 10⁵ booleans is over 1 GB.
- **Storing an undirected edge once.** Then a traversal can go a → b but not back.
- **`vector<bool>` vs `vector<char>`.** `vector<bool>` saves memory (bits) but is slower to access; either is fine at these sizes.
- **Reading 25 million numbers with `cin >> int`.** For a 0/1 matrix, read whole lines and count characters.
:::
==== th
## ทำงานอย่างไร

อัลกอริทึมกราฟทุกตัวเริ่มจาก**การเก็บกราฟ** โครงสร้างสามแบบครอบคลุมเกือบทุกกรณี

```diagram
edges: 0-1, 0-2, 1-2, 2-3

adjacency matrix              adjacency lists            adjacency sets
     0 1 2 3                  0: 1 2                     0: {1, 2}
  0  . 1 1 .                  1: 0 2                     1: {0, 2}
  1  1 . 1 .                  2: 0 1 3                   2: {0, 1, 3}
  2  1 1 . 1                  3: 2                       3: {2}
  3  . . 1 .
row i = neighbours of i       only the edges that exist  sorted, no duplicates
```

| โครงสร้าง | "a–b เป็นเส้นไหม" | ไล่เพื่อนบ้านของ a | เพิ่ม / ลบ | หน่วยความจำ | ใช้เมื่อ |
|---|---|---|---|---|---|
| เมทริกซ์ `vector<vector<bool>>` | O(1) | O(n) | O(1) | O(n²) | n ไม่เกินหลักพัน เส้นเยอะ |
| รายการ `vector<vector<int>>` | O(degree) | O(degree) | เพิ่ม O(1) | O(n + m) | BFS / DFS / Dijkstra (ค่าเริ่มต้น) |
| เซต `vector<set<int>>` | O(log degree) | O(degree) | O(log degree) | O(n + m) | มีทั้งการเพิ่ม**และ**ลบเส้น n ใหญ่ |

เส้นไม่มีทิศถูกเก็บ**สองครั้ง** (a → b และ b → a) ตารางช่องคือกราฟที่ไม่ต้องเก็บเลย: เพื่อนบ้านของช่องคำนวณเอา

## ทำไมการเลือกถึงสำคัญ

:::key เลือกตามการดำเนินการที่ทำซ้ำ
โครงสร้างกำหนดราคาของการดำเนินการที่โจทย์ทำซ้ำมากที่สุด ถ้า n = 100 000 เมทริกซ์ต้องใช้ 10¹⁰ ช่อง: เป็นไปไม่ได้ จึงใช้รายการหรือเซต ถ้า n = 5 000 และให้เมทริกซ์มาเป็นข้อมูลเข้า degree ของโหนดก็แค่จำนวน 1 ในแถวของมัน และไม่ต้องเก็บอะไรเลย
:::

## รูปแบบโค้ด

```cpp
// ① choose the container by the operation you repeat
vector<vector<int>> neighbors(n);
// ② store every edge (both directions when undirected)
for (int edge = 0; edge < m; edge++) {
    int a, b;
    cin >> a >> b;
    neighbors[a].push_back(b);
    neighbors[b].push_back(a);
}
// ③ the questions: does a-b exist, list neighbours, degree = neighbors[a].size()
// ④ whole-graph operations: transpose, count degrees, traverse (BFS / DFS)
```

## แผนที่

| ขั้น | โจทย์ | ① ภาชนะ | ② อัปเดต | ③ คำถาม | ④ ทั้งกราฟ |
|---|---|---|---|---|---|
| 1 | d57_q1_dense | `vector<vector<bool>> hasEdge` | ตั้ง / ล้างหนึ่งช่อง | อ่านหนึ่งช่อง | transpose = สะท้อนเมทริกซ์ |
| 2 | d57_q1_sparse | `vector<set<int>> outgoing` | `insert` / `erase` | `count` | เดินผ่านทุกเส้นที่เก็บครั้งเดียว |
| 3 | a65_q0_degrees | ไม่มี: อ่านเมทริกซ์ทีละแถว | | degree = จำนวน `'1'` ในแถว | นับโหนดตาม degree |

## ไล่ทีละข้อ

{{prob:d57_q1_dense}}

**เมทริกซ์** ทุกเส้นที่เป็นไปได้มีช่องของตัวเอง การเพิ่ม ลบ และถามจึงเป็นการเขียนหรืออ่านครั้งเดียว และไม่มีทางซ้ำ transpose คือการสะท้อนเมทริกซ์: เส้น from → to กลายเป็น to → from

- ① `hasEdge[a][b]`
- ② `AddEdge` / `RemoveEdge`: กำหนดค่าครั้งเดียว
- ③ `DoesEdgeExist`: อ่านครั้งเดียว
- ④ `Transpose`: ทุกช่องครั้งเดียว O(n²)

{{map:d57_q1_dense @densegraph.h 1=7-9,13,39-41 2=17-23 3=25-27 4=29-37}}

{{prob:d57_q1_sparse}}

**ใหม่: เก็บเฉพาะเส้นที่มีจริง** เมื่อ n ถึง 100 000 เมทริกซ์เป็นไปไม่ได้ `set` ของเพื่อนบ้านขาออกหนึ่งชุดต่อจุดใช้หน่วยความจำ O(n + m) ไม่รับค่าซ้ำเอง และตอบคำถามใน O(log degree) ใน `Transpose` ค่า `from` โตขึ้นอย่างเดียว การแทรกที่ `end()` จึงเฉลี่ย O(1)

- ① `vector<set<int>> outgoing`
- ② `insert` / `erase` (ไม่ทำอะไรเมื่อไม่จำเป็น)
- ③ `count(b) > 0`
- ④ ทุกเส้นที่เก็บครั้งเดียว กลับทิศ พร้อม hint `end()`

{{map:d57_q1_sparse @sparsegraph.h 1=8-11,15,43-45 2=19-25 3=27-29 4=31-41}}

{{prob:a65_q0_degrees}}

**ใหม่: ไม่จำเป็นต้องเก็บกราฟเสมอไป** ข้อมูลเข้า**คือ**เมทริกซ์ประชิดอยู่แล้ว และในเมทริกซ์ไม่มีทิศ แถว i คือรายชื่อเพื่อนบ้านของ i degree จึงคือจำนวนตัวอักษร `'1'` ในแถว i: นับระหว่างอ่าน เก็บแค่ degree n ค่า แล้วนับว่าแต่ละ degree มีกี่โหนด

- ① `degree[node]` (ไม่เก็บตัวเมทริกซ์)
- ③ `degree[row] = count(line, '1')` อ่านแต่ละแถวด้วย `getline`
- ④ `nodesWithDegree[d]` พิมพ์ d = 0..max

{{map:a65_q0_degrees 1=16-21 3=22-27 4=29-34}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **ใช้เมทริกซ์เมื่อ n ใหญ่** boolean 10⁵ × 10⁵ เกิน 1 GB
- **เก็บเส้นไม่มีทิศครั้งเดียว** การท่องกราฟจะไป a → b ได้แต่กลับไม่ได้
- **`vector<bool>` กับ `vector<char>`** `vector<bool>` ประหยัดหน่วยความจำ (เป็นบิต) แต่เข้าถึงช้ากว่า ขนาดในโจทย์เหล่านี้ใช้ได้ทั้งคู่
- **อ่านตัวเลข 25 ล้านตัวด้วย `cin >> int`** สำหรับเมทริกซ์ 0/1 ให้อ่านทั้งบรรทัดแล้วนับตัวอักษร
:::
