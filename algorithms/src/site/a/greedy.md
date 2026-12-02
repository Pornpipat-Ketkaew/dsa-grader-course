complexity: O(n log n) for the sort, then O(n) for the scan
==== en
## How it works

A greedy algorithm builds the answer by repeatedly taking **the choice that looks best right now**, and never reconsiders it. Almost always it has the same shape: sort by the right key, then scan once.

```diagram
classes sorted by finish:   [1,3]  [2,5]  [4,6]  [6,8]  [5,9]
                              take   skip   take   take   skip
                              ^ ends at 3   ^ starts 4 >= 3, ends 6
                                                   ^ starts 6 >= 6, ends 8
lastFinish:                    3      3      6      8      8        answer: 3 classes
```

The whole difficulty is **choosing the key**. Several keys always look reasonable; usually only one is right, and the others lose on a small input:

| problem | wrong key that looks fine | right key |
|---|---|---|
| most non-overlapping classes | earliest start, shortest class | **earliest finish** |
| fractional knapsack | highest price, lightest item | **price per unit of weight** |
| fewest lamps for points | lamp on the point itself | **as far right as still covers the leftmost dark point** |

## Why it is correct

:::proof The exchange argument
Take any optimal answer. Look at the first place where it differs from the greedy choice. Replace its choice with the greedy one: show the answer stays **valid** and **no worse**. Repeating this turns the optimal answer into the greedy answer without ever making it worse, so the greedy answer is optimal too.

Example (earliest finish): an optimal schedule starts with some class c. The greedy class g finishes no later than c, so swapping c for g frees at least as much time for the rest: still valid, same count.
:::

If you cannot find the exchange argument, look for a **counterexample** with 2 or 3 items. That is the quickest way to reject a wrong key (Class Selection, the midterm version).

## The pattern

```cpp
// ① sort by the key the exchange argument justifies
sort(items.begin(), items.end());
// ② what has been taken so far, in one or two variables
int taken = 0, lastFinish = INT_MIN;
// ③ one scan in key order: take the item if it still fits, never undo
for (int index = 0; index < n; index++) {
    if (items[index].start >= lastFinish) {
        taken++;
        lastFinish = items[index].finish;
    }
}
// ④ the answer
cout << taken << '\n';
```

## The map

| step | problem | ① key | ② state | ③ take it when | ④ answer |
|---|---|---|---|---|---|
| 1 | ex04e1_interval | finish time | `lastFinish` | it starts at or after `lastFinish` | count |
| 2 | a58_m_p4 | finish time | `lastFinish` | the same | count (the lesson: reject other keys) |
| 3 | ex04e2_fknapsack | price / weight, largest first | `room` | whole if it fits, else the fraction that fills the bag | total value |
| 4 | a60b_mid_p1_buffet | position | `litUpTo` | a food is still dark: lamp at food + w | number of lamps |
| 5 | da67_m2_dungeon | cost, per item type | `nextUnused[type]`, `power` | every needed item: the cheapest unused dungeon | first boss you cannot finish |
| 6 | da68_f_game_of_trades | profit per unit (bucketed) | `limit` | most profitable units first | total profit |

## Problem by problem

{{prob:ex04e1_interval}}

**The textbook greedy.** Sort by finish time and keep every class that starts at or after the finish of the last kept class. Storing the pair as (finish, start) makes the default `sort` order by finish.

- ① `sort(classes)` with finish first in the pair
- ② `chosen`, `lastFinish`
- ③ keep a class if `start >= lastFinish`
- ④ `chosen`

{{map:ex04e1_interval 1=12-17 2=19-20 3=21-27 4=28}}

{{prob:a58_m_p4}}

**Same code, different lesson.** The task is the same as Class Selection, so the same code is correct. What this exam version trains is **rejecting** the tempting keys: earliest start loses to one long class covering many short ones; shortest class loses when a short class overlaps two others; fewest overlaps also has a small counterexample (see the full page).

- ① finish time
- ② `lastFinish`
- ③ starts at or after `lastFinish`
- ④ the count

{{map:a58_m_p4 1=12-17 2=19-20 3=21-27 4=28}}

{{prob:ex04e2_fknapsack}}

**New: the key is a ratio.** When items can be cut, every unit of weight should carry as much value as possible, so take items by price per weight, largest first. Compare `price[a] * weight[b] > price[b] * weight[a]` instead of dividing. The last item that does not fit is taken as a fraction, and the scan stops.

- ① indices sorted by price / weight
- ② `room` left in the bag
- ③ whole item if it fits, else `price * room / weight` and stop
- ④ `total` with 4 decimals

{{map:ex04e2_fknapsack 1=18-23 2=25 3=26-36 4=37}}

