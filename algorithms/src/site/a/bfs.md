complexity: O(n + m) per BFS (a grid: O(rows × cols))
==== en
## How it works

Breadth-first search explores a graph **in rings of distance** around the start: first the start (distance 0), then all its neighbours (distance 1), then theirs (distance 2), and so on. A queue makes that order automatic: whatever was discovered first is expanded first.

```diagram
grid, S = start, # = wall                 distance written into each cell

  S . . #                                  0 1 2 #
  . # . .                                  1 # 3 4
  . . . #                                  2 3 4 #

queue (read -> ... <- write):  S | 1 1 | 2 2 | 3 3 | 4 4      layers in order
```

Two details make it correct and fast:

1. **Mark when you push**, not when you pop. A cell is pushed once, so the queue never holds duplicates.
2. A **vector with a read index** is the simplest queue: `push_back` appends at `write`, the loop reads at `read`. After the BFS, `queue[0..write)` is the visiting order and its size is the number of reached vertices.

Variants used by the problems:

| variant | how |
|---|---|
| multi-source | push **every** source at distance 0 before the loop |
| depth limit k | do not expand a vertex whose distance is k |
| layer by layer | remember `layerEnd = queue.size()` and finish one layer before the next |
| many starts | reset only the vertices this BFS touched |

## Why it is correct

:::proof The first visit is the shortest
The queue always holds vertices of distance d followed by vertices of distance d + 1, never anything else (induction: expanding a distance-d vertex only appends distance-(d + 1) vertices behind them). So vertices are discovered in non-decreasing distance, and the first time a vertex is discovered its distance is the smallest possible. Every vertex and edge is handled once: O(n + m).
:::

With **several sources**, imagine one extra vertex joined to every source by an edge: BFS from it gives every vertex its distance to the **nearest** source. Pushing all sources first is exactly that BFS, minus the extra vertex.

## The pattern

```cpp
// ① the graph (adjacency lists, or a grid with computed neighbours)
vector<vector<int>> neighbors(n);
// ② the sources: distance 0, already in the queue
vector<int> distance(n, -1), queue;
distance[start] = 0;
queue.push_back(start);
// ③ read moves forward while push_back appends: vertices come out by distance
for (size_t read = 0; read < queue.size(); read++) {
    int vertex = queue[read];
    // ④ every neighbour not discovered yet: mark it when pushing
    for (int next : neighbors[vertex])
        if (distance[next] == -1) {
            distance[next] = distance[vertex] + 1;
            queue.push_back(next);
        }
}
// ⑤ the answer: a distance, the number reached (queue.size()), or the order itself
```

## The map

| step | problem | ② sources | limit / stop | ⑤ answer |
|---|---|---|---|---|
| 1 | ex05m2_connection | each student in turn | do not expand at distance K | largest number reached |
| 2 | da68_f_k_connected_city | city 1 | stop when K cities are known | the first K of the order |
| 3 | ex05m1_cycle | every undiscovered vertex | | a discovered neighbour that is not the parent → cycle |
| 4 | a62_q2a_pandemic | **all** infected cells | do not expand at day T | number of cells reached |
| 5 | da67_f_border_extend | **all** land cells | do not expand at distance k | reached water becomes 2 |
| 6 | da66_f1_sea_bridge | **all** country-1 cells | stop at the first country-2 cell | the layer number + 1 |

## Problem by problem

{{prob:ex05m2_connection}}

**BFS with a depth limit, from every vertex.** "Friends of degree ≤ K" are the vertices at distance ≤ K. A BFS that does not expand vertices at distance K reaches exactly them, and the number reached is `write`. Running it from every student costs n BFS; resetting only the touched vertices keeps each one proportional to what it reached.

- ① `neighbors`, stored both ways
- ② the student at distance 0
- ③ `read` from 0 while `read < write`
- ④ skip expanding at distance k; push undiscovered friends with distance + 1
- ⑤ `best = max(best, write)`, then reset the touched vertices

{{map:ex05m2_connection 1=11-18 2=25-27 3=28-32 4=33-37 5=39-43}}

