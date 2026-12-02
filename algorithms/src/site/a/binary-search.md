complexity: O(log n) per question after an O(n log n) sort
==== en
## How it works

Binary search answers one kind of question: **where does a yes/no test switch from yes to no?** It needs the test to switch **only once** along the positions:

```diagram
index          -1     0    1    2    3    4    5     6
value                 2    5    5    8   13   21
a[i] <= 7 ?   (yes)  yes  yes  yes  no   no   no   (no)
                               ▲    ▲
                            left    right        <- where the loop stops
                       (last yes)  (first no)
```

Keep two indices, each with a promise:

- `left`: the test is **yes** here (or `left = -1`, an imaginary yes before the array),
- `right`: the test is **no** here (or `right = n`, an imaginary no after the array).

Look at the middle. Whatever the test says there, the middle can take over the promise of one end, so the gap halves. When the ends are neighbours (`right - left == 1`), `left` is the **last yes** and `right` the **first no**. That boundary is the answer to almost every search question.

| step | left | right | middle | a[middle] | a[middle] ≤ 7? | move |
|---|---|---|---|---|---|---|
| 1 | −1 | 6 | 2 | 5 | yes | left = 2 |
| 2 | 2 | 6 | 4 | 13 | no | right = 4 |
| 3 | 2 | 4 | 3 | 8 | no | right = 3 |
| end | **2** | **3** | | | | gap is 1: stop |

## Why it is correct

:::proof The invariant
Before and after every round: *test(left) is yes and test(right) is no*. The start makes it true for free, because the imaginary ends are never read. Each round replaces one end by `middle` **only with the same answer**, so it stays true. The gap `right − left` shrinks every round, so the loop ends, after at most ⌈log₂(n + 1)⌉ rounds. At the end the two ends touch, so the switch is exactly between them.
:::

`middle = left + (right − left) / 2` is always strictly between the ends when the gap is at least 2, so `a[middle]` is never the imaginary −1 or n. Writing it this way, not as `(left + right) / 2`, also never overflows.

## The pattern

Every solution below has the same four parts. They are marked with the same numbers in the code.

```cpp
// ① put the data in an order where the test switches only once (sort, or a monotone function)
sort(a.begin(), a.end());
// ② two ends with a promise each: test(left) = yes, test(right) = no
int left = -1, right = n;                 // imaginary ends, never read
// ③ halve the gap; middle joins the end that has the same answer
while (right - left > 1) {
    int middle = left + (right - left) / 2;
    if (a[middle] <= x) left = middle;    // the yes/no test
    else right = middle;
}
// ④ read the answer off the boundary: left = last yes, right = first no
```

The C++ library already contains ② and ③ for the two most common tests, so in many solutions the search is a single line:

| you want | test that switches once | library call (an iterator) | hand-written result |
|---|---|---|---|
| first value **≥ x** | `a[i] < x` | `lower_bound(a.begin(), a.end(), x)` | `right` |
| first value **> x** | `a[i] <= x` | `upper_bound(a.begin(), a.end(), x)` | `right` |
| last value **≤ x** | `a[i] <= x` | `upper_bound(...) - 1` | `left` |
| how many in **[lo, hi]** | | `upper_bound(hi) - lower_bound(lo)` | |
| is x present? | | `binary_search(a.begin(), a.end(), x)` | |

## The map

| step | problem | ① what is put in order | ③ the search | ④ the answer is |
|---|---|---|---|---|
| 1 | ex01e3 | given sorted | hand-written, `a[i] <= x` | the value at `left` |
| 2 | ex02e3_bs | given sorted, with repeats | hand-written, `a[i] <= x` | the index `left` (last copy) |
| 3 | d61_q1_ordered_set | a sorted copy of one set | `binary_search` | keep or drop each element |
| 4 | d63_q1b_interval_count | sort the values | `lower_bound` + `upper_bound` | their distance |
| 5 | d63_q1a_hiatus | encode (year, month) as one number, sort | `upper_bound` | the element just before |
| 6 | da68_m_count_value | copy the **values** out of a map, sort | `lower_bound` + `upper_bound` | their distance |
| 7 | da67_m_chocolate_truffle | encode (row, col) as reading order, sort | `lower_bound` | the next one, wrapping round |
| 8 | ex01m3 | nothing to sort: a count that only grows with time | hand-written on the **answer** t | `high` = first time that works |

