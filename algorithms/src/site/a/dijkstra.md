complexity: O(n²) with an array (dense graphs), O((n + m) log n) with a heap (sparse graphs)
==== en
## How it works

Dijkstra finds the shortest distance from a start to every vertex when **no edge is negative**. It is BFS with weights: instead of "the next ring", always settle **the closest vertex not settled yet**.

```diagram
        A --4-- B                 settle   distance after relaxing its edges
        |       |                 A (0)    A 0   B 4   C 1   D ∞
        1       1                 C (1)    A 0   B 4   C 1   D 3      C-D: 1 + 2 = 3
        |       |                 D (3)    A 0   B 4   C 1   D 3      D-B: 3 + 1 = 4, not better
        C --2-- D                 B (4)    done: every distance is final
```

Each round:

1. pick the unsettled vertex u with the smallest tentative distance, and settle it;
2. **relax** every edge u → v: if `distance[u] + w < distance[v]`, improve `distance[v]`.

Picking the closest vertex has two implementations:

| graph | pick the closest by | cost |
|---|---|---|
| dense (an adjacency matrix, m close to n²) | scanning an array | O(n²) |
| sparse (lists, m much smaller than n²) | a min-heap of (distance, vertex) with **lazy deletion**: skip entries that are older than the current distance | O((n + m) log n) |

## Why it is correct

:::proof The closest unsettled vertex is final
Let u be the unsettled vertex with the smallest tentative distance d. Any other path to u must leave the settled set at some edge into an unsettled vertex x, and already reaches x with at least `distance[x] ≥ d`. Edges are not negative, so the rest of that path cannot make it shorter than d. So d is final. By induction every settled distance is correct.
:::

This is exactly why a **negative** edge breaks Dijkstra: the rest of a path could make it shorter after all. Use [Bellman–Ford](alg-bellman-floyd.html) then.

Many problems become Dijkstra after **modelling**: put a vertex weight on the edge that enters it, start from several sources at once, delete forbidden vertices, or add a state to the vertex (layered graph).

## The pattern

```cpp
// ① the graph with non-negative weights
vector<vector<pair<int, int>>> edges(n);          // edges[u] = (v, weight)
// ② distances: start at 0, every other vertex unreached
vector<long long> distance(n, UNREACHED);
priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> heap;
distance[start] = 0;
heap.push({0, start});
while (!heap.empty()) {
    // ③ take the closest vertex; skip an outdated heap entry
    auto [dist, u] = heap.top();
    heap.pop();
    if (dist > distance[u]) continue;
    // ④ relax every edge out of it
    for (auto [v, weight] : edges[u])
        if (distance[v] == UNREACHED || dist + weight < distance[v]) {
            distance[v] = dist + weight;
            heap.push({distance[v], v});
        }
}
// ⑤ the answer: one distance, all of them, or the largest
```

## The map

| step | problem | ① graph and weight | ② sources | ③ version | ⑤ answer |
|---|---|---|---|---|---|
| 1 | a61_q2_farthest | matrix of road lengths | city 1 | array O(n²) | largest distance, or −1 |
| 2 | da66_f1_buffet_flight | flight a → b costs co[a] + ci[b] | airport 0 | array O(n²) | every distance |
| 3 | ex06e3_columbia | grid; entering a block costs its fee | top-left block | heap | the whole table |
| 4 | a58_q3_p3a_hacking | cables; entering a server costs c[server] | **all** first targets | heap | the largest fall time |
| 5 | da68_f2_closed_city | roads, closed cities removed | city 1 | heap, stop at N | distance to N |
| 6 | 69_AG4 | **states** (portals used, room) | (0, room 1) | heap on states | first exit state popped |

## Problem by problem

{{prob:a61_q2_farthest}}

**The array version.** The input is a full matrix, so each settled city has n candidate roads anyway: scanning for the closest city is O(n) per round and the total O(n²) is already optimal. The answer is the largest distance, or −1 if some city stays unreached.

- ① `roadLength[from][to]` (−1 = no road)
- ② `distance[0] = 0`, others `UNREACHED`
- ③ every round: scan for the closest unfinalized city; stop when none is reachable
- ④ relax every road out of it
- ⑤ the largest distance, or −1

