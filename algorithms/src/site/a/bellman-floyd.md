complexity: Bellman–Ford O(n·m); Floyd–Warshall O(n³)
==== en
## How it works

Two shortest-path algorithms that **allow negative edges**, and that detect when "shortest" stops making sense (a negative cycle).

**Bellman–Ford** relaxes **every edge**, in rounds:

```diagram
edges: s->a 4, s->b 2, b->a -3, a->t 1           distance after each round
                                                 round   s   a    b   t
         4                                       start   0   ∞    ∞   ∞
    s ------> a --1--> t                         1       0   4    2   ∞    (order: s->a, s->b, b->a, a->t)
    |       ^                                            0  -1    2   0    b->a improves a, then a->t
    2      -3                                    2       0  -1    2   0    nothing changes: stop
    v     /
    b ---+
```

After round r, every shortest path that uses **at most r edges** is known. A shortest path visits each vertex at most once, so it has at most n − 1 edges: **n − 1 rounds are enough**. If a round still improves something after that, some cycle keeps making paths shorter: a **negative cycle**. A round that changes nothing means everything is final: stop early.

**Floyd–Warshall** computes **all pairs** at once, by allowing one more stop-over per phase:

```cpp
for (int via = 0; via < n; via++)          // phase: stop-overs may now be 0..via
    for (int from = 0; from < n; from++)
        for (int to = 0; to < n; to++)
            cost[from][to] = min(cost[from][to], cost[from][via] + cost[via][to]);
```

After phase `via`, `cost[a][b]` is the cheapest route whose stop-overs all lie in 0..via.

## Why it is correct

:::proof Paths with few edges, paths with few stop-overs
- **Bellman–Ford:** by induction on r. A shortest path with r edges is a shortest path with r − 1 edges plus one last edge; round r relaxes that last edge, so it finds the path. Without a negative cycle, n − 1 rounds cover every shortest path.
- **Floyd–Warshall:** the best route with stop-overs in 0..via either avoids `via` (the old value) or passes it once (best to `via` plus best from `via`, both with stop-overs in 0..via − 1). The minimum of the two is right.
:::

**Several sources** = an imaginary source with a 0-weight edge to each of them, which simply means: start all of them at distance 0. Starting **every** vertex at 0 finds a negative cycle anywhere in the graph.

## The pattern

```cpp
// ① the edge list (Bellman–Ford needs only that)
vector<Edge> edges(m);
// ② starting distances: the source(s) at 0, everything else unreached
vector<long long> distance(n, UNREACHED);
distance[source] = 0;
// ③ at most n - 1 rounds; stop when a round changes nothing
for (int round = 1; round < n; round++) {
    bool changed = false;
    // ④ relax every edge
    for (const Edge& edge : edges)
        if (distance[edge.from] != UNREACHED && distance[edge.from] + edge.weight < distance[edge.to]) {
            distance[edge.to] = distance[edge.from] + edge.weight;
            changed = true;
        }
    if (!changed) break;
}
// ⑤ the answer; a change in round n would prove a negative cycle
```

## The map

| step | problem | algorithm | ② start | ⑤ answer |
|---|---|---|---|---|
| 1 | ex06e2_shortest | Bellman–Ford, twice | first all 0 (cycle check), then the source | −1, or every distance |
| 2 | a64_q3_shortest_start | Bellman–Ford | **all** k starts at 0 | distance to the goal |
| 3 | ex06m2_exchange | Bellman–Ford on −log(rate) | all 0 | negative cycle → YES |
| 4 | a65_q3a_expressway | Floyd–Warshall | the direct roads | `cost[1][2]` after each phase ≥ 3 |

## Problem by problem

{{prob:ex06e2_shortest}}

**Bellman–Ford with the cycle test.** The samples want −1 for a negative cycle **anywhere**, even one the source cannot reach. So first start every vertex at 0 (a hidden source reaching everything) and run up to n rounds: a change in round n proves a negative cycle. Otherwise run ordinary Bellman–Ford from the source.

- ① `edges`
- ② first `potential` all 0; then `distance[source] = 0`
- ③ rounds, stopping early when nothing changes
- ④ relax every edge
- ⑤ still changing after n rounds: −1; else print the distances

{{map:ex06e2_shortest 1=5-7,15-17 2=24,41-43 3=25-28,45-46,54 4=29-33,47-53 5=35-38,56-57}}