## Problem by problem

{{prob:ex01e3}}

**The pattern as it is.** The array is already increasing, so ① is just reading it. The test is `sorted[middle] <= x`; the answer is the largest value ≤ x, which is the last yes, so it sits at `left`. If every value is bigger than x, `left` never moved from its imaginary −1, and that is exactly the "−1" the problem wants.

- ① reading an array that is already sorted
- ② `left = -1, right = n`
- ③ the test `sorted[middle] <= x`
- ④ `left == -1 ? -1 : sorted[left]`

{{map:ex01e3 1=13-14 2=21-23 3=24-29 4=30}}

{{prob:ex02e3_bs}}

**New: equal values.** The code is the same loop. Because the test is `<=`, every copy of x answers yes and is pushed to the **left** side, so `left` ends on the **last** copy. Changing `<=` to `<` would move all copies to the right side and give the first copy minus one instead. Choosing the test decides which copy you land on.

- ① sorted with repeats
- ③ `sorted[middle] <= x`: equal values count as yes
- ④ the index `left`; −1 when nothing is ≤ x

{{map:ex02e3_bs 1=13-14 2=21-24 3=25-30 4=31}}

{{prob:d61_q1_ordered_set}}

**New: you sort it yourself, and the library searches.** The sets arrive unsorted and the answer must keep their original order, so sort a **copy** once and ask "is it inside?" with `binary_search` for every element of the other set. That is O((n + m) log n) instead of O(n·m).

- ① `sortedCopy`: sort a copy, keep the original order for the output
- ③ `binary_search` on the copy
- ④ append, or keep, depending on the answer

{{map:d61_q1_ordered_set 1=8-13,18,31 3=22-24,35-37 4=17,25,30,38}}

{{prob:d63_q1b_interval_count}}

**New: two searches make a range.** After sorting, the values inside [p − k, p + k] are one contiguous block. Its start is the first value ≥ p − k (`lower_bound`), its end is the first value > p + k (`upper_bound`), and the count is the distance between the two iterators.

- ① `sort(values)`
- ③ `lower_bound(p - k)` and `upper_bound(p + k)`
- ④ `pastLast - first`

{{map:d63_q1b_interval_count 1=17 3=24-27 4=28}}

{{prob:d63_q1a_hiatus}}

**New: make an order first.** A pair (year, month) is not one number, so binary search cannot compare it directly. `year * 12 + (month − 1)` turns it into one number that grows with time. Then "latest month ≤ asked" is the element **before** `upper_bound(asked)`, the last yes.

- ① encode each pair as one number, then sort
- ③ `upper_bound(asked)`: first month later than asked
- ④ the element before it, or "−1 −1" when there is none, or "0 0" when it is the asked month itself

{{map:d63_q1a_hiatus 1=13-14,20,22 3=30-31 4=32-37}}

{{prob:da68_m_count_value}}

**New: sort by the thing you are asked about.** A `map` is sorted by **key**, but the questions are about **values**. So the order you are given is useless: copy the values out and sort them. Then it is the same two-search range count as step 4.

- ① copy every `entry.second`, sort
- ③ `lower_bound(low)` and `upper_bound(high)`
- ④ the distance, or 0 when `low > high`

{{map:da68_m_count_value @student.h 1=11-15 3=22-24 4=25}}

{{prob:da67_m_chocolate_truffle}}

**New: a 2-D position becomes 1-D, and the order wraps round.** Eating goes in reading order, so cell (row, col) is eaten on step `(row − 1)·cols + (col − 1)` of a round. Sort the favourite steps. The next favourite at or after the current step is `lower_bound`. If there is none in this round, the answer is the first favourite of the **next** round: `favourite[0] + cells`.

- ① encode each favourite as its step in reading order, sort
- ③ `lower_bound(position)`: first favourite ≥ position
- ④ distance to it, or to `favourite[0]` one round later

{{map:da67_m_chocolate_truffle 1=14-16,21,23 3=34-35 4=36-38}}

{{prob:ex01m3}}

**New: search over answers, not over an array.** There is nothing to sort. Instead, `seatedBy(t)` (how many customers are seated by time t) can only grow as t grows, so the test "`seatedBy(t) >= customer`" switches from no to yes exactly once. That is the same picture as before, with **time** as the position. Binary search finds the first t that says yes. The ends: `low = −1` (no one is seated before opening) and `high = (customer − 1) · fastest` (the fastest chef alone is enough by then).

