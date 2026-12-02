complexity: O(n) for the walk (plus O(n log n) if events must be sorted)
==== en
## How it works

A one-pass scan walks the data **once**, in a fixed order, and carries a **small summary** of what it has seen. At every element it updates the summary in O(1), and the summary is always enough to answer. Four classic forms:

```diagram
two pointers     [ 1 1 2 2 2 ^ 2 3 3 1 ]     left <---- ^ ----> right     the gap only grows
                                                                          each bead passed once

Kadane           a      =  2  -5   3   1  -2   4
                 ending =  2  -3   3   4   2   6     ending = max(a, ending + a)
                 best   =  2   2   3   4   4   6

sweep line       booth [2,5] -> +1 at 2, -1 at 6     sort events, walk days in order,
                 open  0 0 1 1 1 1 0                 open count changes only at events

ordered blocks   {[1,3] [7,9]} + buy [4,6]  ->  {[1,9]}   each block is merged away once
```

The summary is what makes it fast: you never look back at old elements, so the total work is the length of the walk.

## Why it is correct

:::proof Two things to check
1. **The summary is enough.** It must hold everything later steps need. Kadane: the best piece **ending at the previous cell** is all you need, because a piece ending here either starts here or extends that one. Sweep: between two event days nothing changes, so only event days matter.
2. **Each element is touched O(1) times.** Two pointers only move outward, so each bead is passed at most once. In Line Monopoly a block, once merged, is erased and never comes back, so the total number of merges is at most the number of purchases (amortised O(log n) each).
:::

## The pattern

```cpp
// ① put the items in the order you will walk (given order, sorted events, one diagonal)
sort(events.begin(), events.end());
// ② the small summary carried along the walk
long long best = first, endingHere = first;
// ③ one step per item: extend the summary or restart it, in O(1)
for (int index = 1; index < n; index++) {
    endingHere = max(a[index], endingHere + a[index]);
    best = max(best, endingHere);
}
// ④ the answer is in the summary
cout << best << '\n';
```

## The map

| step | problem | ① walk order | ② the summary | ③ one step | ④ answer |
|---|---|---|---|---|---|
| 1 | d57_q3_zuma | outward from the insertion point | `left`, `right`: survivors are `beads[0..left]` + `beads[right..]` | skip a run of one colour on both sides | print the two pieces |
| 2 | a60b_q1_diagsum | each diagonal, top-left to bottom-right | `bestEndingHere`, `best` | extend or restart (Kadane) | `best` |
| 3 | da68_m2_interesting_events | +1 / −1 events sorted by day | `openNow`, the stretches found so far | apply all events of one day | binary search in the stretches |
| 4 | da66_m1_line_monopoly | blocks ordered by start (`map`) | disjoint, non-touching blocks | swallow every block the purchase touches | `owned.size()` |

## Problem by problem

{{prob:d57_q3_zuma}}

**Two pointers moving outward.** Erasing from a vector is O(n), and a chain of explosions could erase many times. But every explosion removes a run that **touches the gap**, so the survivors are always a left piece `beads[0..left]` and a right piece `beads[right..n−1]`. The two pointers only move outward, skipping one colour at a time, while the meeting colour forms at least 3 beads.

- ① the walk starts at the insertion point and goes outward
- ② `left`, `right` and the length of the first run
- ③ while the meeting beads share a colour with at least 3 beads, skip that run on both sides
- ④ print the left piece, then the right piece (or the original beads with the shot, if nothing exploded)

{{map:d57_q3_zuma 1=14-15 2=17-18,20,22 3=19,21,35-46 4=27-33,48-51}}

{{prob:a60b_q1_diagsum}}

**Kadane on every diagonal.** A diagonal is a 1-D array, and a diagonal sum is a contiguous piece of it: the maximum subarray. Kadane carries one number, the best piece **ending at the current cell**: either start fresh here or extend the previous one, whichever is larger. 2n − 1 diagonals × at most n cells = O(n²).

