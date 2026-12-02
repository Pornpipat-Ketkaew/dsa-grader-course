complexity: O(items × target) time, O(target) memory
==== en
## How it works

Knapsack-style DP answers questions about **choosing items so that a total hits (or stays under) a target**: the cheapest way to reach weight W, the number of ways to reach sum S. The table is indexed by the **total**, and the items are added **one at a time**:

```diagram
items: 2, 3                 table[total] after each item (true = reachable)
total            0  1  2  3  4  5
start            T  .  .  .  .  .        only the empty set
after item 2     T  .  T  .  .  .        table[t] |= table[t - 2]
after item 3     T  .  T  T  .  T        table[t] |= table[t - 3]   (5 = 2 + 3)
```

After processing items 1..i, `table[t]` describes **only sets made of those items**. Adding item i + 1 means: every total t can now also be reached from `t − weight` by taking the new item.

The direction of the inner loop decides how often an item may be used:

| loop over totals | `table[t − weight]` already includes the new item? | meaning |
|---|---|---|
| **downward** (target → weight) | no | each item **at most once** (0/1 knapsack) |
| **upward** (weight → target) | yes | each item **any number of times** |
| two arrays (`ways` → `next`) | no, by construction | exactly one more item per layer |

## Why it is correct

:::proof Every set is counted once, in item order
Any set of items can be built by deciding the items in input order. After item i, the table entry for t covers exactly the sets of items 1..i with total t: either item i is not in the set (the old value) or it is (the value at `t − weight` **before** item i). For counting, these two cases do not overlap, so their sum is exact; for minimum price, the better of the two is the best. Walking downward makes `table[t − weight]` still the "before item i" value.
:::

The same idea counts **partitions**: put the part sizes in the outer loop (smallest first) and every multiset is built in sorted order, so each sequence is counted once, never once per permutation.

## The pattern

```cpp
// ① the table indexed by the total
vector<long long> best(target + 1, IMPOSSIBLE);
// ② the empty set reaches total 0
best[0] = 0;
// ③ items one at a time; totals downward so each item is used at most once
for (int item = 0; item < n; item++)
    for (int total = target; total >= weight[item]; total--)
        // ④ without the item, or with it on top of best[total - weight]
        if (best[total - weight[item]] != IMPOSSIBLE)
            best[total] = min_or_set(best[total], best[total - weight[item]] + price[item]);
// ⑤ the answer
cout << best[target] << '\n';
```

## The map

| step | problem | ① table[total] = | ③ items / direction | ④ transition |
|---|---|---|---|---|
| 1 | da68_f2_zero_one_subset_sum | ways to fill the 1s so far to that sum | one layer per 1, two arrays | `next[sum + value] += ways[sum]`, value 1..K |
| 2 | da68_f2_sackknap | cheapest price for **exactly** that weight | items once, totals **downward** | `min(cheapest[t], cheapest[t − w] + price)` |
| 3 | ex07e2_iss | non-decreasing sequences with that sum | part sizes 1..n, sums **upward** | `ways[sum] += ways[sum − part]` |

## Problem by problem

{{prob:da68_f2_zero_one_subset_sum}}

**First reduce, then a layered table.** A 0 adds nothing and the positions of the 1s do not matter, so only the number of 1s counts. Each 1 becomes a value 1..K, so the question is "in how many ways can `ones` values in 1..K add up to S?". Each layer adds one more value; using a separate `next` array guarantees exactly one value per layer.

- ① `ones` (the zeros are ignored) and `ways[sum]`
- ② `ways[0] = 1`
- ③ `filled = 1..ones`, then every sum, then every value 1..maxValue
- ④ `next[sum + value] += ways[sum]`, then `ways = next`
- ⑤ `ways[target]`

{{map:da68_f2_zero_one_subset_sum 1=10-18 2=19 3=20-27 4=28,30 5=32}}

{{prob:da68_f2_sackknap}}

**The 0/1 knapsack, with an exact target.** `cheapest[w]` is the lowest price of a set weighing **exactly** w, or `IMPOSSIBLE`. One array is enough because the totals are walked **downward**: `cheapest[total − weight]` has not been updated for this item yet, so the item is used at most once.

- ① `cheapest[weight]`, starting `IMPOSSIBLE`
- ② `cheapest[0] = 0`
- ③ every item; `total = target` down to `weight` (int, counting down)
- ④ if `without` is possible: keep the cheaper of the old value and `without + price`
- ⑤ `cheapest[target]` (−1 if impossible)

{{map:da68_f2_sackknap 1=5,12-13 2=14 3=15-22 4=23-25 5=28}}

{{prob:ex07e2_iss}}

**New: unlimited items, and order must not count twice.** A non-decreasing sequence is a partition of N written in sorted order. Put the part sizes in the **outer** loop, smallest first, so each partition is built in exactly one order. The sums go **upward**, so `ways[sum − part]` may already use `part`: a part can repeat.

