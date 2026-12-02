complexity: O(n + m) for all components together
==== en
## How it works

A **connected component** is a group of vertices that can all reach each other. To find them all, scan the vertices; every vertex **not visited yet** starts a new component, and one traversal from it marks the whole component, so none of its vertices starts another.

```diagram
vertices 0..7, edges 0-1 1-2 3-4 6-7          scan:  0 1 2 3 4 5 6 7
                                              start  ^     ^   ^ ^        -> 4 components
   0 - 1 - 2     3 - 4     5     6 - 7        DFS from 0 marks 0 1 2
                                              DFS from 3 marks 3 4, 5 alone, 6 marks 6 7
```

The traversal can be BFS or DFS; for "which vertices belong together" the order does not matter. An **explicit stack** (`vector<int>`) is the safe DFS: recursion on a path of 100 000 vertices would overflow the call stack.

While the traversal visits a component it can also **collect facts** about it: its size, its degree sum, whether every vertex has degree ≤ 2, whether every exit is connected. Those facts answer questions about the component's shape:

| question about a component | facts to collect | test |
|---|---|---|
| is it a path (a line)? | nodes, max degree, degree sum | max degree ≤ 2 and edges = nodes − 1 |
| is it a loop? | every vertex has 2 connected exits | all exits connected |
| how many regions / colours? | nothing: just count starts | |
| which vertices form the only cycle? | degrees | peel degree-1 vertices until none remain |

## Why it is correct

:::proof One start per component
A traversal from s marks exactly the vertices reachable from s, which is s's component. When the scan reaches a vertex that is not marked, no earlier traversal reached it, so it is in a component not seen before: count it and mark it. Every vertex is marked once and every edge looked at twice: O(n + m).
:::

The degree-sum trick: each edge is counted from both ends, so **edges = degree sum / 2**. A connected component with edges = nodes − 1 is a tree; a tree with all degrees ≤ 2 is a path.

## The pattern

```cpp
// ① the graph and a visited mark
vector<vector<int>> neighbors(n);
vector<bool> visited(n, false);
int components = 0;
vector<int> stack;
// ② every vertex not visited yet starts a new component
for (int start = 0; start < n; start++) {
    if (visited[start]) continue;
    components++;
    visited[start] = true;
    stack.push_back(start);
    // ③ explicit-stack DFS over the component (mark when pushing)
    while (!stack.empty()) {
        int node = stack.back();
        stack.pop_back();
        // ④ collect facts about this component here (size, degrees, exits)
        for (int next : neighbors[node])
            if (!visited[next]) { visited[next] = true; stack.push_back(next); }
    }
}
// ⑤ the answer: the count, or a count of components that passed the test
```

## The map

| step | problem | ① graph | ④ facts per component | ⑤ answer |
|---|---|---|---|---|
| 1 | a60a_q3_component | adjacency lists | none | number of components |
| 2 | 69_AGWARM | grid; walls stored as bits | none | number of regions (colours) |
| 3 | a62_q2a_line_graph | adjacency lists | nodes, degree sum, max degree ≤ 2 | components that are paths |
| 4 | da66_f2_grid_loop | grid; each road type has 2 exits | size, every exit connected? | number of loops and the longest |
| 5 | a59_q3_cycle | lists + degrees | (peeling instead of DFS) | size of the only cycle |

## Problem by problem

{{prob:a60a_q3_component}}

**The pattern exactly.** Scan nodes 1..v; an unvisited node is a new component: count it and run one DFS with an explicit stack to mark the rest.

- ① `neighbors`, `visited`
- ② `start = 1..v`: an unvisited node opens a component
- ③ pop a node, push its unvisited neighbours
- ⑤ `components`

{{map:a60a_q3_component 1=5-6,14-22 2=24-33 3=34-44 5=46}}

{{prob:69_AGWARM}}

**New: the graph is a grid with walls.** Two neighbouring cells are joined unless a wall separates them. Each wall is stored once: bit 1 of a cell is the wall above it, bit 2 the wall to its right. So the wall **below** a cell is bit 1 of the cell under it, and the wall to its **left** is bit 2 of the cell on its left. Each region needs its own colour, so the answer is the number of components.

- ① `border[row][col]` with `WALL_TOP`, `WALL_RIGHT`
- ② every uncoloured cell in reading order starts a region
- ③ explicit stack; four directions, each checked against the right bit of the right cell
- ⑤ `colors`

{{map:69_AGWARM 1=5,13-21 2=22-31 3=32-45 5=48}}

{{prob:a62_q2a_line_graph}}

