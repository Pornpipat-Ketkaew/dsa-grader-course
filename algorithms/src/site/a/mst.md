complexity: Prim (array) O(n²); Kruskal O(m log m)
==== en
## How it works

A **minimum spanning tree** (MST) joins all n vertices with n − 1 edges of the smallest possible total weight. Two greedy algorithms build it:

```diagram
edges: A-B 1, B-C 2, A-C 3, C-D 4, B-D 5

Kruskal: edges by weight            Prim: grow one tree from A
  A-B 1  take   {A,B}                 tree {A}        cheapest way out: A-B 1
  B-C 2  take   {A,B,C}               tree {A,B}      cheapest way out: B-C 2
  A-C 3  skip   A, C already joined   tree {A,B,C}    cheapest way out: C-D 4
  C-D 4  take   {A,B,C,D}  done       tree {A,B,C,D}  done
  total = 1 + 2 + 4 = 7               total = 1 + 2 + 4 = 7
```

- **Kruskal:** sort the edges, take each one unless its two ends are already connected (that edge would close a cycle). A **union-find** (DSU) answers "already connected?" almost in O(1).
- **Prim:** grow one tree. Keep, for each outside vertex, its cheapest edge into the tree; repeatedly add the outside vertex with the cheapest one, then update its neighbours. On a **complete graph** (every pair is an edge) the plain array version, O(n²), is the best possible.

## Why it is correct

:::proof The cut property
Split the vertices into any two groups. The cheapest edge crossing between them belongs to some MST: if a tree did not use it, adding it makes a cycle, that cycle crosses the split a second time through an edge that is not cheaper, and swapping the two never makes the tree heavier.

Prim's choice is the cheapest edge from the tree to the rest; Kruskal's choice is the cheapest edge between two different components. Both are cheapest-crossing edges, so every step is safe.
:::

**Maximum** spanning tree: the same argument with "largest", so simply reverse every comparison (sort descending, pick the largest link).

## The pattern

```cpp
// ① the edges (Kruskal: sorted by weight)
sort(edges.begin(), edges.end(), byWeight);
// ② the tree so far: a union-find, every vertex its own component
for (int vertex = 0; vertex < n; vertex++) parent[vertex] = vertex;
long long total = 0;
// ③ the next candidate: edges in increasing weight
for (const Edge& edge : edges) {
    int rootA = findRoot(edge.a), rootB = findRoot(edge.b);
    if (rootA == rootB) continue;          // would close a cycle
    // ④ add it: join the two components
    parent[rootA] = rootB;
    total += edge.weight;
}
// ⑤ the answer: total (or the chosen edges)
```

Prim fills the same five parts: ② `cheapestLink[]` and `inTree[]`; ③ the outside vertex with the cheapest link; ④ mark it and update the links of the others.

## The map

| step | problem | algorithm | ① edges | twist |
|---|---|---|---|---|
| 1 | ex06e1_cable | Prim, array | full price matrix | none: the plain MST |
| 2 | a60a_q3_xor_road | Prim, array, **maximum** | computed: `code[x] ^ code[y]` | largest link, weights never stored |
| 3 | da68_f_internet_provider | Kruskal | sorted ascending | drop the K − 1 longest tree edges |
| 4 | 69_AG3 | Kruskal, **maximum** | lengths = hypotenuse, sorted descending | real numbers, 2 decimals |

## Problem by problem

{{prob:ex06e1_cable}}

**Prim on a complete graph.** Every pair of centres has a price, so there are about n²/2 edges. Then the array version of Prim, O(n²), beats any heap: each round scans the outside centres for the cheapest link, adds it, and lets its cables lower the links of the others.

- ① `cost[a][b]`, read as a triangle and mirrored
- ② `cheapestLink`, `inTree`, centre 0 starts free
- ③ the outside centre with the smallest `cheapestLink`
- ④ add it to the tree, update the others through its cables
- ⑤ `total`

{{map:ex06e1_cable 1=11-18 2=20-27 3=28-33 4=34-38 5=40}}

{{prob:a60a_q3_xor_road}}

**New: maximum tree, computed weights.** The beauty of a road is `code[x] XOR code[y]`, and we want the **largest** total. Prim with every comparison reversed: pick the largest link, keep the larger value. The n² weights are never stored, each one is a single XOR when needed. The total exceeds 32 bits.