{{prob:da68_f_k_connected_city}}

**New: the order itself is the answer.** Every city in the BFS order (except the first) was discovered from a city **earlier** in the order. So any prefix of the order is connected on its own, and the first K cities are a valid answer. Stop as soon as K are known.

- ① `neighbors`
- ② city 1
- ③ `read` forward while fewer than k cities are known
- ④ push every undiscovered neighbour
- ⑤ print `order[0..k−1]`

{{map:da68_f_k_connected_city 1=11-18 2=25-29 3=30-33 4=34-38 5=41-42}}

{{prob:ex05m1_cycle}}

**New: what the BFS tree tells you.** Each vertex enters the BFS tree through exactly one edge, to its parent. If a vertex u sees a neighbour w that is already discovered and is not u's parent, the edge u–w is a second route between them: a cycle. The BFS restarts from every undiscovered vertex so every component is checked.

- ① `neighbors`, built per test
- ② every vertex not discovered yet roots a new BFS
- ③ the queue loop
- ④ undiscovered neighbour: set its parent, push
- ⑤ discovered and not the parent: return true

{{map:ex05m1_cycle 1=44-52 2=13-17 3=18-20 4=21-24 5=25-27,31}}

{{prob:a62_q2a_pandemic}}

**New: many sources, on a grid.** The day a province gets infected is its distance to the **nearest** infected province, so push every day-0 province first. The grid is a graph whose neighbours are computed (up, down, left, right), mountains are skipped, and nothing is expanded on day T.

- ① the grid as `cell[row * cols + col]`, the four steps
- ② every `1` at day 0
- ③ the queue loop; stop expanding at day T
- ④ four neighbours inside the grid, not a mountain, not yet infected
- ⑤ `queue.size()`: every cell that entered the queue is infected by day T

{{map:a62_q2a_pandemic 1=11-15,25 2=16-23 3=26-31 4=32-40 5=42-43}}

{{prob:da67_f_border_extend}}

**The same pattern, a different answer.** Every land cell is a source at distance 0; water reached within k steps is filled with 2. Only the output changes: the whole map, built in one string.

- ① grid, `distance`, four steps
- ② every land cell
- ③ the queue loop; stop expanding at distance k
- ④ unreached neighbour: distance + 1, becomes `2`, push
- ⑤ print the map

{{map:da67_f_border_extend 1=12-15,25 2=16-23 3=26-30 4=31-40 5=43-52}}

{{prob:da66_f1_sea_bridge}}

**New: BFS by layers, and a target set.** The cheapest road is a shortest path from **any** country-1 cell to **any** country-2 cell, counting cells. Push all country-1 cells (layer 1), then process one layer at a time with `layerEnd`; the first time a neighbour is a country-2 cell, the road has `length + 1` cells. Cells are marked `BLOCKED` when pushed.

- ① `cell` (one byte per cell, 25 million cells), `queue`
- ② every country-1 cell, pushed while reading
- ③ `length = 1, 2, …`, each layer from `read` to `layerEnd`
- ④ up to 4 neighbours; skip `BLOCKED`, otherwise mark and push
- ⑤ a country-2 neighbour: print `length + 1`

{{map:da66_f1_sea_bridge 1=15-19 2=28-32 3=37-46 4=47-55,60-62 5=56-59}}

## Traps

:::warn Mistakes that cost points
- **Marking when popping.** A vertex can then be pushed many times; on a big grid the queue explodes.
- **Expanding past the limit.** Check the distance **before** expanding (Pandemic: a cell infected on day T must not infect its neighbours).
- **Resetting the whole array for every start.** In Connection that is O(n²); reset only `queue[0..write)`.
- **Recursion on huge graphs.** BFS is iterative by nature; a recursive DFS on 25 million cells overflows the stack.
:::
==== th
## ทำงานอย่างไร

BFS สำรวจกราฟ**เป็นวงตามระยะ**รอบจุดเริ่ม: จุดเริ่มก่อน (ระยะ 0) แล้วเพื่อนบ้านทั้งหมดของมัน (ระยะ 1) แล้วเพื่อนบ้านของเพื่อนบ้าน (ระยะ 2) ไปเรื่อย ๆ คิวทำให้ลำดับนี้เกิดเองอัตโนมัติ: อะไรถูกพบก่อนก็ถูกขยายก่อน

