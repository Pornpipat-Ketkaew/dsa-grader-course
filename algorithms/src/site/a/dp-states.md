complexity: O(length × states × transitions); here at most a few million steps
==== en
## How it works

Sometimes "the answer for length n" is not enough to extend to length n + 1, because **what comes next depends on how the past ended**. Then split the count by that ending: the **state**.

```diagram
2 x n table, no two 1s next to each other (Table no 11)

column states:   00    10    01         (11 is forbidden)
                 ┌───────────────┐
can follow:   00 <- 00, 10, 01           anything
              10 <- 00, 01               not after a top 1
              01 <- 00, 10               not after a bottom 1

length 1:   00=1  10=1  01=1   total 3
length 2:   00=3  10=2  01=2   total 7
length 3:   00=7  10=5  01=5   total 17
```

The design question is always the same: **what is the smallest piece of the past that decides what may come next?**

| problem | what the next step must know | state |
|---|---|---|
| Table no 11 | the last column | 3 values |
| One Two Apart | the last **two** values | 3 × 3 pairs |
| 3 × N dominoes | does a domino stick out of the last column? | full / notched board |
| New Game Plus | the room, and the door used to enter it | row × 4 doors |
| Travelling Tourist | which sites are visited, and where you stand | 2^k × k |

## Why it is correct

:::proof A state is a complete summary
If two partial objects end in the same state, every way to continue one is also a valid way to continue the other. So all of them can be counted together, and `next[state'] += ways[state]` over the allowed transitions counts every object exactly once (each object has exactly one sequence of states). For a minimum, take the best over the transitions instead of the sum.
:::

The state graph is the whole algorithm: list the states, draw which state may follow which, then the DP walks that graph one layer (column, length, set size) at a time.

## The pattern

```cpp
// ① the state: the part of the past that decides what may come next
long long ways[STATES];
// ② the first layer
for (int state = 0; state < STATES; state++) ways[state] = startCount(state);
// ③ layer by layer
for (int length = 2; length <= n; length++) {
    long long next[STATES] = {};
    // ④ every allowed transition state -> state2 adds its count
    for (int state = 0; state < STATES; state++)
        for (int state2 : allowedAfter(state))
            next[state2] = (next[state2] + ways[state]) % MOD;
    copy(next, next + STATES, ways);
}
// ⑤ the answer: usually the sum (or the best) over the final states
```

## The map

| step | problem | ① state | ④ transition | what is new |
|---|---|---|---|---|
| 1 | a64_q2_table_no_11 | the last column: 00, 10, 01 | 00 after anything; 10 / 01 not after the same 1 | 3 rolling variables |
| 2 | da67_f_one_two_apart | (previous, last) values | append v if it clashes with neither | the state is a pair |
| 3 | 69_AG2 | full board F, notched board G | F(w) = F(w−2) + 2G(w−1), G(w) = F(w−1) + G(w−2) | an **extra shape** as a state |
| 4 | da66_f2_new_game_plus | (row, door used to enter) per column | every door except the one just used | the state lives on a grid |
| 5 | da67_f_travelling_tourist | (set of visited sites, last site) | go to any unvisited site | a **bitmask** state, after Dijkstra |

## Problem by problem

{{prob:a64_q2_table_no_11}}

**The smallest state.** Only the last column decides what may come next, and it is 00, 10 or 01. Count tables by their last column, and each new column follows the rules in the picture above. Three numbers per length, kept in three variables.

- ① `endsEmpty`, `endsTop`, `endsBottom`
- ② length 1: one table each
- ③ `column = 2..n`
- ④ 00 after anything; 10 not after 10; 01 not after 01
- ⑤ the sum of the three

{{map:a64_q2_table_no_11 1=11-12 2=13 3=14-15 4=16-21 5=23}}

{{prob:da67_f_one_two_apart}}

**New: the state is a pair.** A new value must not clash with the values **one and two** positions back, so the state is (previous, last): 9 states. Appending v to (previous, last) is allowed when v clashes with neither, and lands in state (last, v).

- ① `ways[previous][last]`, and `clash(a, b)`
- ② n = 1 answered directly; length 2: every pair that does not clash
- ③ `length = 3..n`
- ④ for every state and every value v: `next[last][v] += ways[previous][last]`, then copy back
- ⑤ the sum of all nine states

{{map:da67_f_one_two_apart 1=6-9,20-21 2=16-19,22-24 3=25-31 4=32-36 5=38-42}}

{{prob:69_AG2}}

**New: a state that is a shape.** A full 3 × w board cannot always be split into smaller full boards, because dominoes can stick out across the cut. So count a second shape, G(w): the board with its top-right cell missing. Looking at how the last column is covered gives two recurrences that call each other. Only even widths can be full, so the loop steps by 2.