**New: collect facts during the traversal.** A component is a line exactly when every degree is ≤ 2 and it has no cycle, i.e. edges = nodes − 1. The DFS counts nodes and adds up degrees; the edges are the degree sum / 2.

- ① `neighbors`
- ② every unvisited node opens a component, with fresh counters
- ③ the explicit-stack DFS
- ④ `nodes++`, `degreeSum += degree`, `degreesOk` if all degrees ≤ 2; then the test
- ⑤ `lineComponents`

{{map:a62_q2a_line_graph 1=11-18 2=24-29,32-33 3=34-38,42-46 4=30-31,39-41,48-49 5=51}}

{{prob:da66_f2_grid_loop}}

**New: an implicit graph with a two-way check.** Two cells are connected when **each** opens toward the other. Every cell has two exits, so every cell has at most two connections: a component is a path or a loop. It is a loop exactly when every exit of every cell is connected.

- ① `EXITS[type]`, `opensTo`
- ② every unvisited cell opens a component
- ③ explicit stack; follow the cell's two exits
- ④ `cells++`; an exit that is not connected back makes it a path; a loop updates the count and the longest
- ⑤ `0`, or the number of loops and the longest

{{map:da66_f2_grid_loop 1=5-16,28-30 2=36-41,44-45 3=46-49,51-58,63-66 4=42-43,50,59-62,69-72 5=74-75}}

{{prob:a59_q3_cycle}}

**New: a different traversal, by peeling.** n nodes and n edges in one connected graph means exactly one cycle with trees hanging off it. A leaf (degree 1) cannot be on the cycle; removing it may create a new leaf. Keep peeling until no leaf is left: the survivors are the cycle. A stack of leaves plays the role of the DFS stack.

- ① `neighbors`, `degree`
- ② every leaf of the original graph
- ③ pop a leaf, remove it, a neighbour that drops to degree 1 becomes a leaf
- ⑤ `remaining`: the nodes of the cycle

{{map:a59_q3_cycle 1=11-21 2=26-29 3=31-40 5=41-42}}

## Traps

:::warn Mistakes that cost points
- **Recursive DFS on long paths.** 10⁵ nested calls can overflow the stack; use an explicit `vector` stack.
- **Marking when popping.** A vertex can then be pushed many times; mark when pushing.
- **Counting each edge twice.** The degree sum counts every edge from both ends: divide by 2.
- **One-sided connections in a grid.** In Grid Loop a road opening to the right connects only if the neighbour opens to the left.
:::
==== th
## ทำงานอย่างไร

**ส่วนประกอบเชื่อมโยง** (connected component) คือกลุ่มจุดที่ไปหากันได้ทั้งหมด จะหาทั้งหมดให้ไล่ดูทุกจุด ทุกจุดที่**ยังไม่ถูกเยี่ยม**เริ่มส่วนประกอบใหม่ และการท่องหนึ่งครั้งจากจุดนั้นทำเครื่องหมายทั้งส่วนประกอบ จุดในนั้นจึงไม่เริ่มส่วนประกอบใหม่อีก

```diagram
vertices 0..7, edges 0-1 1-2 3-4 6-7          scan:  0 1 2 3 4 5 6 7
                                              start  ^     ^   ^ ^        -> 4 components
   0 - 1 - 2     3 - 4     5     6 - 7        DFS from 0 marks 0 1 2
                                              DFS from 3 marks 3 4, 5 alone, 6 marks 6 7
```

การท่องจะเป็น BFS หรือ DFS ก็ได้ สำหรับคำถาม "จุดไหนอยู่ด้วยกัน" ลำดับไม่สำคัญ **stack ที่เขียนเอง** (`vector<int>`) คือ DFS ที่ปลอดภัย: recursion บนเส้นทาง 100 000 จุดจะทำให้ call stack ล้น

ระหว่างท่องส่วนประกอบหนึ่ง ยัง**เก็บข้อเท็จจริง**เกี่ยวกับมันได้ด้วย: ขนาด ผลรวม degree ทุกจุดมี degree ≤ 2 ไหม ทุกทางออกเชื่อมไหม ข้อเท็จจริงเหล่านี้ตอบคำถามเรื่องรูปร่างของส่วนประกอบ