- ① `code[]`; weights computed on the fly
- ② `bestLink` (−1 = none yet), `inTree`, 64-bit `total`
- ③ the outside district with the **largest** link
- ④ add it, update links with `code[next] ^ code[district]`
- ⑤ `total`

{{map:a60a_q3_xor_road 1=11-13,15-18 2=19-22 3=23-28 4=29-35 5=37}}

{{prob:da68_f_internet_provider}}

**New: Kruskal, then cut.** K modems connect K separate pieces for free, which replaces K − 1 cables. Removing k edges from a tree leaves k + 1 pieces, and the cheapest forest with K pieces is the MST without its K − 1 **longest** edges. Kruskal adds edges in increasing length, so they are already in order: keep all but the last K − 1.

- ① `routes`, sorted by length
- ② `parent[]` and `findRoot` with path halving
- ③ routes in increasing length, skip one whose ends share a root
- ④ join the roots, record the length
- ⑤ sum all but the K − 1 longest, times the price per meter

{{map:da68_f_internet_provider 1=6-8,27-30 2=10-19,33-36 3=37-40 4=41-42 5=45-51}}

{{prob:69_AG3}}

**New: maximum Kruskal with real lengths.** A zipline runs along the slope, so its length is the hypotenuse of the ground distance and the height difference. We want the **longest** total wire: Kruskal with the edges sorted in **decreasing** length.

- ① `lines`, length = √(ground² + rise²), sorted descending
- ② `parent[]` and `findRoot`, `wire = 0`
- ③ lines from longest, skip one that closes a loop
- ④ join the roots, add the length
- ⑤ `wire` with 2 decimals

{{map:69_AG3 1=8-11,30-43 2=13-22,45-48 3=49-52 4=53-54 5=56}}

## Traps

:::warn Mistakes that cost points
- **Heap Prim on a complete graph.** It pushes n² entries; the O(n²) array version is simpler and faster.
- **Union-find without path compression.** A long chain makes `findRoot` O(n) each time; path halving keeps it near O(1).
- **Joining the vertices instead of the roots.** Always `parent[rootA] = rootB`, never `parent[a] = b`.
- **Overflow of the total.** n − 1 edges of up to 2³⁰ need 64 bits.
- **Integer lengths.** `ground * ground` overflows `int` and `sqrt` of an int square loses the fraction; use `double`.
:::
==== th
## ทำงานอย่างไร

**ต้นไม้แผ่ทั่วน้อยที่สุด** (MST) เชื่อมทั้ง n จุดด้วยเส้น n − 1 เส้นที่น้ำหนักรวมน้อยที่สุดเท่าที่เป็นไปได้ อัลกอริทึมแบบ greedy สองตัวสร้างมันได้

```diagram
edges: A-B 1, B-C 2, A-C 3, C-D 4, B-D 5

Kruskal: edges by weight            Prim: grow one tree from A
  A-B 1  take   {A,B}                 tree {A}        cheapest way out: A-B 1
  B-C 2  take   {A,B,C}               tree {A,B}      cheapest way out: B-C 2
  A-C 3  skip   A, C already joined   tree {A,B,C}    cheapest way out: C-D 4
  C-D 4  take   {A,B,C,D}  done       tree {A,B,C,D}  done
  total = 1 + 2 + 4 = 7               total = 1 + 2 + 4 = 7
```

- **Kruskal:** เรียงเส้น แล้วหยิบทีละเส้น ยกเว้นเส้นที่ปลายทั้งสองเชื่อมกันอยู่แล้ว (เส้นนั้นจะปิดเป็นวง) **union-find** (DSU) ตอบ "เชื่อมกันแล้วหรือยัง" ได้เกือบ O(1)
- **Prim:** ปลูกต้นไม้ต้นเดียว เก็บเส้นที่ถูกที่สุดเข้าต้นไม้ของแต่ละจุดข้างนอก เพิ่มจุดข้างนอกที่เส้นถูกที่สุดซ้ำ ๆ แล้วอัปเดตเพื่อนบ้านของมัน บน**กราฟสมบูรณ์** (ทุกคู่มีเส้น) แบบอาร์เรย์ธรรมดา O(n²) ดีที่สุดแล้ว

## ทำไมถึงถูก