- ① `full = F(width)`, `notch = G(width − 1)`
- ② odd n: 0; F(0) = 1, G(−1) = 0
- ③ `width = 2, 4, …, n`
- ④ `notch = full + notch`, then `full = full + 2·notch`
- ⑤ `full`

{{map:69_AG2 1=16-22 2=12-15,23 3=24-25 4=26-27 5=29}}

{{prob:da66_f2_new_game_plus}}

**New: states on a grid.** Every move goes one column right, so columns are the layers. "Not the same door twice in a row" needs the door used to enter the current room, so the state is (row, entering door), with an extra `START` door for the first column. Each column pushes every count through every allowed door.

- ① `ways[row][door]`, `START`, `ROW_STEP`
- ② every open room of the first column, entered by `START`
- ③ `column = 0..columns−2`, then every (row, entered)
- ④ every door ≠ `entered` to an open room: `next[nextRow][door] += ways[row][entered]`; swap
- ⑤ the sum over the last column

{{map:da66_f2_new_game_plus 1=6-7,19-20 2=21-23 3=24-32 4=33-39 5=41-45}}

{{prob:da67_f_travelling_tourist}}

**New: a set as a state (bitmask DP).** First reduce the graph: between two sites the trip takes the cheapest route, so Dijkstra from every site gives `fare[i][j]` ⑥. Then only the order of the k ≤ 8 sites matters, and "which sites are done" is a k-bit number. `best[visited][last]` is the cheapest way to have visited exactly that set, standing at `last`. Adding a site makes the number bigger, so increasing `visited` is a correct order.

- ⑥ Dijkstra from every site: `fare[from][to]`
- ① `best[visited][last]`
- ② a single site, for free
- ③ `visited = 1..allSites`, then every `last` in the set
- ④ every `next` not in the set: `best[grown][next] = min(…, best[visited][last] + fare[last][next])`
- ⑤ the minimum over `best[allSites][last]`

{{map:da67_f_travelling_tourist 6=26-48 1=50-53 2=54-55 3=56-64 4=65-66 5=70-73}}

## Traps

:::warn Mistakes that cost points
- **A state that forgets something.** If the next step depends on something not in the state (the value two back, the entering door), the counts mix objects that behave differently.
- **A state that remembers too much.** Storing the whole history is just brute force. Keep only what decides the next step.
- **Forgetting the first layer's special case.** n = 1 in One Two Apart, the `START` door in New Game Plus.
- **Bitmask order.** Process sets in increasing numeric order: a superset is always a larger number.
:::
==== th
## ทำงานอย่างไร

บางครั้ง "คำตอบของความยาว n" ไม่พอที่จะต่อไปเป็นความยาว n + 1 เพราะ**สิ่งที่มาต่อขึ้นกับว่าอดีตจบอย่างไร** ให้แยกจำนวนนับตามการจบนั้น: นั่นคือ**สถานะ**

```diagram
2 x n table, no two 1s next to each other (Table no 11)

column states:   00    10    01         (11 is forbidden)
                 ┌───────────────┐
can follow:   00 <- 00, 10, 01           anything
              10 <- 00, 01               not after a top 1
              01 <- 00, 10               not after a bottom 1

length 1:   00=1  10=1  01=1   total 3
length 2:   00=3  10=2  01=2   total 7
length 3:   00=7  10=5  01=5   total 17
```

คำถามในการออกแบบเหมือนเดิมเสมอ: **ส่วนที่เล็กที่สุดของอดีตที่กำหนดว่าอะไรมาต่อได้คืออะไร**

| โจทย์ | สิ่งที่ก้าวถัดไปต้องรู้ | สถานะ |
|---|---|---|
| Table no 11 | คอลัมน์สุดท้าย | 3 ค่า |
| One Two Apart | ค่า**สองตัว**สุดท้าย | คู่ 3 × 3 |
| โดมิโน 3 × N | มีโดมิโนยื่นออกจากคอลัมน์สุดท้ายไหม | กระดานเต็ม / กระดานแหว่ง |
| New Game Plus | ห้อง และประตูที่ใช้เข้าห้องนั้น | แถว × 4 ประตู |
| Travelling Tourist | สถานที่ไหนไปแล้ว และยืนอยู่ที่ไหน | 2^k × k |

## ทำไมถึงถูก

