complexity: O(n) to build, O(1) per range sum, O(log n) per search
==== en
## How it works

A prefix sum stores, for every position, the total of everything **before** it:

```diagram
index i            0    1    2    3    4    5
a[i]               3    1    4    1    5
before[i]          0    3    4    8    9   14      before[i] = a[0] + ... + a[i-1]

sum of a[1..3] = 1 + 4 + 1 = 6 = before[4] - before[1] = 9 - 3
```

- **Build once, left to right:** `before[0] = 0` (the empty prefix) and `before[i + 1] = before[i] + a[i]`. That is O(n).
- **Any range sum is one subtraction:** `a[l] + … + a[r] = before[r + 1] − before[l]`. Everything before l is in both totals, so it cancels.

The second power of a prefix sum: when every `a[i] ≥ 0`, `before[]` **never goes down**. A sorted array is exactly what binary search needs, so questions like "how far can I go before the total passes X?" become one `lower_bound` / `upper_bound` on `before[]`.

## Why it is correct

:::proof Two facts
1. **Telescoping:** `before[r + 1] − before[l] = (a[0] + … + a[r]) − (a[0] + … + a[l−1]) = a[l] + … + a[r]`.
2. **Monotone:** if every `a[i] ≥ 0` then `before[i + 1] = before[i] + a[i] ≥ before[i]`. With strictly positive values it strictly increases. So the test "`before[i] ≤ X`" switches from yes to no only once, and binary search applies (see [Binary search](alg-binary-search.html)).
:::

The extra slot `before[0] = 0` is what makes the formula work for ranges that start at 0 without an `if`.

## The pattern

```cpp
// ① build the running totals once: before[0] = 0, before[i + 1] = before[i] + a[i]
vector<long long> before(n + 1);
for (int i = 0; i < n; i++) before[i + 1] = before[i] + a[i];
// ② turn the question into a value on the before[] scale
long long target = before[start] + budget;            // or: a range sum before[r + 1] - before[l]
// ③ before[] never decreases, so search it
int end = int(upper_bound(before.begin(), before.end(), target) - before.begin()) - 1;
// ④ read the answer: a difference of two totals, or the index found
```

Use `long long`: the totals grow to n × (largest value).

## The map

| step | problem | ① the running total of | ② the target on that scale | ③ search | ④ answer |
|---|---|---|---|---|---|
| 1 | a64_q1_lawn_mowing | grass, and cost (grass + k per cell) | `costBefore[start] + budget` | `upper_bound`, then one step back | grass between `start` and `end` |
| 2 | d65_q1c_ice_cream | money saved per day (the rate changes on some days) | `price`, or `price + savedBy[scamDay]` | `lower_bound` | the day itself |
| 3 | a65_q2a_huge_array | copies of each value, after sorting the values | the position asked | `lower_bound` | the value of that run |

## Problem by problem

{{prob:a64_q1_lawn_mowing}}

**The pattern with two prefix sums.** Mowing cells l..r costs the grass plus k for every cell. Fold the k into the total: `costBefore[i + 1] = costBefore[i] + grass + k`. Then "cost of l..r" is `costBefore[r + 1] − costBefore[l]`, and the farthest affordable end is the last `end` with `costBefore[end] ≤ costBefore[start] + budget`. A second prefix sum `grassBefore` gives the grass mown with one more subtraction.

- ① `grassBefore` and `costBefore`, built in one pass
- ② `limit = costBefore[start] + budget`
- ③ `upper_bound` from `start`, minus one: the last end that is still affordable
- ④ `grassBefore[end] − grassBefore[start]`

{{map:a64_q1_lawn_mowing 1=13-23 2=31-34 3=35 4=36}}

{{prob:d65_q1c_ice_cream}}

**New: the values come as "from day d the rate is r".** Spread them into a per-day rate, then the prefix sum `savedBy[day]` is the money after that day. The scam does not change the totals; it changes the **target**: if he has not reached the price by the scam day, the money saved so far is lost, so he needs `price + savedBy[scamDay]` in total. The rate is positive, so `savedBy` strictly increases and the first day reaching the target is a `lower_bound`.

- ① `savedBy[day] = savedBy[day − 1] + rate`, with `rate` updated on change days
- ② `target = price` or `price + savedBy[scamDay]`
- ③ `lower_bound(savedBy, target)`
- ④ the index found is the day

{{map:d65_q1c_ice_cream 1=15-30 2=38-41 3=42-43 4=44}}

{{prob:a65_q2a_huge_array}}

**New: a prefix sum of counts instead of values.** The array would have up to 2·10⁹ elements, so it is never built. After sorting the runs (value, copies) by value, the sorted huge array is just the runs back to back. The running total of copies, `last[i]`, is the position of the last copy of run i. Position P lies in the first run whose `last` is ≥ P.