:::proof สมบัติของรอยตัด
แบ่งจุดเป็นสองกลุ่มแบบใดก็ได้ เส้นที่ถูกที่สุดที่ข้ามระหว่างสองกลุ่มอยู่ใน MST สักต้นเสมอ ถ้าต้นไม้ไม่ใช้มัน การเพิ่มมันเข้าไปทำให้เกิดวง วงนั้นข้ามรอยแบ่งอีกครั้งผ่านเส้นที่ไม่ถูกกว่า และการสลับสองเส้นนั้นไม่ทำให้ต้นไม้หนักขึ้นเลย

ตัวเลือกของ Prim คือเส้นที่ถูกที่สุดจากต้นไม้ไปส่วนที่เหลือ ตัวเลือกของ Kruskal คือเส้นที่ถูกที่สุดระหว่างสองกลุ่มที่ต่างกัน ทั้งคู่เป็นเส้นข้ามที่ถูกที่สุด ทุกขั้นจึงปลอดภัย
:::

ต้นไม้แผ่ทั่ว**มากที่สุด**: เหตุผลเดียวกันกับ "มากที่สุด" แค่กลับทุกการเปรียบเทียบ (เรียงจากมากไปน้อย เลือกเส้นที่ใหญ่ที่สุด)

## รูปแบบโค้ด

```cpp
// ① the edges (Kruskal: sorted by weight)
sort(edges.begin(), edges.end(), byWeight);
// ② the tree so far: a union-find, every vertex its own component
for (int vertex = 0; vertex < n; vertex++) parent[vertex] = vertex;
long long total = 0;
// ③ the next candidate: edges in increasing weight
for (const Edge& edge : edges) {
    int rootA = findRoot(edge.a), rootB = findRoot(edge.b);
    if (rootA == rootB) continue;          // would close a cycle
    // ④ add it: join the two components
    parent[rootA] = rootB;
    total += edge.weight;
}
// ⑤ the answer: total (or the chosen edges)
```

Prim เติมห้าส่วนเดียวกัน: ② `cheapestLink[]` และ `inTree[]` ③ จุดข้างนอกที่เส้นเชื่อมถูกที่สุด ④ ทำเครื่องหมายแล้วอัปเดตเส้นเชื่อมของจุดอื่น

## แผนที่

| ขั้น | โจทย์ | อัลกอริทึม | ① เส้น | จุดพลิก |
|---|---|---|---|---|
| 1 | ex06e1_cable | Prim แบบอาร์เรย์ | เมทริกซ์ราคาเต็ม | ไม่มี: MST ธรรมดา |
| 2 | a60a_q3_xor_road | Prim แบบอาร์เรย์ **มากที่สุด** | คำนวณ: `code[x] ^ code[y]` | เส้นเชื่อมที่ใหญ่ที่สุด ไม่เก็บน้ำหนัก |
| 3 | da68_f_internet_provider | Kruskal | เรียงจากน้อยไปมาก | ตัดเส้นที่ยาวที่สุด K − 1 เส้นของต้นไม้ |
| 4 | 69_AG3 | Kruskal **มากที่สุด** | ความยาว = ด้านตรงข้ามมุมฉาก เรียงจากมากไปน้อย | จำนวนจริง ทศนิยม 2 ตำแหน่ง |

## ไล่ทีละข้อ

{{prob:ex06e1_cable}}

**Prim บนกราฟสมบูรณ์** ทุกคู่ศูนย์มีราคา จึงมีเส้นราว n²/2 เส้น Prim แบบอาร์เรย์ O(n²) จึงชนะ heap ทุกแบบ: แต่ละรอบไล่ศูนย์ข้างนอกหาเส้นเชื่อมที่ถูกที่สุด เพิ่มเข้าไป แล้วให้สายเคเบิลของมันลดเส้นเชื่อมของศูนย์อื่น

- ① `cost[a][b]` อ่านเป็นสามเหลี่ยมแล้วสะท้อน
- ② `cheapestLink`, `inTree` ศูนย์ 0 เริ่มฟรี
- ③ ศูนย์ข้างนอกที่ `cheapestLink` น้อยที่สุด
- ④ เพิ่มเข้าต้นไม้ อัปเดตศูนย์อื่นผ่านสายของมัน
- ⑤ `total`

{{map:ex06e1_cable 1=11-18 2=20-27 3=28-33 4=34-38 5=40}}