```diagram
grid, S = start, # = wall                 distance written into each cell

  S . . #                                  0 1 2 #
  . # . .                                  1 # 3 4
  . . . #                                  2 3 4 #

queue (read -> ... <- write):  S | 1 1 | 2 2 | 3 3 | 4 4      layers in order
```

รายละเอียดสองอย่างทำให้ถูกและเร็ว

1. **ทำเครื่องหมายตอน push** ไม่ใช่ตอน pop จุดหนึ่งถูก push ครั้งเดียว คิวจึงไม่มีตัวซ้ำ
2. **vector กับดัชนี read** คือคิวที่ง่ายที่สุด: `push_back` ต่อท้ายที่ `write` ลูปอ่านที่ `read` หลัง BFS เสร็จ `queue[0..write)` คือลำดับการเยี่ยม และขนาดของมันคือจำนวนจุดที่ไปถึง

รูปแบบย่อยที่โจทย์ใช้

| รูปแบบ | ทำอย่างไร |
|---|---|
| หลายต้นทาง | push ต้นทาง**ทุกจุด**ที่ระยะ 0 ก่อนเข้าลูป |
| จำกัดความลึก k | ไม่ขยายจุดที่มีระยะ k |
| ทีละชั้น | จำ `layerEnd = queue.size()` แล้วทำชั้นหนึ่งให้เสร็จก่อนชั้นถัดไป |
| เริ่มหลายครั้ง | รีเซ็ตเฉพาะจุดที่ BFS ครั้งนี้แตะ |

## ทำไมถึงถูก

:::proof การพบครั้งแรกคือระยะที่สั้นที่สุด
คิวมีจุดระยะ d ตามด้วยจุดระยะ d + 1 เสมอ ไม่มีอย่างอื่น (อุปนัย: การขยายจุดระยะ d ต่อท้ายเฉพาะจุดระยะ d + 1 ไว้ข้างหลัง) จุดจึงถูกพบตามระยะที่ไม่ลดลง และครั้งแรกที่จุดหนึ่งถูกพบ ระยะของมันคือค่าน้อยที่สุดที่เป็นไปได้ ทุกจุดและทุกเส้นถูกจัดการครั้งเดียว: O(n + m)
:::

เมื่อมี**หลายต้นทาง** ให้นึกถึงจุดพิเศษหนึ่งจุดที่ต่อเส้นไปยังทุกต้นทาง BFS จากจุดนั้นให้ระยะของทุกจุดถึงต้นทางที่**ใกล้ที่สุด** การ push ทุกต้นทางก่อนก็คือ BFS นั้นพอดี เพียงแต่ไม่มีจุดพิเศษ

## รูปแบบโค้ด

```cpp
// ① the graph (adjacency lists, or a grid with computed neighbours)
vector<vector<int>> neighbors(n);
// ② the sources: distance 0, already in the queue
vector<int> distance(n, -1), queue;
distance[start] = 0;
queue.push_back(start);
// ③ read moves forward while push_back appends: vertices come out by distance
for (size_t read = 0; read < queue.size(); read++) {
    int vertex = queue[read];
    // ④ every neighbour not discovered yet: mark it when pushing
    for (int next : neighbors[vertex])
        if (distance[next] == -1) {
            distance[next] = distance[vertex] + 1;
            queue.push_back(next);
        }
}
// ⑤ the answer: a distance, the number reached (queue.size()), or the order itself
```

## แผนที่