- ① sort the runs, then `last[i] = copies of runs 0..i`
- ② the target is the position itself
- ③ `lower_bound(last, position)`
- ④ `runs[run].first`, the value of that run

{{map:a65_q2a_huge_array 1=13-25 2=32 3=33 4=34}}

## Traps

:::warn Mistakes that cost points
- **Off by one between `before[i]` and "sum up to i".** With the `n + 1` layout, `before[i]` covers `a[0..i−1]`; a range l..r is `before[r + 1] − before[l]`. Write this on paper before coding.
- **Overflow.** 10⁵ values of 10⁹ already pass 2³¹. Use `long long` for the totals and for the target.
- **Binary search on prefix sums needs non-negative values.** If some `a[i] < 0`, `before[]` goes up and down and the search is wrong.
- **Searching from the wrong place.** In Lawn Mowing the end must be ≥ start, so the search begins at `costBefore.begin() + start`.
:::
==== th
## ทำงานอย่างไร

Prefix sum (ผลรวมสะสม) เก็บผลรวมของทุกอย่างที่อยู่**ก่อน**แต่ละตำแหน่ง

```diagram
index i            0    1    2    3    4    5
a[i]               3    1    4    1    5
before[i]          0    3    4    8    9   14      before[i] = a[0] + ... + a[i-1]

sum of a[1..3] = 1 + 4 + 1 = 6 = before[4] - before[1] = 9 - 3
```

- **สร้างครั้งเดียว จากซ้ายไปขวา:** `before[0] = 0` (prefix ว่าง) และ `before[i + 1] = before[i] + a[i]` ใช้เวลา O(n)
- **ผลรวมช่วงใด ๆ คือการลบครั้งเดียว:** `a[l] + … + a[r] = before[r + 1] − before[l]` ทุกอย่างก่อน l อยู่ในผลรวมทั้งสองตัว จึงหักล้างกันไป

พลังข้อที่สองของ prefix sum: เมื่อทุก `a[i] ≥ 0` ค่า `before[]` **ไม่เคยลดลง** อาร์เรย์ที่เรียงแล้วคือสิ่งที่ binary search ต้องการพอดี คำถามแบบ "ไปได้ไกลแค่ไหนก่อนผลรวมเกิน X" จึงกลายเป็น `lower_bound` / `upper_bound` ครั้งเดียวบน `before[]`

## ทำไมถึงถูก

:::proof ข้อเท็จจริงสองข้อ
1. **หักล้างกัน (telescoping):** `before[r + 1] − before[l] = (a[0] + … + a[r]) − (a[0] + … + a[l−1]) = a[l] + … + a[r]`
2. **โตทางเดียว:** ถ้าทุก `a[i] ≥ 0` แล้ว `before[i + 1] = before[i] + a[i] ≥ before[i]` ถ้าค่าเป็นบวกแท้ก็โตขึ้นแท้ การทดสอบ "`before[i] ≤ X`" จึงเปลี่ยนจากใช่เป็นไม่ใช่ครั้งเดียว ใช้ binary search ได้ (ดู [Binary search](alg-binary-search.html))
:::

ช่องเพิ่ม `before[0] = 0` คือสิ่งที่ทำให้สูตรใช้ได้กับช่วงที่เริ่มที่ 0 โดยไม่ต้องมี `if`

## รูปแบบโค้ด

```cpp
// ① build the running totals once: before[0] = 0, before[i + 1] = before[i] + a[i]
vector<long long> before(n + 1);
for (int i = 0; i < n; i++) before[i + 1] = before[i] + a[i];
// ② turn the question into a value on the before[] scale
long long target = before[start] + budget;            // or: a range sum before[r + 1] - before[l]
// ③ before[] never decreases, so search it
int end = int(upper_bound(before.begin(), before.end(), target) - before.begin()) - 1;
// ④ read the answer: a difference of two totals, or the index found
```

ใช้ `long long`: ผลรวมโตได้ถึง n × (ค่าที่ใหญ่ที่สุด)

## แผนที่

| ขั้น | โจทย์ | ① ผลรวมสะสมของ | ② เป้าหมายบนสเกลนั้น | ③ ค้นหา | ④ คำตอบ |
|---|---|---|---|---|---|
| 1 | a64_q1_lawn_mowing | หญ้า และค่าตัด (หญ้า + k ต่อช่อง) | `costBefore[start] + budget` | `upper_bound` แล้วถอยหนึ่งช่อง | หญ้าระหว่าง `start` กับ `end` |
| 2 | d65_q1c_ice_cream | เงินที่เก็บได้ต่อวัน (อัตราเปลี่ยนบางวัน) | `price` หรือ `price + savedBy[scamDay]` | `lower_bound` | ตัววันเอง |
| 3 | a65_q2a_huge_array | จำนวนสำเนาของแต่ละค่า หลังเรียงค่า | ตำแหน่งที่ถาม | `lower_bound` | ค่าของ run นั้น |