{{map:a61_q2_farthest 1=11-15 2=19-22 3=23-32 4=33-39 5=42-51}}

{{prob:da66_f1_buffet_flight}}

**New: build the weight.** A flight a → b always costs `takeoffFee[a] + landingFee[b]`, whatever happened before, so that number **is** the edge weight. All weights are positive; with up to n² flights the array version is the right one.

- ① the fees, `hasFlight[from][to]`
- ② `cost[0] = 0`
- ③ scan for the cheapest unfinalized airport
- ④ relax every flight, weight `takeoffFee[cheapest] + landingFee[next]`
- ⑤ every `cost`, −1 where unreachable

{{map:da66_f1_buffet_flight 1=11-23 2=28-31 3=32-41 4=42-47 5=50-51}}

{{prob:ex06e3_columbia}}

**New: the heap version, on a grid.** Entering block v costs `fee[v]`, so every edge u → v weighs `fee[v] ≥ 0`. A grid is sparse (4 edges per cell), so use a min-heap. An entry whose cost is larger than the stored cost is outdated: skip it (lazy deletion).

- ① `fee[]` and the four steps
- ② `cost[0] = 0`, pushed
- ③ pop the smallest; skip if outdated
- ④ four neighbours: `through = costHere + fee[next]`
- ⑤ the table of costs

{{map:ex06e3_columbia 1=13-15,17-18,25 2=19-24 3=26-31 4=32-42 5=45-48}}

{{prob:a58_q3_p3a_hacking}}

**New: weights on vertices, and many sources.** A server falls at (the time its attacker fell) + c[server]: the weight is on the vertex being **entered**. All k first targets start at the same time, so they all go into the heap at once with time c[target]. The network is fully hacked when the **last** server falls: the largest distance.

- ① `hackTime[]`, `neighbors`
- ② every first target: `hackedAt = hackTime`, pushed
- ③ pop in order of falling; skip outdated entries
- ④ `fallsAt = time + hackTime[next]`
- ⑤ the maximum of `hackedAt`

{{map:a58_q3_p3a_hacking 1=16-26 2=32-38 3=39-43 4=44-50 5=53-56}}

{{prob:da68_f2_closed_city}}

**New: change the graph, not the algorithm.** "Never pass through a closed city" means those cities and their roads are simply not in the graph: skip them while reading. Then plain Dijkstra from city 1; city N is final when it is popped, so stop there.

- ① `roads`, without any road touching a closed city
- ② `distance[1] = 0`
- ③ pop; skip outdated; stop when city N is popped
- ④ relax every road
- ⑤ `distance[n]` (−1 if unreachable)

{{map:da68_f2_closed_city 1=13-29 2=32-36 3=37-42 4=43-49 5=51}}

{{prob:69_AG4}}

**New: a layered graph.** Where you can go next depends on the room **and** on how many portal shots are left, so the vertex is the pair (used, room): K + 1 copies of the map. A tunnel gives two edges: walk it (same layer, its time) or shoot through it (next layer, time 0). Dijkstra on the states; the first exit state popped is the answer.

- ① `tunnels`; the states (used, room)
- ② `best[0][1] = 0`, pushed
- ③ pop the smallest state; skip if outdated
- ④ `relax(used, next, time + t)` and, if a shot is left, `relax(used + 1, next, time)`
- ⑤ the first popped state in room N

{{map:69_AG4 1=14-21,23-25 2=26-32 3=33-37 4=42-51 5=38-41,53}}

## Traps

:::warn Mistakes that cost points
- **A negative edge.** Dijkstra's proof needs non-negative weights; with a negative edge the answer can be wrong.
- **Forgetting the outdated-entry check.** Without it the same vertex is expanded many times; correct but often too slow.
- **`int` distances.** Sums of many lengths overflow 2³¹; use `long long`.
- **The heap is a max-heap by default.** Use `greater<>` (or push negated distances).
- **The heap version on a dense matrix.** O(n² log n) is slower than the simple O(n²) array version there.
:::
==== th
## ทำงานอย่างไร