- ① the monotone function `seatedBy(t)`: it plays the role of the sorted array
- ② `low = -1`, `high = (customer - 1) * fastest`
- ③ the test `seatedBy(middle) >= customer`; here yes is on the **right**, so the roles of the ends swap
- ④ `high`: the first time that works

{{map:ex01m3 1=17-25 2=31-35 3=36-41 4=42}}

## Traps

:::warn Mistakes that cost points
- **The test must switch only once.** On unsorted data, or with a function that goes up and down, binary search returns nonsense without any error.
- **Mixing up the ends.** Decide which end holds yes and which holds no before writing the loop; then `left` / `right` at the end is the last yes / first no. Most off-by-one bugs come from not deciding this.
- **Loops that never end.** With `while (left < right)` and `left = middle`, a gap of 1 can repeat forever. `while (right − left > 1)` with imaginary ends avoids it.
- **Overflow.** In ex01m3 the time goes up to about 10¹⁸: use `long long` for the ends, the middle and the count.
- **Dereferencing `end()`.** `lower_bound` may return `end()` (nothing ≥ x). Check before using `*it`, as Chocolate Truffle does.
:::
==== th
## ทำงานอย่างไร

Binary search ตอบคำถามแบบเดียว: **การทดสอบแบบใช่/ไม่ใช่ เปลี่ยนจาก "ใช่" เป็น "ไม่ใช่" ที่ตำแหน่งไหน** โดยการทดสอบต้องเปลี่ยน**เพียงครั้งเดียว**ตลอดแนวตำแหน่ง

```diagram
index          -1     0    1    2    3    4    5     6
value                 2    5    5    8   13   21
a[i] <= 7 ?   (yes)  yes  yes  yes  no   no   no   (no)
                               ▲    ▲
                            left    right        <- where the loop stops
                       (last yes)  (first no)
```

เก็บดัชนีสองตัว แต่ละตัวมีคำสัญญา

- `left`: ที่นี่การทดสอบได้ **ใช่** (หรือ `left = -1` คือ "ใช่" สมมติก่อนต้นอาร์เรย์)
- `right`: ที่นี่การทดสอบได้ **ไม่ใช่** (หรือ `right = n` คือ "ไม่ใช่" สมมติหลังท้ายอาร์เรย์)

ดูตรงกลาง ไม่ว่าผลที่ตรงกลางเป็นอะไร ตรงกลางจะรับคำสัญญาของปลายข้างหนึ่งไปได้ ช่องว่างจึงลดลงครึ่งหนึ่ง เมื่อปลายทั้งสองติดกัน (`right - left == 1`) `left` คือ **"ใช่" ตัวสุดท้าย** และ `right` คือ **"ไม่ใช่" ตัวแรก** รอยต่อนี้คือคำตอบของคำถามค้นหาเกือบทุกแบบ

| รอบ | left | right | middle | a[middle] | a[middle] ≤ 7? | ขยับ |
|---|---|---|---|---|---|---|
| 1 | −1 | 6 | 2 | 5 | ใช่ | left = 2 |
| 2 | 2 | 6 | 4 | 13 | ไม่ใช่ | right = 4 |
| 3 | 2 | 4 | 3 | 8 | ไม่ใช่ | right = 3 |
| จบ | **2** | **3** | | | | ช่องว่างเหลือ 1: หยุด |

## ทำไมถึงถูก

:::proof Invariant (สิ่งที่จริงเสมอ)
ก่อนและหลังทุกรอบ: *test(left) เป็นใช่ และ test(right) เป็นไม่ใช่* ตอนเริ่มเป็นจริงฟรี ๆ เพราะปลายสมมติไม่เคยถูกอ่าน ทุกรอบแทนปลายข้างหนึ่งด้วย `middle` **เฉพาะเมื่อได้คำตอบเดียวกัน** จึงยังจริงอยู่ ช่องว่าง `right − left` ลดลงทุกรอบ ลูปจึงจบภายใน ⌈log₂(n + 1)⌉ รอบ ตอนจบปลายทั้งสองติดกัน จุดเปลี่ยนจึงอยู่ระหว่างสองปลายพอดี
:::