{{prob:a64_q3_shortest_start}}

**New: several starts.** Weights can be negative (no negative cycle), so Dijkstra is out. "Start from any of k nodes" = an imaginary source with 0-weight edges to each start: every start simply begins at distance 0.

- ① `edges`
- ② every allowed start at 0
- ③ up to n − 1 rounds, stop early
- ④ relax every edge
- ⑤ `distance[goal]`

{{map:a64_q3_shortest_start 1=5-7,26-28 2=18-25 3=30-35,44-45 4=36-43 5=46}}

{{prob:ex06m2_exchange}}

**New: products become sums.** Money multiplies along a route; a loop makes infinite money when its product of rates is > 1. With weight −log(rate), "product > 1" becomes "sum < 0": infinite money is a negative cycle. Bellman–Ford from all-zero potentials; besides "still changing in round n", the pointers `lastImprovedFrom` closing a loop proves a cycle earlier.

- ① `weight = −log(rate)` (rate 0: no edge)
- ② `potential` all 0
- ③ up to n rounds; stop when nothing changes
- ④ relax every ordered pair, remember `lastImprovedFrom`
- ⑤ round n or a loop in the pointers: YES

{{map:ex06m2_exchange 1=63-72 2=74-78 3=79-83,91 4=84-90 5=37-53,92-97}}

{{prob:a65_q3a_expressway}}

**Floyd–Warshall, read phase by phase.** After phase `via`, `cost[a][b]` uses only stop-overs ≤ via. A 1 → 2 route with stop-overs ≤ k uses only provinces 1..k, which is exactly the network after year k. So one run of Floyd–Warshall answers every year: print `cost[1][2]` after each phase from 3 on.

- ② `cost` = direct roads (cheapest if repeated), 0 on the diagonal
- ① the roads of each year
- ③ `via = 1..n`, then every `from`
- ④ `cost[from][to] = min(…, cost[from][via] + cost[via][to])`
- ⑤ after each phase `via ≥ 3`: `cost[1][2]`

{{map:a65_q3a_expressway 2=12-17 1=18-28 3=30-41 4=42-43 5=45-47}}

## Traps

:::warn Mistakes that cost points
- **Relaxing from an unreached vertex.** `UNREACHED + negative weight` looks like a real distance; skip edges whose start is unreached.
- **Too few rounds for the cycle test.** The test needs round n (one more than n − 1).
- **Floating-point noise.** In Exchange, compare with a small epsilon, or rounding makes fake improvements forever.
- **The loop order of Floyd–Warshall.** `via` must be the **outer** loop.
:::
==== th
## ทำงานอย่างไร

อัลกอริทึมเส้นทางสั้นที่สุดสองตัวที่**ยอมให้มีเส้นติดลบ** และตรวจได้ว่าเมื่อไร "สั้นที่สุด" ไม่มีความหมายอีกต่อไป (วงติดลบ)

**Bellman–Ford** relax **ทุกเส้น** เป็นรอบ ๆ

```diagram
edges: s->a 4, s->b 2, b->a -3, a->t 1           distance after each round
                                                 round   s   a    b   t
         4                                       start   0   ∞    ∞   ∞
    s ------> a --1--> t                         1       0   4    2   ∞    (order: s->a, s->b, b->a, a->t)
    |       ^                                            0  -1    2   0    b->a improves a, then a->t
    2      -3                                    2       0  -1    2   0    nothing changes: stop
    v     /
    b ---+
```

หลังรอบที่ r ทุกเส้นทางสั้นที่สุดที่ใช้เส้น**ไม่เกิน r เส้น**เป็นที่รู้แล้ว เส้นทางสั้นที่สุดผ่านแต่ละจุดไม่เกินครั้งเดียว จึงมีไม่เกิน n − 1 เส้น **n − 1 รอบจึงพอ** ถ้าหลังจากนั้นรอบหนึ่งยังปรับปรุงได้อีก แปลว่ามีวงที่ทำให้เส้นทางสั้นลงเรื่อย ๆ: **วงติดลบ** รอบที่ไม่มีอะไรเปลี่ยนแปลว่าทุกอย่างเป็นค่าสุดท้าย: หยุดได้เลย

**Floyd–Warshall** คำนวณ**ทุกคู่**พร้อมกัน โดยยอมให้แวะเพิ่มทีละจุดต่อช่วง