Dijkstra หาระยะที่สั้นที่สุดจากจุดเริ่มไปทุกจุด เมื่อ**ไม่มีเส้นที่ติดลบ** มันคือ BFS ที่มีน้ำหนัก: แทนที่จะเป็น "วงถัดไป" ให้ยืนยัน**จุดที่ใกล้ที่สุดที่ยังไม่ถูกยืนยัน**เสมอ

```diagram
        A --4-- B                 settle   distance after relaxing its edges
        |       |                 A (0)    A 0   B 4   C 1   D ∞
        1       1                 C (1)    A 0   B 4   C 1   D 3      C-D: 1 + 2 = 3
        |       |                 D (3)    A 0   B 4   C 1   D 3      D-B: 3 + 1 = 4, not better
        C --2-- D                 B (4)    done: every distance is final
```

แต่ละรอบ

1. เลือกจุด u ที่ยังไม่ถูกยืนยันที่มีระยะชั่วคราวน้อยที่สุด แล้วยืนยัน
2. **relax** ทุกเส้น u → v: ถ้า `distance[u] + w < distance[v]` ให้ปรับ `distance[v]`

การเลือกจุดที่ใกล้ที่สุดทำได้สองแบบ

| กราฟ | เลือกจุดที่ใกล้ที่สุดด้วย | ค่าใช้จ่าย |
|---|---|---|
| หนาแน่น (เมทริกซ์ประชิด m ใกล้ n²) | ไล่ดูอาร์เรย์ | O(n²) |
| เบาบาง (รายการ m น้อยกว่า n² มาก) | min-heap ของ (ระยะ, จุด) แบบ**ลบขี้เกียจ**: ข้ามรายการที่เก่ากว่าระยะปัจจุบัน | O((n + m) log n) |

## ทำไมถึงถูก

:::proof จุดที่ใกล้ที่สุดที่ยังไม่ยืนยันคือค่าสุดท้าย
ให้ u เป็นจุดที่ยังไม่ยืนยันที่มีระยะชั่วคราวน้อยที่สุด d เส้นทางอื่นใดไป u ต้องออกจากเซตที่ยืนยันแล้วผ่านเส้นหนึ่งไปยังจุด x ที่ยังไม่ยืนยัน และไปถึง x ด้วยระยะอย่างน้อย `distance[x] ≥ d` แล้ว เส้นไม่ติดลบ ส่วนที่เหลือของเส้นทางนั้นจึงทำให้สั้นกว่า d ไม่ได้ d จึงเป็นค่าสุดท้าย โดยอุปนัย ทุกระยะที่ยืนยันแล้วถูกต้อง
:::

นี่คือเหตุผลที่เส้น**ติดลบ**ทำให้ Dijkstra พัง: ส่วนที่เหลือของเส้นทางอาจทำให้สั้นลงได้จริง ให้ใช้ [Bellman–Ford](alg-bellman-floyd.html) แทน

หลายโจทย์กลายเป็น Dijkstra หลัง**การสร้างแบบจำลอง**: ย้ายน้ำหนักของจุดไปไว้บนเส้นที่เข้าจุดนั้น เริ่มจากหลายต้นทางพร้อมกัน ลบจุดต้องห้าม หรือเพิ่มสถานะให้จุด (กราฟเป็นชั้น)

## รูปแบบโค้ด

```cpp
// ① the graph with non-negative weights
vector<vector<pair<int, int>>> edges(n);          // edges[u] = (v, weight)
// ② distances: start at 0, every other vertex unreached
vector<long long> distance(n, UNREACHED);
priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> heap;
distance[start] = 0;
heap.push({0, start});
while (!heap.empty()) {
    // ③ take the closest vertex; skip an outdated heap entry
    auto [dist, u] = heap.top();
    heap.pop();
    if (dist > distance[u]) continue;
    // ④ relax every edge out of it
    for (auto [v, weight] : edges[u])
        if (distance[v] == UNREACHED || dist + weight < distance[v]) {
            distance[v] = dist + weight;
            heap.push({distance[v], v});
        }
}
// ⑤ the answer: one distance, all of them, or the largest
```

## แผนที่