{{prob:a60b_mid_p1_buffet}}

**New: push the choice as far as it can go.** The leftmost dark food must be lit by some lamp within w of it. Among those lamps, the one at `food + w` lights everything the others light **to the right**, so it is never worse (an exchange argument in one line). Place it, skip all food it covers, repeat.

- ① sort the food positions
- ② `litUpTo`
- ③ a food beyond `litUpTo`: one lamp at `food + reach`, now lit up to `lampAt + reach`
- ④ `lamps`

{{map:a60b_mid_p1_buffet 1=14 2=16-17 3=18-26 4=27}}

{{prob:da67_m2_dungeon}}

**New: one greedy per type.** Every needed item costs one new dungeon of its type, and which dungeon you pick does not affect other types. So for each type, always pay the cheapest unused one: sort each type's costs once and keep a pointer `nextUnused[type]`. Stop at the first item that has no dungeon left or makes the power negative.

- ① sort the costs of each type
- ② `nextUnused[type]` and `power`
- ③ for every item of every boss in order: pay `costOfType[type][nextUnused[type]++]`
- ④ the first boss that cannot be finished, or all bosses

{{map:da67_m2_dungeon 1=12-20 2=21 3=23-41 4=42}}

{{prob:da68_f_game_of_trades}}

**New: compute the value first, then the greedy is trivial.** Every unit is independent; its best profit is the best buy price among NPCs **other than the seller**, minus the sell price. Keeping the best and second-best buyer per item gives "best except the seller" in O(1). Profits are 1..999, so bucket the units by profit (a counting sort) and take the most profitable first, up to the limit.

- ① profit of every unit, counted into `unitsWithProfit[profit]`
- ② `limit` (units still allowed)
- ③ profit from 999 down: take `min(limit, units)`
- ④ `total`

{{map:da68_f_game_of_trades 1=24-41 2=43 3=42,44-48 4=49}}

## Traps

:::warn Mistakes that cost points
- **A plausible key without proof.** Try two or three tiny inputs against brute force before trusting a greedy.
- **Strict vs non-strict comparison.** A class may start exactly when the previous one ends: `>=`, not `>`.
- **Dividing to compare ratios.** Floating-point ties sort unpredictably; cross-multiply instead.
- **Greedy where it does not apply.** 0/1 knapsack (items cannot be cut) is **not** greedy: see [Knapsack](alg-knapsack.html).
:::
==== th
## ทำงานอย่างไร

อัลกอริทึมละโมบสร้างคำตอบโดยเลือก**ตัวเลือกที่ดูดีที่สุดในตอนนี้**ซ้ำ ๆ และไม่ย้อนกลับไปพิจารณาใหม่ เกือบทุกครั้งมีรูปร่างเดียวกัน: เรียงตามคีย์ที่ถูก แล้วกวาดรอบเดียว

```diagram
classes sorted by finish:   [1,3]  [2,5]  [4,6]  [6,8]  [5,9]
                              take   skip   take   take   skip
                              ^ ends at 3   ^ starts 4 >= 3, ends 6
                                                   ^ starts 6 >= 6, ends 8
lastFinish:                    3      3      6      8      8        answer: 3 classes
```

ความยากทั้งหมดคือ**การเลือกคีย์** มีหลายคีย์ที่ดูสมเหตุสมผลเสมอ ส่วนใหญ่มีแค่คีย์เดียวที่ถูก ที่เหลือแพ้บนข้อมูลเล็ก ๆ

| โจทย์ | คีย์ผิดที่ดูดี | คีย์ที่ถูก |
|---|---|---|
| คาบเรียนที่ไม่ทับกันมากที่สุด | เริ่มเร็วสุด คาบสั้นสุด | **จบเร็วที่สุด** |
| fractional knapsack | ราคาสูงสุด ของเบาสุด | **ราคาต่อหน่วยน้ำหนัก** |
| โคมไฟน้อยที่สุดสำหรับจุด | ตั้งโคมที่จุดนั้นเลย | **ไกลไปทางขวาที่สุดที่ยังส่องจุดมืดซ้ายสุดถึง** |

## ทำไมถึงถูก

:::proof การพิสูจน์ด้วยการสลับ (exchange argument)
หยิบคำตอบที่ดีที่สุดมาสักคำตอบ ดูตำแหน่งแรกที่ต่างจากตัวเลือกของ greedy แทนตัวเลือกนั้นด้วยตัวเลือกของ greedy: แสดงว่าคำตอบยัง**ใช้ได้**และ**ไม่แย่ลง** ทำซ้ำไปเรื่อย ๆ จะเปลี่ยนคำตอบที่ดีที่สุดเป็นคำตอบของ greedy โดยไม่แย่ลงเลย คำตอบของ greedy จึงดีที่สุดด้วย