- ① every diagonal (one `shift = column − row`), walked down-right
- ② `bestEndingHere` and the global `best`
- ③ `bestEndingHere = max(cell, bestEndingHere + cell)`
- ④ `best`

{{map:a60b_q1_diagsum 1=17-18,22-25,29-30 2=20,26-27 3=31-33 4=36}}

{{prob:da68_m2_interesting_events}}

**New: make the order first (sweep line).** A booth open on days l..r becomes two events: +1 on l and −1 on r + 1. After sorting the events, walking them in day order keeps the number of open booths exact. Between two event days that number is constant, so the walk only records where "≥ k open" **starts** and **ends**. Each query is then one binary search in those stretches.

- ① two events per booth, sorted by day
- ② `openNow` and the lists `interestingFrom` / `interestingUntil`
- ③ apply all events of one day, then compare before and after with k
- ④ `upper_bound` for the last stretch starting at or before x, check x is before its end

{{map:da68_m2_interesting_events 1=13-23 2=25-29 3=30-42 4=44-53}}

{{prob:da66_m1_line_monopoly}}

**New: the order is kept by a `map` while the data changes.** Bought cells are stored as blocks `start → end`, kept disjoint and not touching. A purchase finds the first block it touches, then walks right, swallowing every block that starts no later than `to + 1`, and stores one merged block. Because of the invariant, the minimum number of intervals is simply the number of blocks.

- ① `map<int, int> owned`, ordered by start
- ② find the first block that overlaps or touches `[from, to]`
- ③ swallow blocks while they start at most `to + 1`, then store the merged block
- ④ a query prints `owned.size()`

{{map:da66_m1_line_monopoly 1=9-12 2=27-33 3=34-41 4=20-23}}

## Traps

:::warn Mistakes that cost points
- **Erasing from a vector inside a loop.** It is O(n) per erase; Zuma would be O(n²). Move pointers instead.
- **Kadane with all negative numbers.** Start `best` from a real cell, not 0, or an all-negative diagonal reports 0.
- **The −1 event goes on r + 1, not r.** The booth is still open on day r.
- **Events on the same day.** Apply all of them before checking the count, or you see a fake moment in between.
- **"Touching" blocks.** [1, 3] and [4, 6] must merge (no free cell between them): compare with `from − 1` and `to + 1`.
:::
==== th
## ทำงานอย่างไร

การกวาดรอบเดียวเดินผ่านข้อมูล**ครั้งเดียว**ตามลำดับที่กำหนด และถือ**สรุปเล็ก ๆ** ของสิ่งที่เห็นมาแล้ว ทุกตัวที่ผ่าน อัปเดตสรุปใน O(1) และสรุปนั้นพอสำหรับการตอบเสมอ มีสี่แบบคลาสสิก

```diagram
two pointers     [ 1 1 2 2 2 ^ 2 3 3 1 ]     left <---- ^ ----> right     the gap only grows
                                                                          each bead passed once

Kadane           a      =  2  -5   3   1  -2   4
                 ending =  2  -3   3   4   2   6     ending = max(a, ending + a)
                 best   =  2   2   3   4   4   6

sweep line       booth [2,5] -> +1 at 2, -1 at 6     sort events, walk days in order,
                 open  0 0 1 1 1 1 0                 open count changes only at events

ordered blocks   {[1,3] [7,9]} + buy [4,6]  ->  {[1,9]}   each block is merged away once
```

สรุปคือสิ่งที่ทำให้เร็ว: ไม่ต้องย้อนกลับไปดูตัวเก่าเลย งานทั้งหมดจึงเท่ากับความยาวของการเดิน

## ทำไมถึงถูก