| ขั้น | โจทย์ | ① กราฟและน้ำหนัก | ② ต้นทาง | ③ แบบ | ⑤ คำตอบ |
|---|---|---|---|---|---|
| 1 | a61_q2_farthest | เมทริกซ์ความยาวถนน | เมือง 1 | อาร์เรย์ O(n²) | ระยะที่มากที่สุด หรือ −1 |
| 2 | da66_f1_buffet_flight | เที่ยวบิน a → b ราคา co[a] + ci[b] | สนามบิน 0 | อาร์เรย์ O(n²) | ทุกระยะ |
| 3 | ex06e3_columbia | ตาราง เข้าบล็อกเสียค่าของบล็อก | บล็อกซ้ายบน | heap | ทั้งตาราง |
| 4 | a58_q3_p3a_hacking | สายเคเบิล เข้าเซิร์ฟเวอร์เสีย c[server] | เป้าแรก**ทั้งหมด** | heap | เวลาล่มที่มากที่สุด |
| 5 | da68_f2_closed_city | ถนน ลบเมืองที่ปิด | เมือง 1 | heap หยุดที่ N | ระยะถึง N |
| 6 | 69_AG4 | **สถานะ** (จำนวนพอร์ทัลที่ใช้, ห้อง) | (0, ห้อง 1) | heap บนสถานะ | สถานะทางออกแรกที่ถูก pop |

## ไล่ทีละข้อ

{{prob:a61_q2_farthest}}

**แบบอาร์เรย์** ข้อมูลเข้าเป็นเมทริกซ์เต็ม แต่ละเมืองที่ยืนยันแล้วมีถนนที่เป็นไปได้ n เส้นอยู่แล้ว การไล่หาเมืองที่ใกล้ที่สุดใช้ O(n) ต่อรอบ รวม O(n²) จึงดีที่สุดแล้ว คำตอบคือระยะที่มากที่สุด หรือ −1 ถ้ามีเมืองที่ไปไม่ถึง

- ① `roadLength[from][to]` (−1 = ไม่มีถนน)
- ② `distance[0] = 0` ที่เหลือ `UNREACHED`
- ③ ทุกรอบ: ไล่หาเมืองที่ใกล้ที่สุดที่ยังไม่ยืนยัน หยุดเมื่อไม่มีเมืองที่ไปถึงได้
- ④ relax ทุกถนนที่ออกจากเมืองนั้น
- ⑤ ระยะที่มากที่สุด หรือ −1

{{map:a61_q2_farthest 1=11-15 2=19-22 3=23-32 4=33-39 5=42-51}}

{{prob:da66_f1_buffet_flight}}

**ใหม่: สร้างน้ำหนักเอง** เที่ยวบิน a → b ราคา `takeoffFee[a] + landingFee[b]` เสมอ ไม่ว่าก่อนหน้าจะเกิดอะไร ตัวเลขนั้น**คือ**น้ำหนักของเส้น ทุกน้ำหนักเป็นบวก และมีเที่ยวบินได้ถึง n² แบบอาร์เรย์จึงเหมาะ

- ① ค่าธรรมเนียม และ `hasFlight[from][to]`
- ② `cost[0] = 0`
- ③ ไล่หาสนามบินที่ถูกที่สุดที่ยังไม่ยืนยัน
- ④ relax ทุกเที่ยวบิน น้ำหนัก `takeoffFee[cheapest] + landingFee[next]`
- ⑤ `cost` ทุกตัว −1 ที่ไปไม่ถึง

{{map:da66_f1_buffet_flight 1=11-23 2=28-31 3=32-41 4=42-47 5=50-51}}

{{prob:ex06e3_columbia}}

**ใหม่: แบบ heap บนตาราง** การเข้าบล็อก v เสีย `fee[v]` ทุกเส้น u → v จึงหนัก `fee[v] ≥ 0` ตารางเป็นกราฟเบาบาง (4 เส้นต่อช่อง) จึงใช้ min-heap รายการที่ราคามากกว่าราคาที่เก็บไว้คือรายการเก่า: ข้าม (ลบขี้เกียจ)

- ① `fee[]` และก้าวสี่ทิศ
- ② `cost[0] = 0` แล้ว push
- ③ pop ตัวที่น้อยที่สุด ข้ามถ้าเก่า
- ④ เพื่อนบ้านสี่ทิศ: `through = costHere + fee[next]`
- ⑤ ตารางราคา