`middle = left + (right − left) / 2` อยู่ระหว่างสองปลายเสมอเมื่อช่องว่างอย่างน้อย 2 ดังนั้น `a[middle]` ไม่เคยเป็นตำแหน่งสมมติ −1 หรือ n และการเขียนแบบนี้แทน `(left + right) / 2` ไม่มีทาง overflow

## รูปแบบโค้ด

ทุกเฉลยด้านล่างมีสี่ส่วนเหมือนกัน และทำเครื่องหมายด้วยหมายเลขเดียวกันในโค้ด

```cpp
// ① put the data in an order where the test switches only once (sort, or a monotone function)
sort(a.begin(), a.end());
// ② two ends with a promise each: test(left) = yes, test(right) = no
int left = -1, right = n;                 // imaginary ends, never read
// ③ halve the gap; middle joins the end that has the same answer
while (right - left > 1) {
    int middle = left + (right - left) / 2;
    if (a[middle] <= x) left = middle;    // the yes/no test
    else right = middle;
}
// ④ read the answer off the boundary: left = last yes, right = first no
```

ไลบรารี C++ มีส่วน ② และ ③ สำเร็จรูปสำหรับการทดสอบสองแบบที่พบบ่อยที่สุด หลายเฉลยจึงค้นหาด้วยบรรทัดเดียว

| ต้องการ | การทดสอบที่เปลี่ยนครั้งเดียว | คำสั่งในไลบรารี (ได้ iterator) | ผลแบบเขียนเอง |
|---|---|---|---|
| ค่าแรกที่ **≥ x** | `a[i] < x` | `lower_bound(a.begin(), a.end(), x)` | `right` |
| ค่าแรกที่ **> x** | `a[i] <= x` | `upper_bound(a.begin(), a.end(), x)` | `right` |
| ค่าสุดท้ายที่ **≤ x** | `a[i] <= x` | `upper_bound(...) - 1` | `left` |
| มีกี่ตัวใน **[lo, hi]** | | `upper_bound(hi) - lower_bound(lo)` | |
| มี x ไหม | | `binary_search(a.begin(), a.end(), x)` | |

## แผนที่

| ขั้น | โจทย์ | ① อะไรถูกจัดให้เรียง | ③ การค้นหา | ④ คำตอบคือ |
|---|---|---|---|---|
| 1 | ex01e3 | เรียงมาแล้ว | เขียนเอง `a[i] <= x` | ค่าที่ `left` |
| 2 | ex02e3_bs | เรียงมาแล้ว มีค่าซ้ำ | เขียนเอง `a[i] <= x` | ดัชนี `left` (ตัวซ้ำตัวสุดท้าย) |
| 3 | d61_q1_ordered_set | สำเนาที่เรียงของเซตหนึ่ง | `binary_search` | เก็บหรือทิ้งแต่ละตัว |
| 4 | d63_q1b_interval_count | เรียงค่า | `lower_bound` + `upper_bound` | ระยะห่างของสองตำแหน่ง |
| 5 | d63_q1a_hiatus | แปลง (ปี, เดือน) เป็นเลขตัวเดียว แล้วเรียง | `upper_bound` | ตัวที่อยู่ก่อนหน้า |
| 6 | da68_m_count_value | คัด **value** ออกจาก map แล้วเรียง | `lower_bound` + `upper_bound` | ระยะห่างของสองตำแหน่ง |
| 7 | da67_m_chocolate_truffle | แปลง (แถว, คอลัมน์) เป็นลำดับการอ่าน แล้วเรียง | `lower_bound` | ตัวถัดไป วนรอบได้ |
| 8 | ex01m3 | ไม่ต้องเรียง: จำนวนที่โตขึ้นตามเวลาเท่านั้น | เขียนเอง บน**คำตอบ** t | `high` = เวลาแรกที่ใช้ได้ |

## ไล่ทีละข้อ

{{prob:ex01e3}}

**รูปแบบตรงตัว** อาร์เรย์เรียงจากน้อยไปมากอยู่แล้ว ส่วน ① จึงแค่อ่านเข้ามา การทดสอบคือ `sorted[middle] <= x` คำตอบคือค่าที่มากที่สุดที่ ≤ x ซึ่งคือ "ใช่" ตัวสุดท้าย จึงอยู่ที่ `left` ถ้าทุกค่ามากกว่า x `left` จะไม่ขยับจาก −1 สมมติเลย ซึ่งตรงกับ "−1" ที่โจทย์ต้องการพอดี