```cpp
for (int via = 0; via < n; via++)          // phase: stop-overs may now be 0..via
    for (int from = 0; from < n; from++)
        for (int to = 0; to < n; to++)
            cost[from][to] = min(cost[from][to], cost[from][via] + cost[via][to]);
```

หลังช่วง `via` ค่า `cost[a][b]` คือเส้นทางที่ถูกที่สุดที่จุดแวะทั้งหมดอยู่ใน 0..via

## ทำไมถึงถูก

:::proof เส้นทางที่มีเส้นน้อย เส้นทางที่แวะน้อย
- **Bellman–Ford:** อุปนัยบน r เส้นทางสั้นที่สุดที่มี r เส้น คือเส้นทางสั้นที่สุดที่มี r − 1 เส้นบวกเส้นสุดท้ายอีกหนึ่งเส้น รอบที่ r relax เส้นสุดท้ายนั้น จึงพบเส้นทางนั้น เมื่อไม่มีวงติดลบ n − 1 รอบครอบคลุมทุกเส้นทางสั้นที่สุด
- **Floyd–Warshall:** เส้นทางที่ดีที่สุดที่จุดแวะอยู่ใน 0..via ไม่ผ่าน `via` เลย (ค่าเดิม) หรือผ่านครั้งเดียว (ดีที่สุดไป `via` บวกดีที่สุดจาก `via` ทั้งคู่ใช้จุดแวะใน 0..via − 1) ค่าน้อยกว่าของสองแบบจึงถูก
:::

**หลายต้นทาง** = ต้นทางสมมติที่มีเส้นน้ำหนัก 0 ไปยังทุกต้นทาง ซึ่งก็แค่ให้ทุกต้นทางเริ่มที่ระยะ 0 การเริ่ม**ทุกจุด**ที่ 0 ทำให้หาวงติดลบได้ไม่ว่าจะอยู่ตรงไหนของกราฟ

## รูปแบบโค้ด

```cpp
// ① the edge list (Bellman–Ford needs only that)
vector<Edge> edges(m);
// ② starting distances: the source(s) at 0, everything else unreached
vector<long long> distance(n, UNREACHED);
distance[source] = 0;
// ③ at most n - 1 rounds; stop when a round changes nothing
for (int round = 1; round < n; round++) {
    bool changed = false;
    // ④ relax every edge
    for (const Edge& edge : edges)
        if (distance[edge.from] != UNREACHED && distance[edge.from] + edge.weight < distance[edge.to]) {
            distance[edge.to] = distance[edge.from] + edge.weight;
            changed = true;
        }
    if (!changed) break;
}
// ⑤ the answer; a change in round n would prove a negative cycle
```

## แผนที่

| ขั้น | โจทย์ | อัลกอริทึม | ② จุดเริ่ม | ⑤ คำตอบ |
|---|---|---|---|---|
| 1 | ex06e2_shortest | Bellman–Ford สองครั้ง | ครั้งแรกทุกจุดเป็น 0 (ตรวจวง) แล้วต้นทาง | −1 หรือทุกระยะ |
| 2 | a64_q3_shortest_start | Bellman–Ford | จุดเริ่ม k จุด**ทั้งหมด**ที่ 0 | ระยะถึงเป้าหมาย |
| 3 | ex06m2_exchange | Bellman–Ford บน −log(rate) | ทั้งหมดเป็น 0 | วงติดลบ → YES |
| 4 | a65_q3a_expressway | Floyd–Warshall | ถนนตรง | `cost[1][2]` หลังทุกช่วง ≥ 3 |

## ไล่ทีละข้อ

{{prob:ex06e2_shortest}}

**Bellman–Ford พร้อมการตรวจวง** ตัวอย่างต้องการ −1 เมื่อมีวงติดลบ**ที่ไหนก็ได้** แม้ต้นทางไปไม่ถึง จึงเริ่มทุกจุดที่ 0 ก่อน (ต้นทางซ่อนที่ไปถึงทุกจุด) แล้วรันไม่เกิน n รอบ: ถ้ายังเปลี่ยนในรอบ n แปลว่ามีวงติดลบ ไม่งั้นรัน Bellman–Ford ธรรมดาจากต้นทาง

- ① `edges`
- ② ครั้งแรก `potential` เป็น 0 ทั้งหมด แล้ว `distance[source] = 0`
- ③ เป็นรอบ ๆ หยุดเร็วเมื่อไม่มีอะไรเปลี่ยน
- ④ relax ทุกเส้น
- ⑤ ยังเปลี่ยนหลัง n รอบ: −1 ไม่งั้นพิมพ์ระยะ