:::proof สองเรื่องที่ต้องตรวจ
1. **สรุปพอใช้** ต้องเก็บทุกอย่างที่ขั้นถัดไปต้องการ Kadane: ช่วงที่ดีที่สุด**ที่จบที่ช่องก่อนหน้า**คือทั้งหมดที่ต้องรู้ เพราะช่วงที่จบที่ช่องนี้ ถ้าไม่เริ่มที่นี่ก็ต่อจากช่วงนั้น Sweep: ระหว่างวันที่มี event สองวันไม่มีอะไรเปลี่ยน จึงสนใจแค่วันที่มี event
2. **แต่ละตัวถูกแตะ O(1) ครั้ง** Two pointers ขยับออกด้านนอกเท่านั้น ลูกปัดแต่ละลูกถูกข้ามไม่เกินหนึ่งครั้ง ใน Line Monopoly บล็อกที่ถูกรวมแล้วจะถูกลบและไม่กลับมาอีก จำนวนการรวมทั้งหมดจึงไม่เกินจำนวนการซื้อ (เฉลี่ย O(log n) ต่อครั้ง)
:::

## รูปแบบโค้ด

```cpp
// ① put the items in the order you will walk (given order, sorted events, one diagonal)
sort(events.begin(), events.end());
// ② the small summary carried along the walk
long long best = first, endingHere = first;
// ③ one step per item: extend the summary or restart it, in O(1)
for (int index = 1; index < n; index++) {
    endingHere = max(a[index], endingHere + a[index]);
    best = max(best, endingHere);
}
// ④ the answer is in the summary
cout << best << '\n';
```

## แผนที่

| ขั้น | โจทย์ | ① ลำดับการเดิน | ② สรุปที่ถือ | ③ หนึ่งก้าว | ④ คำตอบ |
|---|---|---|---|---|---|
| 1 | d57_q3_zuma | ออกด้านนอกจากจุดที่ยิงเข้า | `left`, `right`: ที่เหลือคือ `beads[0..left]` + `beads[right..]` | ข้าม run สีเดียวกันทั้งสองฝั่ง | พิมพ์สองชิ้น |
| 2 | a60b_q1_diagsum | ทีละเส้นทแยง บนซ้ายไปล่างขวา | `bestEndingHere`, `best` | ต่อหรือเริ่มใหม่ (Kadane) | `best` |
| 3 | da68_m2_interesting_events | event +1 / −1 เรียงตามวัน | `openNow` และช่วงที่พบแล้ว | ใช้ทุก event ของวันเดียวกัน | binary search ในช่วงที่พบ |
| 4 | da66_m1_line_monopoly | บล็อกเรียงตามจุดเริ่ม (`map`) | บล็อกที่ไม่ทับและไม่ติดกัน | กลืนทุกบล็อกที่การซื้อแตะ | `owned.size()` |

## ไล่ทีละข้อ

{{prob:d57_q3_zuma}}

**Two pointers ขยับออกด้านนอก** การลบจาก vector ใช้ O(n) และการระเบิดต่อเนื่องอาจลบหลายครั้ง แต่ทุกการระเบิดลบ run ที่**แตะช่องว่าง** ลูกที่เหลือจึงเป็นชิ้นซ้าย `beads[0..left]` กับชิ้นขวา `beads[right..n−1]` เสมอ pointer ทั้งสองขยับออกด้านนอกเท่านั้น ข้ามทีละสี ตราบใดที่สีที่มาชนกันมีอย่างน้อย 3 ลูก

- ① การเดินเริ่มที่จุดยิงเข้า แล้วออกด้านนอก
- ② `left`, `right` และความยาวของ run แรก
- ③ ขณะที่ลูกที่มาชนกันสีเดียวกันและรวมกันอย่างน้อย 3 ลูก ข้าม run นั้นทั้งสองฝั่ง
- ④ พิมพ์ชิ้นซ้ายแล้วชิ้นขวา (หรือลูกเดิมกับลูกที่ยิง ถ้าไม่มีอะไรระเบิด)

{{map:d57_q3_zuma 1=14-15 2=17-18,20,22 3=19,21,35-46 4=27-33,48-51}}

{{prob:a60b_q1_diagsum}}