- ① อ่านอาร์เรย์ที่เรียงมาแล้ว
- ② `left = -1, right = n`
- ③ การทดสอบ `sorted[middle] <= x`
- ④ `left == -1 ? -1 : sorted[left]`

{{map:ex01e3 1=13-14 2=21-23 3=24-29 4=30}}

{{prob:ex02e3_bs}}

**ใหม่: ค่าซ้ำ** โค้ดเป็นลูปเดิม เพราะการทดสอบใช้ `<=` ทุกตัวที่เท่ากับ x ได้ "ใช่" และถูกดันไปฝั่ง **left** `left` จึงจบที่ตัวซ้ำ**ตัวสุดท้าย** ถ้าเปลี่ยน `<=` เป็น `<` ตัวซ้ำทั้งหมดจะไปอยู่ฝั่งขวา และได้ตำแหน่งก่อนตัวซ้ำตัวแรกแทน การเลือกการทดสอบเป็นตัวกำหนดว่าจะได้ตัวซ้ำตัวไหน

- ① เรียงแล้วแต่มีค่าซ้ำ
- ③ `sorted[middle] <= x`: ค่าที่เท่ากันนับเป็นใช่
- ④ ดัชนี `left` เป็น −1 เมื่อไม่มีค่าไหน ≤ x

{{map:ex02e3_bs 1=13-14 2=21-24 3=25-30 4=31}}

{{prob:d61_q1_ordered_set}}

**ใหม่: เรียงเอง แล้วให้ไลบรารีค้นหา** เซตไม่ได้เรียงมา และคำตอบต้องรักษาลำดับเดิม จึงเรียง**สำเนา**ครั้งเดียว แล้วถาม "อยู่ข้างในไหม" ด้วย `binary_search` สำหรับทุกตัวของอีกเซต ได้ O((n + m) log n) แทน O(n·m)

- ① `sortedCopy`: เรียงสำเนา เก็บลำดับเดิมไว้ใช้ตอนตอบ
- ③ `binary_search` บนสำเนา
- ④ เพิ่มหรือเก็บ ตามคำตอบ

{{map:d61_q1_ordered_set 1=8-13,18,31 3=22-24,35-37 4=17,25,30,38}}

{{prob:d63_q1b_interval_count}}

**ใหม่: ค้นหาสองครั้งได้หนึ่งช่วง** หลังเรียง ค่าที่อยู่ใน [p − k, p + k] เป็นก้อนเดียวต่อกัน จุดเริ่มคือค่าแรกที่ ≥ p − k (`lower_bound`) จุดจบคือค่าแรกที่ > p + k (`upper_bound`) จำนวนคือระยะห่างของสอง iterator

- ① `sort(values)`
- ③ `lower_bound(p - k)` และ `upper_bound(p + k)`
- ④ `pastLast - first`

{{map:d63_q1b_interval_count 1=17 3=24-27 4=28}}

{{prob:d63_q1a_hiatus}}

**ใหม่: สร้างลำดับก่อน** คู่ (ปี, เดือน) ไม่ใช่ตัวเลขตัวเดียว binary search จึงเปรียบเทียบตรง ๆ ไม่ได้ `year * 12 + (month − 1)` แปลงเป็นเลขตัวเดียวที่โตตามเวลา จากนั้น "เดือนล่าสุดที่ ≤ เดือนที่ถาม" คือตัว**ก่อน** `upper_bound(asked)` นั่นคือ "ใช่" ตัวสุดท้าย

- ① แปลงแต่ละคู่เป็นเลขตัวเดียว แล้วเรียง
- ③ `upper_bound(asked)`: เดือนแรกที่หลังเดือนที่ถาม
- ④ ตัวก่อนหน้านั้น หรือ "−1 −1" เมื่อไม่มี หรือ "0 0" เมื่อเป็นเดือนที่ถามพอดี

{{map:d63_q1a_hiatus 1=13-14,20,22 3=30-31 4=32-37}}

{{prob:da68_m_count_value}}

**ใหม่: เรียงตามสิ่งที่ถูกถาม** `map` เรียงตาม **key** แต่คำถามถามเรื่อง **value** ลำดับที่ได้มาจึงใช้ไม่ได้ คัด value ออกมาแล้วเรียง จากนั้นก็คือการนับในช่วงด้วยการค้นหาสองครั้งเหมือนขั้นที่ 4

