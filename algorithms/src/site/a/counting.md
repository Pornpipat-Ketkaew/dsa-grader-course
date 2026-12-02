complexity: O(n) with an array or hash map, O(n log n) with a tree
==== en
## How it works

Many questions sound complicated but only need **how many times each thing appears**. Read the data once, keep a counter for every distinct thing, and answer from the counters.

```diagram
input        3  1  3  2  3  1
              \  \  \  \  \  \
count[v]     v = 1   2   3            one pass: count[value]++
                 2   1   3
question     "is anything repeated?"  -> some count > 1
             "most common value?"     -> largest count
             "where would 2 go if sorted?" -> count[1] = 2 cells before it
```

The only design choice is **what the counter is indexed by**, and that is decided by what the questions ask about:

| the key | counter | cost per update / look-up |
|---|---|---|
| small integers 0..n | `vector<int> count(n + 1)` or `vector<bool>` | O(1) |
| names, huge ids | `unordered_map<key, int>` | O(1) on average |
| a pair of small things | a 2-D array `count[a][b]` | O(1) |
| "how many seen so far are ≤ v" | a Fenwick tree over the values | O(log n) |

## Why it is correct

:::proof Counting keeps everything the question needs
Many questions do not depend on **order** at all, only on how many of each value there are (repeats, totals, majorities, rank of a total). For those, the counts are a complete summary: two inputs with the same counts have the same answer, so throwing the order away loses nothing. When the order **does** matter (Insertion Count), count during the left-to-right scan, so each count describes "what is to my left".
:::

`unordered_map` has a trap: `m[key]` **inserts** a zero when the key is missing. Use it to count, but use `m.find(key)` to look up.

## The pattern

```cpp
// ① a counter indexed by what the questions are about
unordered_map<string, int> countOf;          // or vector<int> countOf(n + 1)
// ② one pass over the input: count
for (int index = 0; index < n; index++) {
    string key;
    cin >> key;
    countOf[key]++;
}
// ③ answer from the counts: look up, compare, select or combine
```

## The map

| step | problem | ① the counter | ② the pass | ③ the answer |
|---|---|---|---|---|
| 1 | ex00e3 | `seen[value]`, a boolean array | stop at a value outside 1..n or seen twice | YES / NO |
| 2 | d62_q1a_vote | `votesOf[name]`, a hash map | one vote per ballot | the K-th largest total (`nth_element`) |
| 3 | d62_q1b_grandfather | `fatherOf[child]`, a hash map | store every father → son | two look-ups per person, compare |
| 4 | ex04m1_sort | `countOf[value]`, then `misplaced[zone][value]` | count, then classify every position | 2-cycles + 3-cycles formula |
| 5 | a66_q2a_insertion_count | a Fenwick tree over values | left to right: count larger values on the left | a table look-up per query |

## Problem by problem

{{prob:ex00e3}}

**The pattern at its smallest.** A permutation of 1..n is n values, all in 1..n, none repeated. A boolean array indexed by value is the counter. When the n values pass, the pigeonhole principle says every value of 1..n was hit, so nothing else has to be checked.

- ① `vector<bool> seen(n + 1)`
- ② read, test the range and `seen[value]`, then mark it
- ③ YES if the pass never stopped

{{map:ex00e3 1=12-14 2=16-26 3=28-29}}

{{prob:d62_q1a_vote}}

**New: the key is a string, so use a hash map.** After counting, the names no longer matter: only the totals do. The K-th largest total is found with `nth_element` in O(m), cheaper than sorting. Candidates tied with the K-th place have the same total, so printing that total is correct either way.

- ① `unordered_map<string, int> votesOf`
- ② `votesOf[name]++` for every ballot
- ③ copy the totals, `nth_element` with `greater<int>()`, print position K − 1

{{map:d62_q1a_vote 1=16-17 2=18-23 3=25-37}}

{{prob:d62_q1b_grandfather}}

**New: the map stores a link, not a count.** The same container answers "who is the father of x?" in O(1). A grandfather is two look-ups. Here the `find` rule matters: `fatherOf[person]` on an unknown person would insert a fake father 0.