- ① `ways[sum]` using parts 1..part
- ② `ways[0] = 1`
- ③ `part = 1..n` outside, `sum = part..n` upward inside
- ④ `ways[sum] += ways[sum − part]`
- ⑤ `ways[n]`

{{map:ex07e2_iss 1=10-11 2=12 3=13-17 4=18 5=20}}

## Traps

:::warn Mistakes that cost points
- **Upward loop in a 0/1 knapsack.** Then an item is reused and the price is too low. Downward for "at most once".
- **Swapping the loops when counting.** Sums outside and parts inside counts **ordered** sequences (1+2 and 2+1 twice). Parts outside counts each multiset once.
- **"Exactly W" vs "at most W".** For exactly W, start every entry except 0 as impossible; for at most W, start them all at 0.
- **Overflow in counts.** Integer Sequence Sum grows fast: use `long long` (or the modulus the problem gives).
:::
==== th
## ทำงานอย่างไร

DP แบบ knapsack ตอบคำถามเรื่อง**การเลือกของให้ผลรวมถึง (หรือไม่เกิน) เป้าหมาย**: วิธีที่ถูกที่สุดที่ได้น้ำหนัก W หรือจำนวนวิธีที่ได้ผลรวม S ตารางใช้**ผลรวม**เป็นดัชนี และเพิ่มของ**ทีละชิ้น**

```diagram
items: 2, 3                 table[total] after each item (true = reachable)
total            0  1  2  3  4  5
start            T  .  .  .  .  .        only the empty set
after item 2     T  .  T  .  .  .        table[t] |= table[t - 2]
after item 3     T  .  T  T  .  T        table[t] |= table[t - 3]   (5 = 2 + 3)
```

หลังพิจารณาของชิ้นที่ 1..i แล้ว `table[t]` อธิบาย**เฉพาะเซตที่ทำจากของเหล่านั้น** การเพิ่มชิ้นที่ i + 1 หมายถึง: ผลรวม t ทุกค่าตอนนี้ไปถึงได้จาก `t − weight` ด้วยการหยิบของชิ้นใหม่

ทิศของลูปข้างในกำหนดว่าของชิ้นหนึ่งใช้ได้กี่ครั้ง

| ลูปผลรวม | `table[t − weight]` รวมของชิ้นใหม่แล้วหรือยัง | ความหมาย |
|---|---|---|
| **ลง** (target → weight) | ยัง | ของแต่ละชิ้น**ไม่เกินหนึ่งครั้ง** (0/1 knapsack) |
| **ขึ้น** (weight → target) | แล้ว | ของแต่ละชิ้น**กี่ครั้งก็ได้** |
| สองอาร์เรย์ (`ways` → `next`) | ยัง ตามโครงสร้าง | เพิ่มของหนึ่งชิ้นพอดีต่อชั้น |

## ทำไมถึงถูก

:::proof ทุกเซตถูกนับครั้งเดียว ตามลำดับของ
เซตของใด ๆ สร้างได้โดยตัดสินของตามลำดับที่ให้มา หลังชิ้นที่ i ช่องของ t ครอบคลุมเซตของชิ้น 1..i ที่มีผลรวม t พอดี: ชิ้น i ไม่อยู่ในเซต (ค่าเดิม) หรืออยู่ (ค่าที่ `t − weight` **ก่อน**ชิ้น i) สำหรับการนับ สองกรณีนี้ไม่ซ้อนกัน ผลรวมจึงถูกต้อง สำหรับราคาต่ำสุด ค่าที่ดีกว่าของสองกรณีคือค่าที่ดีที่สุด การเดินลงทำให้ `table[t − weight]` ยังเป็นค่า "ก่อนชิ้น i"
:::

แนวคิดเดียวกันนับ **partition** ได้: ใส่ขนาดชิ้นในลูปนอก (เล็กก่อน) ทุก multiset จะถูกสร้างตามลำดับที่เรียงแล้ว แต่ละลำดับจึงถูกนับครั้งเดียว ไม่ใช่ครั้งละหนึ่ง permutation

## รูปแบบโค้ด

```cpp
// ① the table indexed by the total
vector<long long> best(target + 1, IMPOSSIBLE);
// ② the empty set reaches total 0
best[0] = 0;
// ③ items one at a time; totals downward so each item is used at most once
for (int item = 0; item < n; item++)
    for (int total = target; total >= weight[item]; total--)
        // ④ without the item, or with it on top of best[total - weight]
        if (best[total - weight[item]] != IMPOSSIBLE)
            best[total] = min_or_set(best[total], best[total - weight[item]] + price[item]);
// ⑤ the answer
cout << best[target] << '\n';
```

## แผนที่