- ① คัด `entry.second` ทุกตัว แล้วเรียง
- ③ `lower_bound(low)` และ `upper_bound(high)`
- ④ ระยะห่าง หรือ 0 เมื่อ `low > high`

{{map:da68_m_count_value @student.h 1=11-15 3=22-24 4=25}}

{{prob:da67_m_chocolate_truffle}}

**ใหม่: ตำแหน่ง 2 มิติกลายเป็น 1 มิติ และลำดับวนรอบ** การกินเป็นไปตามลำดับการอ่าน ช่อง (row, col) จึงถูกกินที่ขั้น `(row − 1)·cols + (col − 1)` ของแต่ละรอบ เรียงขั้นของช่องโปรด ช่องโปรดถัดไปที่ ≥ ขั้นปัจจุบันคือ `lower_bound` ถ้ารอบนี้ไม่มีแล้ว คำตอบคือช่องโปรดแรกของรอบ**ถัดไป**: `favourite[0] + cells`

- ① แปลงช่องโปรดเป็นขั้นตามลำดับการอ่าน แล้วเรียง
- ③ `lower_bound(position)`: ช่องโปรดแรกที่ ≥ position
- ④ ระยะถึงตัวนั้น หรือถึง `favourite[0]` ในรอบถัดไป

{{map:da67_m_chocolate_truffle 1=14-16,21,23 3=34-35 4=36-38}}

{{prob:ex01m3}}

**ใหม่: ค้นหาบนคำตอบ ไม่ใช่บนอาร์เรย์** ไม่มีอะไรให้เรียง แต่ `seatedBy(t)` (จำนวนลูกค้าที่ได้นั่งภายในเวลา t) โตขึ้นได้อย่างเดียวเมื่อ t โตขึ้น การทดสอบ "`seatedBy(t) >= customer`" จึงเปลี่ยนจากไม่ใช่เป็นใช่ครั้งเดียว ภาพเดิมทุกอย่าง แค่ใช้**เวลา**เป็นตำแหน่ง binary search หา t แรกที่ได้ใช่ ปลายทั้งสอง: `low = −1` (ก่อนร้านเปิดยังไม่มีใครได้นั่ง) และ `high = (customer − 1) · fastest` (พ่อครัวที่เร็วที่สุดคนเดียวก็พอแล้ว)

- ① ฟังก์ชันที่โตทางเดียว `seatedBy(t)` ทำหน้าที่แทนอาร์เรย์ที่เรียงแล้ว
- ② `low = -1`, `high = (customer - 1) * fastest`
- ③ การทดสอบ `seatedBy(middle) >= customer` ที่นี่ "ใช่" อยู่ฝั่ง**ขวา** บทบาทของสองปลายจึงสลับกัน
- ④ `high`: เวลาแรกที่ใช้ได้

{{map:ex01m3 1=17-25 2=31-35 3=36-41 4=42}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **การทดสอบต้องเปลี่ยนครั้งเดียว** ถ้าข้อมูลไม่เรียง หรือฟังก์ชันขึ้น ๆ ลง ๆ binary search จะคืนค่ามั่ว ๆ โดยไม่มี error
- **สลับปลายผิด** ตัดสินใจก่อนเขียนลูปว่าปลายไหนถือ "ใช่" ปลายไหนถือ "ไม่ใช่" แล้วตอนจบ `left` / `right` คือใช่ตัวสุดท้าย / ไม่ใช่ตัวแรก บั๊กคลาดหนึ่งส่วนใหญ่มาจากการไม่ตัดสินใจเรื่องนี้
- **ลูปไม่จบ** ถ้าใช้ `while (left < right)` คู่กับ `left = middle` ช่องว่าง 1 อาจวนซ้ำไม่จบ `while (right − left > 1)` กับปลายสมมติหลีกเลี่ยงปัญหานี้
- **Overflow** ใน ex01m3 เวลาไปได้ถึงราว 10¹⁸ ใช้ `long long` กับปลาย ตรงกลาง และตัวนับ
- **อ่านค่าที่ `end()`** `lower_bound` อาจคืน `end()` (ไม่มีค่าไหน ≥ x) ต้องตรวจก่อนใช้ `*it` เหมือนที่ Chocolate Truffle ทำ
:::