{{map:ex06e2_shortest 1=5-7,15-17 2=24,41-43 3=25-28,45-46,54 4=29-33,47-53 5=35-38,56-57}}

{{prob:a64_q3_shortest_start}}

**ใหม่: หลายจุดเริ่ม** น้ำหนักติดลบได้ (ไม่มีวงติดลบ) จึงใช้ Dijkstra ไม่ได้ "เริ่มจากจุดใดก็ได้ใน k จุด" = ต้นทางสมมติที่มีเส้นน้ำหนัก 0 ไปทุกจุดเริ่ม: ทุกจุดเริ่มแค่เริ่มที่ระยะ 0

- ① `edges`
- ② ทุกจุดเริ่มที่อนุญาตเป็น 0
- ③ ไม่เกิน n − 1 รอบ หยุดเร็ว
- ④ relax ทุกเส้น
- ⑤ `distance[goal]`

{{map:a64_q3_shortest_start 1=5-7,26-28 2=18-25 3=30-35,44-45 4=36-43 5=46}}

{{prob:ex06m2_exchange}}

**ใหม่: ผลคูณกลายเป็นผลบวก** เงินถูกคูณไปตามเส้นทาง วงทำให้เงินไม่จำกัดเมื่อผลคูณของอัตราแลกเปลี่ยน > 1 เมื่อใช้น้ำหนัก −log(rate) "ผลคูณ > 1" กลายเป็น "ผลรวม < 0": เงินไม่จำกัดคือวงติดลบ Bellman–Ford จาก potential ที่เป็น 0 ทั้งหมด นอกจาก "ยังเปลี่ยนในรอบ n" แล้ว pointer `lastImprovedFrom` ที่ปิดเป็นวงก็พิสูจน์ว่ามีวงได้เร็วกว่า

- ① `weight = −log(rate)` (อัตรา 0: ไม่มีเส้น)
- ② `potential` เป็น 0 ทั้งหมด
- ③ ไม่เกิน n รอบ หยุดเมื่อไม่มีอะไรเปลี่ยน
- ④ relax ทุกคู่ลำดับ จำ `lastImprovedFrom`
- ⑤ รอบ n หรือ pointer เป็นวง: YES

{{map:ex06m2_exchange 1=63-72 2=74-78 3=79-83,91 4=84-90 5=37-53,92-97}}

{{prob:a65_q3a_expressway}}

**Floyd–Warshall อ่านทีละช่วง** หลังช่วง `via` ค่า `cost[a][b]` ใช้จุดแวะ ≤ via เท่านั้น เส้นทาง 1 → 2 ที่จุดแวะ ≤ k ใช้แค่จังหวัด 1..k ซึ่งคือเครือข่ายหลังปีที่ k พอดี การรัน Floyd–Warshall ครั้งเดียวจึงตอบได้ทุกปี: พิมพ์ `cost[1][2]` หลังทุกช่วงตั้งแต่ 3

- ② `cost` = ถนนตรง (ถ้าซ้ำเอาที่ถูกกว่า) แนวทแยงเป็น 0
- ① ถนนของแต่ละปี
- ③ `via = 1..n` แล้วทุก `from`
- ④ `cost[from][to] = min(…, cost[from][via] + cost[via][to])`
- ⑤ หลังแต่ละช่วง `via ≥ 3`: `cost[1][2]`

{{map:a65_q3a_expressway 2=12-17 1=18-28 3=30-41 4=42-43 5=45-47}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **relax จากจุดที่ยังไปไม่ถึง** `UNREACHED + น้ำหนักติดลบ` ดูเหมือนระยะจริง ข้ามเส้นที่จุดเริ่มยังไปไม่ถึง
- **รอบไม่พอสำหรับการตรวจวง** การตรวจต้องใช้รอบที่ n (มากกว่า n − 1 หนึ่งรอบ)
- **สัญญาณรบกวนของทศนิยม** ใน Exchange ให้เทียบโดยมี epsilon เล็ก ๆ ไม่งั้นการปัดเศษจะทำให้ปรับปรุงปลอมไปเรื่อย ๆ
- **ลำดับลูปของ Floyd–Warshall** `via` ต้องเป็นลูป**นอกสุด**
:::