ตัวอย่าง (จบเร็วที่สุด): ตารางที่ดีที่สุดเริ่มด้วยคาบ c คาบ g ของ greedy จบไม่ช้ากว่า c การสลับ c เป็น g จึงเหลือเวลาให้คาบอื่นไม่น้อยกว่าเดิม: ยังใช้ได้ จำนวนเท่าเดิม
:::

ถ้าหา exchange argument ไม่เจอ ให้หา**ตัวอย่างค้าน**ที่มี 2 หรือ 3 รายการ เป็นวิธีที่เร็วที่สุดในการปัดตกคีย์ผิด (Class Selection ฉบับกลางภาค)

## รูปแบบโค้ด

```cpp
// ① sort by the key the exchange argument justifies
sort(items.begin(), items.end());
// ② what has been taken so far, in one or two variables
int taken = 0, lastFinish = INT_MIN;
// ③ one scan in key order: take the item if it still fits, never undo
for (int index = 0; index < n; index++) {
    if (items[index].start >= lastFinish) {
        taken++;
        lastFinish = items[index].finish;
    }
}
// ④ the answer
cout << taken << '\n';
```

## แผนที่

| ขั้น | โจทย์ | ① คีย์ | ② สถานะ | ③ เลือกเมื่อ | ④ คำตอบ |
|---|---|---|---|---|---|
| 1 | ex04e1_interval | เวลาจบ | `lastFinish` | เริ่มไม่ก่อน `lastFinish` | จำนวน |
| 2 | a58_m_p4 | เวลาจบ | `lastFinish` | เหมือนเดิม | จำนวน (บทเรียน: ปัดตกคีย์อื่น) |
| 3 | ex04e2_fknapsack | ราคา / น้ำหนัก มากไปน้อย | `room` | ทั้งชิ้นถ้าใส่ได้ ไม่งั้นส่วนที่เติมเต็มพอดี | มูลค่ารวม |
| 4 | a60b_mid_p1_buffet | ตำแหน่ง | `litUpTo` | อาหารยังมืด: โคมที่ food + w | จำนวนโคม |
| 5 | da67_m2_dungeon | ค่าใช้จ่าย แยกตามชนิดไอเท็ม | `nextUnused[type]`, `power` | ทุกไอเท็มที่ต้องใช้: ดันเจียนที่ถูกที่สุดที่ยังไม่ใช้ | บอสตัวแรกที่ผ่านไม่ได้ |
| 6 | da68_f_game_of_trades | กำไรต่อหน่วย (แบ่งถัง) | `limit` | หน่วยที่กำไรมากที่สุดก่อน | กำไรรวม |

## ไล่ทีละข้อ

{{prob:ex04e1_interval}}

**greedy ตามตำรา** เรียงตามเวลาจบ แล้วเก็บทุกคาบที่เริ่มไม่ก่อนเวลาจบของคาบล่าสุดที่เก็บ การเก็บคู่เป็น (finish, start) ทำให้ `sort` ปกติเรียงตามเวลาจบ

- ① `sort(classes)` โดยใส่ finish ไว้ก่อนในคู่
- ② `chosen`, `lastFinish`
- ③ เก็บคาบถ้า `start >= lastFinish`
- ④ `chosen`

{{map:ex04e1_interval 1=12-17 2=19-20 3=21-27 4=28}}

{{prob:a58_m_p4}}

**โค้ดเดิม บทเรียนต่าง** งานเหมือน Class Selection โค้ดเดิมจึงถูก สิ่งที่ข้อสอบฉบับนี้ฝึกคือการ**ปัดตก**คีย์ที่น่าหลงเชื่อ: เริ่มเร็วสุดแพ้คาบยาวคาบเดียวที่คลุมคาบสั้นหลายคาบ คาบสั้นสุดแพ้เมื่อคาบสั้นทับอีกสองคาบ ทับน้อยที่สุดก็มีตัวอย่างค้านเล็ก ๆ (ดูหน้าเต็ม)

- ① เวลาจบ
- ② `lastFinish`
- ③ เริ่มไม่ก่อน `lastFinish`
- ④ จำนวน

{{map:a58_m_p4 1=12-17 2=19-20 3=21-27 4=28}}

{{prob:ex04e2_fknapsack}}

**ใหม่: คีย์เป็นอัตราส่วน** เมื่อของตัดแบ่งได้ ทุกหน่วยน้ำหนักควรมีมูลค่ามากที่สุด จึงหยิบตามราคาต่อน้ำหนักจากมากไปน้อย เปรียบเทียบด้วย `price[a] * weight[b] > price[b] * weight[a]` แทนการหาร ชิ้นสุดท้ายที่ใส่ไม่พอดีถูกหยิบเป็นเศษส่วน แล้วหยุด