- ① `unordered_map<long long, long long> fatherOf`
- ② `fatherOf[son] = father` for every relation
- ③ `grandfatherOf` with two `find`s; cousins if different people with the same known grandfather

{{map:d62_q1b_grandfather 1=7 2=26-31 3=9-16,37-41}}

{{prob:ex04m1_sort}}

**New: count twice, then reason with the counts.** The first count gives the zones of the sorted array (all 1s first, then 2s, then 3s). The second count, `misplaced[zone][value]`, says how many of each value sit in each zone. The answer is a formula on those nine numbers: every pair that sits in each other's zone costs one swap, and the rest form 3-cycles that cost two swaps per three elements.

- ① `countOf[4]` and `misplaced[4][4]`
- ② one pass to count values, one pass to classify positions by zone
- ③ `pairSwaps + leftInCycles / 3 * 2`

{{map:ex04m1_sort 1=13,26-27 2=15-24,28-32 3=34-44}}

{{prob:a66_q2a_insertion_count}}

**New: the order matters, so count during the scan.** Value v is shifted once for every larger value to its left. Scan left to right; before marking `A[index]`, exactly `index` values are seen, so "larger ones on the left" is `index − (seen values ≤ A[index])`. A Fenwick tree answers "how many seen values are ≤ v" and records a new value, both in O(log n).

- ① the Fenwick tree `seenCount` with `markSeen` / `countSeenAtMost`, and the table `shiftsOf`
- ② left to right: `shiftsOf[value] = index − countSeenAtMost(value)`, then `markSeen(value)`
- ③ each query is `shiftsOf[value]`

{{map:a66_q2a_insertion_count 1=5-20,30-32 2=34-41 3=43-48}}

## Traps

:::warn Mistakes that cost points
- **Index out of range.** Check a value is inside the array before `seen[value]` (Check Mapping reads values up to 2·10⁹).
- **`map[key]` inserts.** Look up with `find`, or a missing key quietly becomes 0 and the map grows.
- **Sorting when counting is enough.** Election only needs the K-th total: `nth_element` is O(m), `sort` is O(m log m).
- **Counting with `int` when the totals can be large.** In 3 Values Sort the counts are fine as `int`, but combined formulas over 10⁶ elements are safer in `long long`.
:::
==== th
## ทำงานอย่างไร

หลายคำถามฟังดูซับซ้อน แต่ต้องการแค่ **แต่ละอย่างปรากฏกี่ครั้ง** อ่านข้อมูลรอบเดียว เก็บตัวนับไว้สำหรับทุกสิ่งที่ต่างกัน แล้วตอบจากตัวนับ

```diagram
input        3  1  3  2  3  1
              \  \  \  \  \  \
count[v]     v = 1   2   3            one pass: count[value]++
                 2   1   3
question     "is anything repeated?"  -> some count > 1
             "most common value?"     -> largest count
             "where would 2 go if sorted?" -> count[1] = 2 cells before it
```

สิ่งเดียวที่ต้องออกแบบคือ **ตัวนับใช้อะไรเป็นดัชนี** ซึ่งถูกกำหนดโดยสิ่งที่คำถามถามถึง

| คีย์ | ตัวนับ | ค่าใช้จ่ายต่อการอัปเดต / เปิดดู |
|---|---|---|
| จำนวนเต็มเล็ก 0..n | `vector<int> count(n + 1)` หรือ `vector<bool>` | O(1) |
| ชื่อ หรือ id ขนาดใหญ่ | `unordered_map<key, int>` | O(1) โดยเฉลี่ย |
| คู่ของสิ่งเล็ก ๆ | อาร์เรย์ 2 มิติ `count[a][b]` | O(1) |
| "ที่เห็นมาแล้วมีกี่ตัวที่ ≤ v" | Fenwick tree บนค่า | O(log n) |

## ทำไมถึงถูก