| ขั้น | โจทย์ | ② ต้นทาง | จำกัด / หยุด | ⑤ คำตอบ |
|---|---|---|---|---|
| 1 | ex05m2_connection | นักเรียนทีละคน | ไม่ขยายที่ระยะ K | จำนวนที่ไปถึงมากที่สุด |
| 2 | da68_f_k_connected_city | เมือง 1 | หยุดเมื่อรู้ K เมืองแล้ว | K ตัวแรกของลำดับ |
| 3 | ex05m1_cycle | ทุกจุดที่ยังไม่ถูกพบ | | เพื่อนบ้านที่พบแล้วและไม่ใช่พ่อ → มีวง |
| 4 | a62_q2a_pandemic | ช่องที่ติดเชื้อ**ทั้งหมด** | ไม่ขยายในวัน T | จำนวนช่องที่ไปถึง |
| 5 | da67_f_border_extend | ช่องแผ่นดิน**ทั้งหมด** | ไม่ขยายที่ระยะ k | น้ำที่ไปถึงกลายเป็น 2 |
| 6 | da66_f1_sea_bridge | ช่องประเทศ 1 **ทั้งหมด** | หยุดที่ช่องประเทศ 2 แรก | หมายเลขชั้น + 1 |

## ไล่ทีละข้อ

{{prob:ex05m2_connection}}

**BFS จำกัดความลึก จากทุกจุด** "เพื่อนระดับ ≤ K" คือจุดที่ระยะ ≤ K BFS ที่ไม่ขยายจุดระยะ K จะไปถึงจุดเหล่านั้นพอดี และจำนวนที่ไปถึงคือ `write` การรันจากนักเรียนทุกคนใช้ BFS n ครั้ง การรีเซ็ตเฉพาะจุดที่แตะทำให้แต่ละครั้งใช้เวลาตามจำนวนที่มันไปถึง

- ① `neighbors` เก็บสองทิศ
- ② นักเรียนคนนั้นที่ระยะ 0
- ③ `read` จาก 0 ขณะที่ `read < write`
- ④ ไม่ขยายที่ระยะ k push เพื่อนที่ยังไม่ถูกพบด้วยระยะ + 1
- ⑤ `best = max(best, write)` แล้วรีเซ็ตจุดที่แตะ

{{map:ex05m2_connection 1=11-18 2=25-27 3=28-32 4=33-37 5=39-43}}

{{prob:da68_f_k_connected_city}}

**ใหม่: ลำดับนั่นเองคือคำตอบ** ทุกเมืองในลำดับ BFS (ยกเว้นเมืองแรก) ถูกพบจากเมืองที่อยู่**ก่อนหน้า**ในลำดับ ส่วนหน้าใด ๆ ของลำดับจึงเชื่อมกันเองได้ และ K เมืองแรกเป็นคำตอบที่ถูกต้อง หยุดทันทีเมื่อรู้ K เมือง

- ① `neighbors`
- ② เมือง 1
- ③ `read` เดินหน้าขณะที่รู้น้อยกว่า k เมือง
- ④ push เพื่อนบ้านทุกเมืองที่ยังไม่ถูกพบ
- ⑤ พิมพ์ `order[0..k−1]`

{{map:da68_f_k_connected_city 1=11-18 2=25-29 3=30-33 4=34-38 5=41-42}}

{{prob:ex05m1_cycle}}

**ใหม่: สิ่งที่ต้นไม้ BFS บอก** แต่ละจุดเข้าต้นไม้ BFS ผ่านเส้นเดียวพอดี คือเส้นไปยังพ่อ ถ้าจุด u เห็นเพื่อนบ้าน w ที่ถูกพบแล้วและไม่ใช่พ่อของ u เส้น u–w คือเส้นทางที่สองระหว่างทั้งคู่: มีวง BFS เริ่มใหม่จากทุกจุดที่ยังไม่ถูกพบ ทุกส่วนประกอบจึงถูกตรวจ

- ① `neighbors` สร้างใหม่ทุกชุดทดสอบ
- ② ทุกจุดที่ยังไม่ถูกพบเป็นรากของ BFS ใหม่
- ③ ลูปคิว
- ④ เพื่อนบ้านที่ยังไม่ถูกพบ: ตั้งพ่อ แล้ว push
- ⑤ พบแล้วและไม่ใช่พ่อ: คืน true

{{map:ex05m1_cycle 1=44-52 2=13-17 3=18-20 4=21-24 5=25-27,31}}

{{prob:a62_q2a_pandemic}}