{{map:ex06e3_columbia 1=13-15,17-18,25 2=19-24 3=26-31 4=32-42 5=45-48}}

{{prob:a58_q3_p3a_hacking}}

**ใหม่: น้ำหนักอยู่บนจุด และหลายต้นทาง** เซิร์ฟเวอร์ล่มที่ (เวลาที่ผู้โจมตีของมันล่ม) + c[server]: น้ำหนักอยู่บนจุดที่**ถูกเข้า** เป้าแรกทั้ง k ตัวเริ่มพร้อมกัน จึงใส่ heap พร้อมกันด้วยเวลา c[target] เครือข่ายถูกเจาะหมดเมื่อเซิร์ฟเวอร์**ตัวสุดท้าย**ล่ม: ระยะที่มากที่สุด

- ① `hackTime[]`, `neighbors`
- ② เป้าแรกทุกตัว: `hackedAt = hackTime` แล้ว push
- ③ pop ตามลำดับการล่ม ข้ามรายการเก่า
- ④ `fallsAt = time + hackTime[next]`
- ⑤ ค่ามากที่สุดของ `hackedAt`

{{map:a58_q3_p3a_hacking 1=16-26 2=32-38 3=39-43 4=44-50 5=53-56}}

{{prob:da68_f2_closed_city}}

**ใหม่: เปลี่ยนกราฟ ไม่ใช่อัลกอริทึม** "ห้ามผ่านเมืองที่ปิด" หมายความว่าเมืองเหล่านั้นและถนนของมันไม่อยู่ในกราฟเลย: ข้ามตั้งแต่ตอนอ่าน แล้ว Dijkstra ธรรมดาจากเมือง 1 เมือง N เป็นค่าสุดท้ายเมื่อถูก pop จึงหยุดตรงนั้น

- ① `roads` ไม่มีถนนที่แตะเมืองที่ปิด
- ② `distance[1] = 0`
- ③ pop ข้ามรายการเก่า หยุดเมื่อ pop เมือง N
- ④ relax ทุกถนน
- ⑤ `distance[n]` (−1 ถ้าไปไม่ถึง)

{{map:da68_f2_closed_city 1=13-29 2=32-36 3=37-42 4=43-49 5=51}}

{{prob:69_AG4}}

**ใหม่: กราฟเป็นชั้น** ไปต่อที่ไหนได้ขึ้นกับห้อง**และ**จำนวนนัดพอร์ทัลที่เหลือ จุดจึงเป็นคู่ (used, room): แผนที่ K + 1 ชุด อุโมงค์ให้สองเส้น: เดินผ่าน (ชั้นเดิม ใช้เวลาของมัน) หรือยิงพอร์ทัลทะลุ (ชั้นถัดไป เวลา 0) Dijkstra บนสถานะ สถานะทางออกแรกที่ถูก pop คือคำตอบ

- ① `tunnels` และสถานะ (used, room)
- ② `best[0][1] = 0` แล้ว push
- ③ pop สถานะที่น้อยที่สุด ข้ามถ้าเก่า
- ④ `relax(used, next, time + t)` และถ้ายังเหลือนัด `relax(used + 1, next, time)`
- ⑤ สถานะแรกที่ถูก pop ในห้อง N

{{map:69_AG4 1=14-21,23-25 2=26-32 3=33-37 4=42-51 5=38-41,53}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **เส้นติดลบ** การพิสูจน์ของ Dijkstra ต้องการน้ำหนักไม่ติดลบ ถ้ามีเส้นติดลบคำตอบอาจผิด
- **ลืมตรวจรายการเก่า** จุดเดิมจะถูกขยายหลายครั้ง ถูกแต่มักช้าเกิน
- **ระยะเป็น `int`** ผลรวมของความยาวหลายเส้น overflow 2³¹ ใช้ `long long`
- **heap เป็น max-heap โดยปริยาย** ใช้ `greater<>` (หรือ push ระยะติดลบ)
- **ใช้แบบ heap กับเมทริกซ์หนาแน่น** O(n² log n) ช้ากว่าแบบอาร์เรย์ O(n²) ธรรมดาในกรณีนั้น
:::