:::proof การนับเก็บทุกอย่างที่คำถามต้องการ
หลายคำถามไม่ขึ้นกับ**ลำดับ**เลย ขึ้นกับแค่ว่าแต่ละค่ามีกี่ตัว (ซ้ำไหม ผลรวม เสียงข้างมาก อันดับของคะแนน) สำหรับคำถามแบบนี้ จำนวนนับคือสรุปที่ครบถ้วน ข้อมูลสองชุดที่จำนวนนับเท่ากันมีคำตอบเดียวกัน การทิ้งลำดับจึงไม่เสียอะไร เมื่อลำดับ**มีผล** (Insertion Count) ให้นับระหว่างกวาดจากซ้ายไปขวา เพื่อให้แต่ละค่าที่นับได้หมายถึง "สิ่งที่อยู่ทางซ้ายของฉัน"
:::

`unordered_map` มีกับดัก: `m[key]` จะ**แทรก**ค่า 0 เมื่อไม่มี key นั้น ใช้ `[]` ตอนนับได้ แต่ตอนเปิดดูให้ใช้ `m.find(key)`

## รูปแบบโค้ด

```cpp
// ① a counter indexed by what the questions are about
unordered_map<string, int> countOf;          // or vector<int> countOf(n + 1)
// ② one pass over the input: count
for (int index = 0; index < n; index++) {
    string key;
    cin >> key;
    countOf[key]++;
}
// ③ answer from the counts: look up, compare, select or combine
```

## แผนที่

| ขั้น | โจทย์ | ① ตัวนับ | ② การกวาด | ③ คำตอบ |
|---|---|---|---|---|
| 1 | ex00e3 | `seen[value]` อาร์เรย์ boolean | หยุดเมื่อพบค่านอก 1..n หรือพบซ้ำ | YES / NO |
| 2 | d62_q1a_vote | `votesOf[name]` แฮชแมป | หนึ่งเสียงต่อหนึ่งบัตร | คะแนนมากเป็นอันดับ K (`nth_element`) |
| 3 | d62_q1b_grandfather | `fatherOf[child]` แฮชแมป | เก็บพ่อ → ลูกทุกคู่ | เปิดดูสองครั้งต่อคน แล้วเทียบ |
| 4 | ex04m1_sort | `countOf[value]` แล้ว `misplaced[zone][value]` | นับ แล้วจัดกลุ่มทุกตำแหน่ง | สูตร 2-cycle + 3-cycle |
| 5 | a66_q2a_insertion_count | Fenwick tree บนค่า | ซ้ายไปขวา: นับค่าที่ใหญ่กว่าทางซ้าย | เปิดตารางต่อหนึ่งคำถาม |

## ไล่ทีละข้อ

{{prob:ex00e3}}

**รูปแบบที่เล็กที่สุด** permutation ของ 1..n คือค่า n ตัว ทุกตัวอยู่ใน 1..n และไม่ซ้ำ อาร์เรย์ boolean ที่ใช้ค่าเป็นดัชนีคือตัวนับ เมื่อผ่านครบ n ตัว หลักรังนกพิราบบอกว่าทุกค่าใน 1..n ถูกพบแล้ว ไม่ต้องตรวจอะไรเพิ่ม

- ① `vector<bool> seen(n + 1)`
- ② อ่าน ตรวจช่วงและ `seen[value]` แล้วทำเครื่องหมาย
- ③ YES ถ้าการกวาดไม่หยุดกลางทาง

{{map:ex00e3 1=12-14 2=16-26 3=28-29}}

{{prob:d62_q1a_vote}}

**ใหม่: คีย์เป็นสตริง จึงใช้แฮชแมป** หลังนับเสร็จ ชื่อไม่สำคัญแล้ว สำคัญแค่คะแนนรวม คะแนนมากเป็นอันดับ K หาได้ด้วย `nth_element` ใน O(m) ถูกกว่าการเรียง ผู้สมัครที่คะแนนเท่ากับอันดับ K มีคะแนนเท่ากัน การพิมพ์คะแนนนั้นจึงถูกไม่ว่ากรณีไหน

- ① `unordered_map<string, int> votesOf`
- ② `votesOf[name]++` ทุกบัตร
- ③ คัดคะแนนออกมา ใช้ `nth_element` กับ `greater<int>()` แล้วพิมพ์ตำแหน่ง K − 1

{{map:d62_q1a_vote 1=16-17 2=18-23 3=25-37}}