:::proof สถานะคือสรุปที่ครบ
ถ้าวัตถุสองชิ้นที่สร้างไปครึ่งทางจบที่สถานะเดียวกัน ทุกวิธีที่ต่อชิ้นหนึ่งได้ก็ต่ออีกชิ้นได้เช่นกัน จึงนับรวมกันได้ และ `next[state'] += ways[state]` บนการเปลี่ยนสถานะที่อนุญาตนับทุกวัตถุครั้งเดียวพอดี (ทุกวัตถุมีลำดับสถานะเดียว) ถ้าหาค่าน้อยสุด ให้เลือกค่าที่ดีที่สุดแทนผลรวม
:::

กราฟสถานะคือทั้งอัลกอริทึม: เขียนรายการสถานะ วาดว่าสถานะไหนตามสถานะไหนได้ แล้ว DP เดินบนกราฟนั้นทีละชั้น (คอลัมน์ ความยาว ขนาดเซต)

## รูปแบบโค้ด

```cpp
// ① the state: the part of the past that decides what may come next
long long ways[STATES];
// ② the first layer
for (int state = 0; state < STATES; state++) ways[state] = startCount(state);
// ③ layer by layer
for (int length = 2; length <= n; length++) {
    long long next[STATES] = {};
    // ④ every allowed transition state -> state2 adds its count
    for (int state = 0; state < STATES; state++)
        for (int state2 : allowedAfter(state))
            next[state2] = (next[state2] + ways[state]) % MOD;
    copy(next, next + STATES, ways);
}
// ⑤ the answer: usually the sum (or the best) over the final states
```

## แผนที่

| ขั้น | โจทย์ | ① สถานะ | ④ การเปลี่ยนสถานะ | อะไรใหม่ |
|---|---|---|---|---|
| 1 | a64_q2_table_no_11 | คอลัมน์สุดท้าย: 00, 10, 01 | 00 ตามอะไรก็ได้ 10 / 01 ไม่ตาม 1 ตำแหน่งเดียวกัน | ตัวแปรหมุนเวียน 3 ตัว |
| 2 | da67_f_one_two_apart | ค่า (previous, last) | ต่อ v ถ้าไม่ชนกับทั้งสองตัว | สถานะเป็นคู่ |
| 3 | 69_AG2 | กระดานเต็ม F กระดานแหว่ง G | F(w) = F(w−2) + 2G(w−1), G(w) = F(w−1) + G(w−2) | **รูปร่างเพิ่ม**เป็นสถานะ |
| 4 | da66_f2_new_game_plus | (แถว, ประตูที่ใช้เข้า) ต่อคอลัมน์ | ทุกประตูยกเว้นประตูที่เพิ่งใช้ | สถานะอยู่บนตาราง |
| 5 | da67_f_travelling_tourist | (เซตสถานที่ที่ไปแล้ว, สถานที่ล่าสุด) | ไปสถานที่ที่ยังไม่ไป | สถานะ **bitmask** หลัง Dijkstra |

## ไล่ทีละข้อ

{{prob:a64_q2_table_no_11}}

**สถานะที่เล็กที่สุด** คอลัมน์สุดท้ายเท่านั้นที่กำหนดว่าอะไรมาต่อได้ และเป็น 00, 10 หรือ 01 นับตารางตามคอลัมน์สุดท้าย แล้วคอลัมน์ใหม่ทำตามกฎในภาพด้านบน ตัวเลขสามตัวต่อความยาว เก็บในตัวแปรสามตัว

- ① `endsEmpty`, `endsTop`, `endsBottom`
- ② ความยาว 1: อย่างละหนึ่งตาราง
- ③ `column = 2..n`
- ④ 00 ตามอะไรก็ได้ 10 ไม่ตาม 10 และ 01 ไม่ตาม 01
- ⑤ ผลรวมของสามตัว

{{map:a64_q2_table_no_11 1=11-12 2=13 3=14-15 4=16-21 5=23}}

{{prob:da67_f_one_two_apart}}

**ใหม่: สถานะเป็นคู่** ค่าใหม่ต้องไม่ชนกับค่าที่อยู่ห่าง**หนึ่งและสอง**ตำแหน่ง สถานะจึงเป็น (previous, last): 9 สถานะ การต่อ v ท้าย (previous, last) ทำได้เมื่อ v ไม่ชนกับทั้งสองตัว และไปอยู่ที่สถานะ (last, v)

- ① `ways[previous][last]` และ `clash(a, b)`
- ② n = 1 ตอบตรง ๆ ความยาว 2: ทุกคู่ที่ไม่ชนกัน
- ③ `length = 3..n`
- ④ ทุกสถานะและทุกค่า v: `next[last][v] += ways[previous][last]` แล้วคัดลอกกลับ
- ⑤ ผลรวมของเก้าสถานะ

{{map:da67_f_one_two_apart 1=6-9,20-21 2=16-19,22-24 3=25-31 4=32-36 5=38-42}}