**ใหม่: หลายต้นทาง บนตาราง** วันที่จังหวัดหนึ่งติดเชื้อคือระยะถึงจังหวัดที่ติดเชื้อ**ที่ใกล้ที่สุด** จึง push จังหวัดวัน 0 ทุกจังหวัดก่อน ตารางคือกราฟที่คำนวณเพื่อนบ้านเอง (บน ล่าง ซ้าย ขวา) ข้ามภูเขา และไม่ขยายในวัน T

- ① ตารางเป็น `cell[row * cols + col]` และก้าวสี่ทิศ
- ② ทุก `1` ที่วัน 0
- ③ ลูปคิว หยุดขยายในวัน T
- ④ เพื่อนบ้านสี่ทิศในตาราง ไม่ใช่ภูเขา ยังไม่ติดเชื้อ
- ⑤ `queue.size()`: ทุกช่องที่เข้าคิวติดเชื้อภายในวัน T

{{map:a62_q2a_pandemic 1=11-15,25 2=16-23 3=26-31 4=32-40 5=42-43}}

{{prob:da67_f_border_extend}}

**รูปแบบเดิม คำตอบต่าง** ทุกช่องแผ่นดินเป็นต้นทางระยะ 0 น้ำที่ไปถึงภายใน k ก้าวถูกเติมเป็น 2 เปลี่ยนแค่ผลลัพธ์: ทั้งแผนที่ สร้างในสตริงเดียว

- ① ตาราง `distance` และก้าวสี่ทิศ
- ② ทุกช่องแผ่นดิน
- ③ ลูปคิว หยุดขยายที่ระยะ k
- ④ เพื่อนบ้านที่ยังไม่ถึง: ระยะ + 1 กลายเป็น `2` แล้ว push
- ⑤ พิมพ์แผนที่

{{map:da67_f_border_extend 1=12-15,25 2=16-23 3=26-30 4=31-40 5=43-52}}

{{prob:da66_f1_sea_bridge}}

**ใหม่: BFS ทีละชั้น และเซตเป้าหมาย** ถนนที่ถูกที่สุดคือเส้นทางสั้นที่สุดจากช่องประเทศ 1 **ช่องใดก็ได้** ถึงช่องประเทศ 2 **ช่องใดก็ได้** นับเป็นจำนวนช่อง push ช่องประเทศ 1 ทั้งหมด (ชั้น 1) แล้วทำทีละชั้นด้วย `layerEnd` ครั้งแรกที่เพื่อนบ้านเป็นประเทศ 2 ถนนยาว `length + 1` ช่อง ช่องถูกทำเครื่องหมาย `BLOCKED` ตอน push

- ① `cell` (ช่องละหนึ่งไบต์ 25 ล้านช่อง) และ `queue`
- ② ทุกช่องประเทศ 1 push ระหว่างอ่าน
- ③ `length = 1, 2, …` แต่ละชั้นจาก `read` ถึง `layerEnd`
- ④ เพื่อนบ้านไม่เกิน 4 ช่อง ข้าม `BLOCKED` ไม่งั้นทำเครื่องหมายแล้ว push
- ⑤ เพื่อนบ้านเป็นประเทศ 2: พิมพ์ `length + 1`

{{map:da66_f1_sea_bridge 1=15-19 2=28-32 3=37-46 4=47-55,60-62 5=56-59}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **ทำเครื่องหมายตอน pop** จุดหนึ่งจะถูก push ได้หลายครั้ง บนตารางใหญ่คิวจะระเบิด
- **ขยายเกินขีดจำกัด** ตรวจระยะ**ก่อน**ขยาย (Pandemic: ช่องที่ติดเชื้อวัน T ต้องไม่แพร่ต่อ)
- **รีเซ็ตทั้งอาร์เรย์ทุกครั้งที่เริ่ม** ใน Connection จะเป็น O(n²) รีเซ็ตเฉพาะ `queue[0..write)`
- **Recursion บนกราฟใหญ่** BFS เป็นแบบวนลูปโดยธรรมชาติ DFS แบบ recursive บน 25 ล้านช่องจะ stack overflow
:::