{{prob:a60a_q3_xor_road}}

**ใหม่: ต้นไม้มากที่สุด น้ำหนักคำนวณเอา** ความสวยของถนนคือ `code[x] XOR code[y]` และเราต้องการผลรวม**มากที่สุด** Prim ที่กลับทุกการเปรียบเทียบ: เลือกเส้นเชื่อมที่ใหญ่ที่สุด เก็บค่าที่ใหญ่กว่า ไม่เก็บน้ำหนัก n² ค่าเลย แต่ละค่าคือ XOR ครั้งเดียวเมื่อต้องใช้ ผลรวมเกิน 32 บิต

- ① `code[]` น้ำหนักคำนวณระหว่างทาง
- ② `bestLink` (−1 = ยังไม่มี), `inTree`, `total` 64 บิต
- ③ เขตข้างนอกที่เส้นเชื่อม**ใหญ่ที่สุด**
- ④ เพิ่มเข้าไป อัปเดตเส้นเชื่อมด้วย `code[next] ^ code[district]`
- ⑤ `total`

{{map:a60a_q3_xor_road 1=11-13,15-18 2=19-22 3=23-28 4=29-35 5=37}}

{{prob:da68_f_internet_provider}}

**ใหม่: Kruskal แล้วตัด** โมเด็ม K ตัวเชื่อม K ชิ้นที่แยกกันได้ฟรี ซึ่งแทนสายเคเบิล K − 1 เส้น การเอาเส้นออก k เส้นจากต้นไม้เหลือ k + 1 ชิ้น และป่าที่ถูกที่สุดที่มี K ชิ้นคือ MST ที่ไม่มีเส้นที่**ยาวที่สุด** K − 1 เส้น Kruskal เพิ่มเส้นตามความยาวจากน้อยไปมาก เส้นจึงเรียงอยู่แล้ว: เก็บทั้งหมดยกเว้น K − 1 เส้นสุดท้าย

- ① `routes` เรียงตามความยาว
- ② `parent[]` และ `findRoot` แบบ path halving
- ③ เส้นทางจากสั้นไปยาว ข้ามเส้นที่ปลายมีรากเดียวกัน
- ④ เชื่อมราก บันทึกความยาว
- ⑤ รวมทุกเส้นยกเว้น K − 1 เส้นที่ยาวที่สุด คูณราคาต่อเมตร

{{map:da68_f_internet_provider 1=6-8,27-30 2=10-19,33-36 3=37-40 4=41-42 5=45-51}}

{{prob:69_AG3}}

**ใหม่: Kruskal มากที่สุดกับความยาวจริง** สายซิปไลน์วิ่งตามแนวลาด ความยาวจึงเป็นด้านตรงข้ามมุมฉากของระยะบนพื้นกับความต่างของความสูง เราต้องการสายรวม**ยาวที่สุด**: Kruskal ที่เรียงเส้นจาก**ยาวไปสั้น**

- ① `lines` ความยาว = √(ground² + rise²) เรียงจากมากไปน้อย
- ② `parent[]` และ `findRoot`, `wire = 0`
- ③ เส้นจากยาวที่สุด ข้ามเส้นที่ปิดเป็นวง
- ④ เชื่อมราก บวกความยาว
- ⑤ `wire` ทศนิยม 2 ตำแหน่ง

{{map:69_AG3 1=8-11,30-43 2=13-22,45-48 3=49-52 4=53-54 5=56}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **ใช้ Prim แบบ heap บนกราฟสมบูรณ์** มันใส่ n² รายการ แบบอาร์เรย์ O(n²) ง่ายกว่าและเร็วกว่า
- **union-find ที่ไม่บีบเส้นทาง** สายยาว ๆ ทำให้ `findRoot` เป็น O(n) ทุกครั้ง path halving ทำให้เกือบ O(1)
- **เชื่อมจุดแทนที่จะเชื่อมราก** ต้อง `parent[rootA] = rootB` เสมอ ไม่ใช่ `parent[a] = b`
- **ผลรวมล้น** n − 1 เส้นที่ค่าถึง 2³⁰ ต้องใช้ 64 บิต
- **ความยาวเป็นจำนวนเต็ม** `ground * ground` ล้น `int` ได้ และ `sqrt` ของจำนวนเต็มต้องได้ทศนิยม ให้ใช้ `double`
:::