| คำถามเกี่ยวกับส่วนประกอบ | ข้อเท็จจริงที่เก็บ | การทดสอบ |
|---|---|---|
| เป็นเส้นทาง (เส้นตรง) ไหม | จำนวนจุด degree สูงสุด ผลรวม degree | degree สูงสุด ≤ 2 และเส้น = จุด − 1 |
| เป็นวงไหม | ทุกจุดมีทางออกที่เชื่อม 2 ทาง | ทุกทางออกเชื่อม |
| มีกี่บริเวณ / ต้องใช้กี่สี | ไม่ต้องเก็บ: นับจำนวนครั้งที่เริ่ม | |
| จุดไหนอยู่บนวงเดียว | degree | ลอกจุด degree 1 ออกจนไม่เหลือ |

## ทำไมถึงถูก

:::proof หนึ่งการเริ่มต่อหนึ่งส่วนประกอบ
การท่องจาก s ทำเครื่องหมายจุดที่ไปถึงได้จาก s พอดี ซึ่งคือส่วนประกอบของ s เมื่อการไล่ดูถึงจุดที่ไม่มีเครื่องหมาย แปลว่าไม่มีการท่องก่อนหน้าไปถึง จึงอยู่ในส่วนประกอบที่ยังไม่เคยเห็น: นับแล้วทำเครื่องหมาย ทุกจุดถูกทำเครื่องหมายครั้งเดียว และทุกเส้นถูกดูสองครั้ง: O(n + m)
:::

เทคนิคผลรวม degree: ทุกเส้นถูกนับจากปลายทั้งสอง **จำนวนเส้น = ผลรวม degree / 2** ส่วนประกอบที่เชื่อมกันและมีเส้น = จุด − 1 คือต้นไม้ ต้นไม้ที่ทุก degree ≤ 2 คือเส้นทาง

## รูปแบบโค้ด

```cpp
// ① the graph and a visited mark
vector<vector<int>> neighbors(n);
vector<bool> visited(n, false);
int components = 0;
vector<int> stack;
// ② every vertex not visited yet starts a new component
for (int start = 0; start < n; start++) {
    if (visited[start]) continue;
    components++;
    visited[start] = true;
    stack.push_back(start);
    // ③ explicit-stack DFS over the component (mark when pushing)
    while (!stack.empty()) {
        int node = stack.back();
        stack.pop_back();
        // ④ collect facts about this component here (size, degrees, exits)
        for (int next : neighbors[node])
            if (!visited[next]) { visited[next] = true; stack.push_back(next); }
    }
}
// ⑤ the answer: the count, or a count of components that passed the test
```

## แผนที่

| ขั้น | โจทย์ | ① กราฟ | ④ ข้อเท็จจริงต่อส่วนประกอบ | ⑤ คำตอบ |
|---|---|---|---|---|
| 1 | a60a_q3_component | รายการประชิด | ไม่มี | จำนวนส่วนประกอบ |
| 2 | 69_AGWARM | ตาราง กำแพงเก็บเป็นบิต | ไม่มี | จำนวนบริเวณ (สี) |
| 3 | a62_q2a_line_graph | รายการประชิด | จำนวนจุด ผลรวม degree degree สูงสุด ≤ 2 | ส่วนประกอบที่เป็นเส้นทาง |
| 4 | da66_f2_grid_loop | ตาราง ถนนแต่ละแบบมี 2 ทางออก | ขนาด ทุกทางออกเชื่อมไหม | จำนวนวงและวงที่ยาวที่สุด |
| 5 | a59_q3_cycle | รายการ + degree | (ลอกใบแทน DFS) | ขนาดของวงเดียว |

## ไล่ทีละข้อ

{{prob:a60a_q3_component}}

**รูปแบบตรงตัว** ไล่โหนด 1..v โหนดที่ยังไม่ถูกเยี่ยมคือส่วนประกอบใหม่: นับ แล้วรัน DFS หนึ่งครั้งด้วย stack ที่เขียนเองเพื่อทำเครื่องหมายที่เหลือ

- ① `neighbors`, `visited`
- ② `start = 1..v`: โหนดที่ยังไม่ถูกเยี่ยมเปิดส่วนประกอบใหม่
- ③ pop โหนด แล้ว push เพื่อนบ้านที่ยังไม่ถูกเยี่ยม
- ⑤ `components`

{{map:a60a_q3_component 1=5-6,14-22 2=24-33 3=34-44 5=46}}

{{prob:69_AGWARM}}

**ใหม่: กราฟคือตารางที่มีกำแพง** ช่องข้างเคียงสองช่องเชื่อมกันเว้นแต่มีกำแพงกั้น กำแพงแต่ละอันเก็บครั้งเดียว: บิต 1 ของช่องคือกำแพงด้านบน บิต 2 คือกำแพงด้านขวา กำแพง**ด้านล่าง**ของช่องจึงเป็นบิต 1 ของช่องข้างล่าง และกำแพง**ด้านซ้าย**คือบิต 2 ของช่องทางซ้าย แต่ละบริเวณต้องใช้สีของตัวเอง คำตอบจึงเป็นจำนวนส่วนประกอบ