| ขั้น | โจทย์ | ① table[total] = | ③ ของ / ทิศ | ④ การเปลี่ยนสถานะ |
|---|---|---|---|---|
| 1 | da68_f2_zero_one_subset_sum | จำนวนวิธีเติม 1 ที่ผ่านมาให้ได้ผลรวมนั้น | หนึ่งชั้นต่อ 1 หนึ่งตัว สองอาร์เรย์ | `next[sum + value] += ways[sum]` value 1..K |
| 2 | da68_f2_sackknap | ราคาถูกที่สุดสำหรับน้ำหนักนั้น**พอดี** | ของครั้งเดียว ผลรวม**ลง** | `min(cheapest[t], cheapest[t − w] + price)` |
| 3 | ex07e2_iss | ลำดับไม่ลดที่มีผลรวมนั้น | ขนาดชิ้น 1..n ผลรวม**ขึ้น** | `ways[sum] += ways[sum − part]` |

## ไล่ทีละข้อ

{{prob:da68_f2_zero_one_subset_sum}}

**ลดรูปก่อน แล้วใช้ตารางเป็นชั้น** 0 ไม่ได้เพิ่มอะไร และตำแหน่งของ 1 ไม่สำคัญ สำคัญแค่จำนวน 1 ทุก 1 กลายเป็นค่า 1..K คำถามจึงเป็น "ค่า `ones` ตัวในช่วง 1..K รวมกันได้ S กี่วิธี" แต่ละชั้นเพิ่มค่าหนึ่งตัว การใช้อาร์เรย์ `next` แยกรับประกันว่าเพิ่มค่าหนึ่งตัวพอดีต่อชั้น

- ① `ones` (ไม่สนใจ 0) และ `ways[sum]`
- ② `ways[0] = 1`
- ③ `filled = 1..ones` แล้วทุกผลรวม แล้วทุกค่า 1..maxValue
- ④ `next[sum + value] += ways[sum]` แล้ว `ways = next`
- ⑤ `ways[target]`

{{map:da68_f2_zero_one_subset_sum 1=10-18 2=19 3=20-27 4=28,30 5=32}}

{{prob:da68_f2_sackknap}}

**0/1 knapsack ที่เป้าหมายต้องพอดี** `cheapest[w]` คือราคาต่ำสุดของเซตที่หนัก w **พอดี** หรือ `IMPOSSIBLE` อาร์เรย์เดียวพอเพราะเดินผลรวม**ลง**: `cheapest[total − weight]` ยังไม่ถูกอัปเดตสำหรับของชิ้นนี้ ของจึงถูกใช้ไม่เกินหนึ่งครั้ง

- ① `cheapest[weight]` เริ่มเป็น `IMPOSSIBLE`
- ② `cheapest[0] = 0`
- ③ ของทุกชิ้น `total = target` ลงถึง `weight` (int นับถอยหลัง)
- ④ ถ้า `without` เป็นไปได้: เก็บค่าที่ถูกกว่าระหว่างค่าเดิมกับ `without + price`
- ⑤ `cheapest[target]` (−1 ถ้าเป็นไปไม่ได้)

{{map:da68_f2_sackknap 1=5,12-13 2=14 3=15-22 4=23-25 5=28}}

{{prob:ex07e2_iss}}

**ใหม่: ของไม่จำกัด และลำดับต้องไม่ทำให้นับซ้ำ** ลำดับไม่ลดคือ partition ของ N ที่เขียนเรียงแล้ว ใส่ขนาดชิ้นใน**ลูปนอก** เล็กก่อน แต่ละ partition จึงถูกสร้างในลำดับเดียว ผลรวมเดิน**ขึ้น** `ways[sum − part]` จึงอาจใช้ `part` แล้ว ชิ้นหนึ่งซ้ำได้

- ① `ways[sum]` ที่ใช้ชิ้นขนาด 1..part
- ② `ways[0] = 1`
- ③ `part = 1..n` ข้างนอก `sum = part..n` ขึ้นข้างใน
- ④ `ways[sum] += ways[sum − part]`
- ⑤ `ways[n]`

{{map:ex07e2_iss 1=10-11 2=12 3=13-17 4=18 5=20}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **ลูปขึ้นใน 0/1 knapsack** ของจะถูกใช้ซ้ำและราคาต่ำเกินจริง ใช้ลูปลงสำหรับ "ไม่เกินหนึ่งครั้ง"
- **สลับลูปตอนนับ** ผลรวมข้างนอกและชิ้นข้างในนับลำดับที่**มีลำดับ** (1+2 กับ 2+1 นับสองครั้ง) ชิ้นข้างนอกนับแต่ละ multiset ครั้งเดียว
- **"พอดี W" กับ "ไม่เกิน W"** ถ้าพอดี W ให้ทุกช่องยกเว้น 0 เริ่มเป็นเป็นไปไม่ได้ ถ้าไม่เกิน W ให้ทุกช่องเริ่มที่ 0
- **Overflow ในจำนวนนับ** Integer Sequence Sum โตเร็ว ใช้ `long long` (หรือ mod ตามที่โจทย์ให้)
:::