- ① ดัชนีเรียงตามราคา / น้ำหนัก
- ② `room` ที่เหลือในกระเป๋า
- ③ ทั้งชิ้นถ้าใส่ได้ ไม่งั้น `price * room / weight` แล้วหยุด
- ④ `total` ทศนิยม 4 ตำแหน่ง

{{map:ex04e2_fknapsack 1=18-23 2=25 3=26-36 4=37}}

{{prob:a60b_mid_p1_buffet}}

**ใหม่: ดันตัวเลือกไปให้ไกลที่สุด** อาหารที่มืดซ้ายสุดต้องถูกส่องโดยโคมที่อยู่ห่างไม่เกิน w ในบรรดาโคมเหล่านั้น โคมที่ `food + w` ส่องทุกอย่างที่โคมอื่นส่อง**ทางขวา** จึงไม่มีทางแย่กว่า (exchange argument ในบรรทัดเดียว) ตั้งโคม ข้ามอาหารที่ส่องถึง แล้วทำซ้ำ

- ① เรียงตำแหน่งอาหาร
- ② `litUpTo`
- ③ อาหารที่เลย `litUpTo`: โคมหนึ่งดวงที่ `food + reach` แล้วสว่างถึง `lampAt + reach`
- ④ `lamps`

{{map:a60b_mid_p1_buffet 1=14 2=16-17 3=18-26 4=27}}

{{prob:da67_m2_dungeon}}

**ใหม่: greedy แยกต่อชนิด** ไอเท็มที่ต้องใช้แต่ละชิ้นเสียดันเจียนใหม่ของชนิดนั้นหนึ่งที่ และการเลือกดันเจียนไม่กระทบชนิดอื่น สำหรับแต่ละชนิดจึงจ่ายดันเจียนที่ถูกที่สุดที่ยังไม่ใช้เสมอ: เรียงค่าใช้จ่ายของแต่ละชนิดครั้งเดียวแล้วถือ pointer `nextUnused[type]` หยุดที่ไอเท็มแรกที่ไม่มีดันเจียนเหลือ หรือทำให้พลังติดลบ

- ① เรียงค่าใช้จ่ายของแต่ละชนิด
- ② `nextUnused[type]` และ `power`
- ③ ทุกไอเท็มของทุกบอสตามลำดับ: จ่าย `costOfType[type][nextUnused[type]++]`
- ④ บอสตัวแรกที่ผ่านไม่ได้ หรือผ่านครบทุกตัว

{{map:da67_m2_dungeon 1=12-20 2=21 3=23-41 4=42}}

{{prob:da68_f_game_of_trades}}

**ใหม่: คำนวณมูลค่าก่อน แล้ว greedy จะง่าย** ทุกหน่วยเป็นอิสระต่อกัน กำไรที่ดีที่สุดของมันคือราคารับซื้อสูงสุดในบรรดา NPC **ที่ไม่ใช่ผู้ขาย** ลบราคาขาย การเก็บผู้รับซื้อที่ดีที่สุดและรองลงมาของแต่ละไอเท็มให้ "ดีที่สุดยกเว้นผู้ขาย" ใน O(1) กำไรอยู่ในช่วง 1..999 จึงแบ่งหน่วยลงถังตามกำไร (counting sort) แล้วหยิบที่กำไรมากที่สุดก่อนจนถึงขีดจำกัด

- ① กำไรของทุกหน่วย นับลงใน `unitsWithProfit[profit]`
- ② `limit` (จำนวนหน่วยที่ยังหยิบได้)
- ③ กำไรจาก 999 ลงมา: หยิบ `min(limit, units)`
- ④ `total`

{{map:da68_f_game_of_trades 1=24-41 2=43 3=42,44-48 4=49}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **คีย์ที่ดูเข้าท่าแต่ไม่มีการพิสูจน์** ลองข้อมูลจิ๋วสองสามชุดเทียบกับ brute force ก่อนเชื่อ greedy
- **เทียบแบบแท้หรือไม่แท้** คาบอาจเริ่มพอดีตอนคาบก่อนจบ: ใช้ `>=` ไม่ใช่ `>`
- **หารเพื่อเทียบอัตราส่วน** ค่าทศนิยมที่เท่ากันเรียงได้ไม่แน่นอน ให้คูณไขว้แทน
- **ใช้ greedy ในที่ที่ใช้ไม่ได้** 0/1 knapsack (ตัดของไม่ได้) **ไม่ใช่** greedy: ดู [Knapsack](alg-knapsack.html)
:::