- ① `border[row][col]` กับ `WALL_TOP`, `WALL_RIGHT`
- ② ทุกช่องที่ยังไม่ลงสีตามลำดับการอ่านเริ่มบริเวณใหม่
- ③ stack ที่เขียนเอง สี่ทิศ แต่ละทิศตรวจบิตที่ถูกของช่องที่ถูก
- ⑤ `colors`

{{map:69_AGWARM 1=5,13-21 2=22-31 3=32-45 5=48}}

{{prob:a62_q2a_line_graph}}

**ใหม่: เก็บข้อเท็จจริงระหว่างท่อง** ส่วนประกอบเป็นเส้นตรงพอดีเมื่อทุก degree ≤ 2 และไม่มีวง คือเส้น = จุด − 1 DFS นับจุดและรวม degree จำนวนเส้นคือผลรวม degree / 2

- ① `neighbors`
- ② โหนดที่ยังไม่ถูกเยี่ยมเปิดส่วนประกอบใหม่ พร้อมตัวนับใหม่
- ③ DFS ด้วย stack ที่เขียนเอง
- ④ `nodes++`, `degreeSum += degree`, `degreesOk` ถ้าทุก degree ≤ 2 แล้วทดสอบ
- ⑤ `lineComponents`

{{map:a62_q2a_line_graph 1=11-18 2=24-29,32-33 3=34-38,42-46 4=30-31,39-41,48-49 5=51}}

{{prob:da66_f2_grid_loop}}

**ใหม่: กราฟแฝงที่ต้องตรวจสองทาง** ช่องสองช่องเชื่อมกันเมื่อ**ทั้งคู่**เปิดเข้าหากัน ทุกช่องมีสองทางออก ทุกช่องจึงเชื่อมได้ไม่เกินสองทาง: ส่วนประกอบเป็นเส้นทางหรือวง เป็นวงพอดีเมื่อทุกทางออกของทุกช่องเชื่อมกัน

- ① `EXITS[type]`, `opensTo`
- ② ทุกช่องที่ยังไม่ถูกเยี่ยมเปิดส่วนประกอบใหม่
- ③ stack ที่เขียนเอง ตามสองทางออกของช่อง
- ④ `cells++` ทางออกที่ไม่เชื่อมกลับทำให้เป็นเส้นทาง วงอัปเดตจำนวนและความยาวสูงสุด
- ⑤ `0` หรือจำนวนวงกับวงที่ยาวที่สุด

{{map:da66_f2_grid_loop 1=5-16,28-30 2=36-41,44-45 3=46-49,51-58,63-66 4=42-43,50,59-62,69-72 5=74-75}}

{{prob:a59_q3_cycle}}

**ใหม่: การท่องอีกแบบ ด้วยการลอก** n โหนดและ n เส้นในกราฟที่เชื่อมกันหมดแปลว่ามีวงพอดีหนึ่งวง และมีต้นไม้ห้อยอยู่ ใบ (degree 1) อยู่บนวงไม่ได้ การลบใบอาจสร้างใบใหม่ ลอกต่อไปจนไม่มีใบเหลือ: ที่รอดคือวง stack ของใบทำหน้าที่แทน stack ของ DFS

- ① `neighbors`, `degree`
- ② ทุกใบของกราฟเดิม
- ③ pop ใบ ลบมัน เพื่อนบ้านที่ degree ลดเหลือ 1 กลายเป็นใบ
- ⑤ `remaining`: จำนวนโหนดบนวง

{{map:a59_q3_cycle 1=11-21 2=26-29 3=31-40 5=41-42}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **DFS แบบ recursive บนเส้นทางยาว** การเรียกซ้อน 10⁵ ชั้นทำให้ stack ล้นได้ ใช้ stack แบบ `vector` ที่เขียนเอง
- **ทำเครื่องหมายตอน pop** จุดหนึ่งจะถูก push ได้หลายครั้ง ทำเครื่องหมายตอน push
- **นับเส้นสองครั้ง** ผลรวม degree นับทุกเส้นจากทั้งสองปลาย: หารด้วย 2
- **การเชื่อมทางเดียวบนตาราง** ใน Grid Loop ถนนที่เปิดไปทางขวาจะเชื่อมก็ต่อเมื่อช่องข้างเคียงเปิดมาทางซ้าย
:::