## ไล่ทีละข้อ

{{prob:a64_q1_lawn_mowing}}

**รูปแบบที่มี prefix sum สองชุด** การตัดช่อง l..r เสียค่าหญ้าบวก k ทุกช่อง รวม k เข้าไปในผลรวมเลย: `costBefore[i + 1] = costBefore[i] + grass + k` แล้ว "ค่าตัด l..r" คือ `costBefore[r + 1] − costBefore[l]` และจุดจบที่ไกลที่สุดที่จ่ายไหวคือ `end` ตัวสุดท้ายที่ `costBefore[end] ≤ costBefore[start] + budget` prefix sum ชุดที่สอง `grassBefore` ให้ปริมาณหญ้าที่ตัดได้ด้วยการลบอีกครั้ง

- ① `grassBefore` และ `costBefore` สร้างในรอบเดียว
- ② `limit = costBefore[start] + budget`
- ③ `upper_bound` เริ่มจาก `start` แล้วลบหนึ่ง: จุดจบสุดท้ายที่ยังจ่ายไหว
- ④ `grassBefore[end] − grassBefore[start]`

{{map:a64_q1_lawn_mowing 1=13-23 2=31-34 3=35 4=36}}

{{prob:d65_q1c_ice_cream}}

**ใหม่: ค่ามาในรูป "ตั้งแต่วัน d อัตราเป็น r"** กระจายเป็นอัตรารายวันก่อน แล้ว prefix sum `savedBy[day]` คือเงินหลังจบวันนั้น การโกงไม่ได้เปลี่ยนผลรวม แต่เปลี่ยน**เป้าหมาย**: ถ้าถึงวันโกงแล้วยังเก็บไม่ถึงราคา เงินที่เก็บมาจะหายไป จึงต้องมีรวม `price + savedBy[scamDay]` อัตราเป็นบวก `savedBy` จึงโตขึ้นแท้ วันแรกที่ถึงเป้าคือ `lower_bound`

- ① `savedBy[day] = savedBy[day − 1] + rate` โดยปรับ `rate` ในวันที่มีการเปลี่ยน
- ② `target = price` หรือ `price + savedBy[scamDay]`
- ③ `lower_bound(savedBy, target)`
- ④ ดัชนีที่พบคือวัน

{{map:d65_q1c_ice_cream 1=15-30 2=38-41 3=42-43 4=44}}

{{prob:a65_q2a_huge_array}}

**ใหม่: prefix sum ของจำนวนนับ แทนค่า** อาร์เรย์จะยาวได้ถึง 2·10⁹ ตัว จึงไม่สร้างเลย หลังเรียง run (ค่า, จำนวนสำเนา) ตามค่า อาร์เรย์ใหญ่ที่เรียงแล้วก็คือ run ต่อกันเป็นแถว ผลรวมสะสมของจำนวนสำเนา `last[i]` คือตำแหน่งของสำเนาตัวสุดท้ายของ run i ตำแหน่ง P อยู่ใน run แรกที่ `last` ≥ P

- ① เรียง run แล้ว `last[i] = จำนวนสำเนาของ run 0..i`
- ② เป้าหมายคือตำแหน่งนั้นเอง
- ③ `lower_bound(last, position)`
- ④ `runs[run].first` ค่าของ run นั้น

{{map:a65_q2a_huge_array 1=13-25 2=32 3=33 4=34}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **คลาดหนึ่งระหว่าง `before[i]` กับ "ผลรวมถึง i"** แบบ `n + 1` ช่อง `before[i]` ครอบคลุม `a[0..i−1]` ช่วง l..r คือ `before[r + 1] − before[l]` เขียนบนกระดาษก่อนเขียนโค้ด
- **Overflow** ค่า 10⁵ ตัว ตัวละ 10⁹ ก็เกิน 2³¹ แล้ว ใช้ `long long` กับผลรวมและเป้าหมาย
- **Binary search บน prefix sum ต้องใช้ค่าที่ไม่ติดลบ** ถ้ามี `a[i] < 0` บางตัว `before[]` จะขึ้น ๆ ลง ๆ และการค้นหาจะผิด
- **ค้นหาจากจุดผิด** ใน Lawn Mowing จุดจบต้อง ≥ start การค้นหาจึงเริ่มที่ `costBefore.begin() + start`
:::