**Kadane บนทุกเส้นทแยง** เส้นทแยงคืออาร์เรย์ 1 มิติ และผลรวมแนวทแยงคือชิ้นที่ต่อเนื่องของมัน: maximum subarray Kadane ถือตัวเลขเดียว คือช่วงที่ดีที่สุด**ที่จบที่ช่องปัจจุบัน**: เริ่มใหม่ที่นี่ หรือต่อจากช่วงก่อนหน้า เลือกที่มากกว่า เส้นทแยง 2n − 1 เส้น × ไม่เกิน n ช่อง = O(n²)

- ① ทุกเส้นทแยง (หนึ่ง `shift = column − row`) เดินลงขวา
- ② `bestEndingHere` และ `best` รวม
- ③ `bestEndingHere = max(cell, bestEndingHere + cell)`
- ④ `best`

{{map:a60b_q1_diagsum 1=17-18,22-25,29-30 2=20,26-27 3=31-33 4=36}}

{{prob:da68_m2_interesting_events}}

**ใหม่: สร้างลำดับก่อน (sweep line)** บูธที่เปิดวัน l..r กลายเป็นสอง event: +1 ที่ l และ −1 ที่ r + 1 หลังเรียง event การเดินตามลำดับวันทำให้จำนวนบูธที่เปิดถูกต้องเสมอ ระหว่างสองวันที่มี event จำนวนนั้นคงที่ การเดินจึงบันทึกแค่จุดที่ "เปิด ≥ k" **เริ่ม**และ**จบ** แต่ละคำถามจึงเป็น binary search ครั้งเดียวในช่วงเหล่านั้น

- ① สอง event ต่อบูธ เรียงตามวัน
- ② `openNow` และรายการ `interestingFrom` / `interestingUntil`
- ③ ใช้ทุก event ของวันเดียวกัน แล้วเทียบก่อนและหลังกับ k
- ④ `upper_bound` หาช่วงสุดท้ายที่เริ่มไม่เกิน x แล้วตรวจว่า x อยู่ก่อนจุดจบ

{{map:da68_m2_interesting_events 1=13-23 2=25-29 3=30-42 4=44-53}}

{{prob:da66_m1_line_monopoly}}

**ใหม่: `map` รักษาลำดับไว้ขณะข้อมูลเปลี่ยน** ช่องที่ซื้อเก็บเป็นบล็อก `start → end` ที่ไม่ทับและไม่ติดกัน การซื้อหาบล็อกแรกที่แตะ แล้วเดินไปทางขวา กลืนทุกบล็อกที่เริ่มไม่เกิน `to + 1` แล้วเก็บบล็อกที่รวมแล้วหนึ่งบล็อก เพราะ invariant นี้ จำนวนช่วงที่น้อยที่สุดก็คือจำนวนบล็อกนั่นเอง

- ① `map<int, int> owned` เรียงตามจุดเริ่ม
- ② หาบล็อกแรกที่ทับหรือแตะ `[from, to]`
- ③ กลืนบล็อกขณะที่เริ่มไม่เกิน `to + 1` แล้วเก็บบล็อกที่รวมแล้ว
- ④ คำถามพิมพ์ `owned.size()`

{{map:da66_m1_line_monopoly 1=9-12 2=27-33 3=34-41 4=20-23}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **ลบจาก vector ในลูป** ใช้ O(n) ต่อการลบ Zuma จะกลายเป็น O(n²) ให้ขยับ pointer แทน
- **Kadane เมื่อทุกตัวติดลบ** เริ่ม `best` จากช่องจริง ไม่ใช่ 0 ไม่อย่างนั้นเส้นทแยงที่ติดลบทั้งหมดจะตอบ 0
- **event −1 อยู่ที่ r + 1 ไม่ใช่ r** บูธยังเปิดในวัน r
- **event วันเดียวกัน** ใช้ให้ครบทุกตัวก่อนตรวจจำนวน ไม่อย่างนั้นจะเห็นช่วงเวลาปลอมระหว่างกลาง
- **บล็อกที่ "ติดกัน"** [1, 3] กับ [4, 6] ต้องรวมกัน (ไม่มีช่องว่างคั่น) เทียบกับ `from − 1` และ `to + 1`
:::