{{prob:d62_q1b_grandfather}}

**ใหม่: แมปเก็บความเชื่อมโยง ไม่ใช่จำนวนนับ** ภาชนะเดิมตอบ "ใครเป็นพ่อของ x" ได้ใน O(1) ปู่คือการเปิดดูสองครั้ง กฎเรื่อง `find` สำคัญตรงนี้: `fatherOf[person]` ของคนที่ไม่รู้จักจะแทรกพ่อปลอมเป็น 0

- ① `unordered_map<long long, long long> fatherOf`
- ② `fatherOf[son] = father` ทุกความสัมพันธ์
- ③ `grandfatherOf` ใช้ `find` สองครั้ง เป็นลูกพี่ลูกน้องถ้าเป็นคนละคนที่มีปู่ที่รู้จักคนเดียวกัน

{{map:d62_q1b_grandfather 1=7 2=26-31 3=9-16,37-41}}

{{prob:ex04m1_sort}}

**ใหม่: นับสองรอบ แล้วคิดจากจำนวนนับ** การนับรอบแรกให้โซนของอาร์เรย์ที่เรียงแล้ว (1 ทั้งหมดก่อน แล้ว 2 แล้ว 3) การนับรอบที่สอง `misplaced[zone][value]` บอกว่าแต่ละค่าอยู่ในแต่ละโซนกี่ตัว คำตอบคือสูตรจากเลขเก้าตัวนี้: ทุกคู่ที่อยู่ในโซนของกันและกันใช้การสลับหนึ่งครั้ง ที่เหลือเป็นวงสามตัวที่ใช้การสลับสองครั้งต่อสามตัว

- ① `countOf[4]` และ `misplaced[4][4]`
- ② รอบหนึ่งนับค่า อีกรอบจัดแต่ละตำแหน่งตามโซน
- ③ `pairSwaps + leftInCycles / 3 * 2`

{{map:ex04m1_sort 1=13,26-27 2=15-24,28-32 3=34-44}}

{{prob:a66_q2a_insertion_count}}

**ใหม่: ลำดับมีผล จึงนับระหว่างกวาด** ค่า v ถูกเลื่อนหนึ่งครั้งต่อค่าที่ใหญ่กว่าที่อยู่ทางซ้าย กวาดจากซ้ายไปขวา ก่อนทำเครื่องหมาย `A[index]` เราเห็นค่ามาแล้ว `index` ตัวพอดี "ตัวที่ใหญ่กว่าทางซ้าย" จึงเท่ากับ `index − (ค่าที่เห็นแล้วที่ ≤ A[index])` Fenwick tree ตอบ "ค่าที่เห็นแล้วมีกี่ตัวที่ ≤ v" และบันทึกค่าใหม่ ทั้งสองอย่างใน O(log n)

- ① Fenwick tree `seenCount` พร้อม `markSeen` / `countSeenAtMost` และตาราง `shiftsOf`
- ② ซ้ายไปขวา: `shiftsOf[value] = index − countSeenAtMost(value)` แล้ว `markSeen(value)`
- ③ แต่ละคำถามคือ `shiftsOf[value]`

{{map:a66_q2a_insertion_count 1=5-20,30-32 2=34-41 3=43-48}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **ดัชนีเกินขอบ** ตรวจว่าค่าอยู่ในอาร์เรย์ก่อนใช้ `seen[value]` (Check Mapping อ่านค่าได้ถึง 2·10⁹)
- **`map[key]` แทรกค่า** เปิดดูด้วย `find` ไม่อย่างนั้น key ที่ไม่มีจะกลายเป็น 0 เงียบ ๆ และแมปโตขึ้น
- **เรียงทั้งที่แค่นับก็พอ** Election ต้องการแค่คะแนนอันดับ K: `nth_element` ใช้ O(m) ส่วน `sort` ใช้ O(m log m)
- **นับด้วย `int` เมื่อผลรวมใหญ่ได้** ใน 3 Values Sort จำนวนนับใช้ `int` ได้ แต่สูตรที่รวมข้อมูล 10⁶ ตัวใช้ `long long` ปลอดภัยกว่า
:::