{{prob:69_AG2}}

**ใหม่: สถานะที่เป็นรูปร่าง** กระดาน 3 × w ที่เต็มไม่สามารถแบ่งเป็นกระดานเต็มที่เล็กกว่าได้เสมอ เพราะโดมิโนอาจยื่นข้ามรอยตัด จึงนับรูปร่างที่สอง G(w): กระดานที่ช่องมุมขวาบนหายไป การดูว่าคอลัมน์สุดท้ายถูกปิดอย่างไรให้ความสัมพันธ์สองตัวที่เรียกกันไปมา เฉพาะความกว้างคู่เท่านั้นที่เต็มได้ ลูปจึงก้าวทีละ 2

- ① `full = F(width)`, `notch = G(width − 1)`
- ② n คี่: 0, F(0) = 1, G(−1) = 0
- ③ `width = 2, 4, …, n`
- ④ `notch = full + notch` แล้ว `full = full + 2·notch`
- ⑤ `full`

{{map:69_AG2 1=16-22 2=12-15,23 3=24-25 4=26-27 5=29}}

{{prob:da66_f2_new_game_plus}}

**ใหม่: สถานะบนตาราง** ทุกการเดินไปทางขวาหนึ่งคอลัมน์ คอลัมน์จึงเป็นชั้น "ห้ามใช้ประตูเดิมสองครั้งติดกัน" ต้องรู้ประตูที่ใช้เข้าห้องปัจจุบัน สถานะจึงเป็น (แถว, ประตูที่ใช้เข้า) โดยมีประตูพิเศษ `START` สำหรับคอลัมน์แรก แต่ละคอลัมน์ส่งทุกจำนวนผ่านทุกประตูที่อนุญาต

- ① `ways[row][door]`, `START`, `ROW_STEP`
- ② ทุกห้องที่เปิดของคอลัมน์แรก เข้าด้วย `START`
- ③ `column = 0..columns−2` แล้วทุก (row, entered)
- ④ ทุกประตู ≠ `entered` ไปห้องที่เปิด: `next[nextRow][door] += ways[row][entered]` แล้วสลับ
- ⑤ ผลรวมของคอลัมน์สุดท้าย

{{map:da66_f2_new_game_plus 1=6-7,19-20 2=21-23 3=24-32 4=33-39 5=41-45}}

{{prob:da67_f_travelling_tourist}}

**ใหม่: เซตเป็นสถานะ (bitmask DP)** ลดกราฟก่อน: ระหว่างสองสถานที่ การเดินทางใช้เส้นทางที่ถูกที่สุด Dijkstra จากทุกสถานที่จึงให้ `fare[i][j]` ⑥ จากนั้นสำคัญแค่ลำดับของสถานที่ k ≤ 8 แห่ง และ "สถานที่ไหนไปแล้ว" คือเลข k บิต `best[visited][last]` คือวิธีที่ถูกที่สุดที่ไปครบเซตนั้นพอดี และยืนอยู่ที่ `last` การเพิ่มสถานที่ทำให้ตัวเลขมากขึ้น การเดิน `visited` จากน้อยไปมากจึงเป็นลำดับที่ถูกต้อง

- ⑥ Dijkstra จากทุกสถานที่: `fare[from][to]`
- ① `best[visited][last]`
- ② สถานที่เดียว ฟรี
- ③ `visited = 1..allSites` แล้วทุก `last` ในเซต
- ④ ทุก `next` ที่ไม่อยู่ในเซต: `best[grown][next] = min(…, best[visited][last] + fare[last][next])`
- ⑤ ค่าน้อยที่สุดของ `best[allSites][last]`

{{map:da67_f_travelling_tourist 6=26-48 1=50-53 2=54-55 3=56-64 4=65-66 5=70-73}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **สถานะที่ลืมบางอย่าง** ถ้าก้าวถัดไปขึ้นกับสิ่งที่ไม่อยู่ในสถานะ (ค่าที่ห่างสองตำแหน่ง ประตูที่ใช้เข้า) จำนวนนับจะปนวัตถุที่มีพฤติกรรมต่างกัน
- **สถานะที่จำมากเกินไป** การเก็บประวัติทั้งหมดก็คือ brute force เก็บเฉพาะสิ่งที่กำหนดก้าวถัดไป
- **ลืมกรณีพิเศษของชั้นแรก** n = 1 ใน One Two Apart และประตู `START` ใน New Game Plus
- **ลำดับของ bitmask** ทำเซตตามลำดับตัวเลขจากน้อยไปมาก: superset เป็นตัวเลขที่มากกว่าเสมอ
:::
