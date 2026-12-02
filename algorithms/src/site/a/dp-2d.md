complexity: O(rows × columns) time; often O(columns) memory
==== en
## How it works

Some sub-problems need **two numbers** to name them: (n, k) in a binomial coefficient, (level, position) in a triangle, (i, j) prefixes of two strings, (left, right) ends of an interval. The table becomes 2-D and the same five decisions apply: state, base, order, transition, answer.

The new question is the **order**. Draw the arrows: which cells does `table[i][j]` read? Then pick loops that visit those cells first.

```diagram
two prefixes (LCS)            triangle, bottom-up            interval (palindrome)
      j-1   j                      row r:    x                  left fixed, right grows
i-1  [ \ ] [ | ]                   row r+1: [x] [x]             best(l, r) reads
i    [ - ] [ * ]                   * reads the two below        best(l+1, r-1), best(l+1, r), best(l, r-1)
* reads up-left, up, left     -> rows from the bottom up        -> left from n-1 down, right from left up
-> rows top to bottom,
   columns left to right
```

When a row only reads the row before it, keep **one or two rows** instead of the whole table.

## Why it is correct

:::proof The recurrence comes from the last decision
- **Two strings**: look at the last letters of both prefixes. If they match, an optimal common subsequence can use both; if not, at least one of them is unused, so drop it. Every case is covered, so the max over the cases is the answer.
- **Interval**: look at both ends of the interval: equal ends wrap the inside; different ends cannot both be used.
- **Grid / triangle**: the best route from a cell continues through one of its children, which is the best route from that child (optimal substructure).

Filling in an order that respects the arrows makes every read value final, so the induction works exactly as in 1-D.
:::

## The pattern

```cpp
// ① the table: best[i][j] = answer for the sub-problem named (i, j)
vector<vector<int>> best(n + 1, vector<int>(m + 1));
// ② the base row / column (empty prefixes, single letters, the bottom level)
for (int j = 0; j <= m; j++) best[0][j] = 0;
// ③ an order in which every cell read is already final
for (int i = 1; i <= n; i++)
    for (int j = 1; j <= m; j++)
        // ④ the recurrence: decide by the last letter / the ends / the children
        best[i][j] = a[i - 1] == b[j - 1] ? best[i - 1][j - 1] + 1
                                          : max(best[i - 1][j], best[i][j - 1]);
// ⑤ the answer cell
cout << best[n][m] << '\n';
```

## The map

| step | problem | ① state | ③ order | ④ recurrence | memory |
|---|---|---|---|---|---|
| 1 | ex02e2_cnk | `choose[n][k]` | rows top to bottom | up-left + up | full table (31 × 31) |
| 2 | ex02m1_triangle | `best[position]` for one level | levels **bottom-up** | cell + max of the two below | one row, overwritten |
| 3 | ex03e1_lcs | `lcs[i][j]` for two prefixes | rows, then columns | match: up-left + 1; else max(up, left) | full table |
| 4 | da68_f_hidden_palindrome | `best(left, right)` | left from n−1 **down**, right up | equal ends: inside + 2; else max of dropping one end | two rows |

## Problem by problem

{{prob:ex02e2_cnk}}

**Pascal's triangle.** The given recurrence C(n, k) = C(n − 1, k − 1) + C(n − 1, k) only looks one row up, so fill row by row. The base is the two edges of every row: C(row, 0) = C(row, row) = 1.

- ① `choose[31][31]`
- ② `choose[row][0] = choose[row][row] = 1`
- ③ rows `0..n`, columns `1..row−1`
- ④ `choose[row−1][column−1] + choose[row−1][column]`
- ⑤ `choose[n][k]`

{{map:ex02e2_cnk 1=4 2=13 3=11-12,14-15 4=16 5=18}}

{{prob:ex02m1_triangle}}

**New: fill backwards, and keep one row.** The best route from a cell is its number plus the better of the best routes from its two children, so compute from the bottom up; the answer ends at the top. Within a level, `best[position]` is overwritten only after it has been read (left to right), so one array is enough.

- ① `best[position]` = best route from (level, position) down
- ② the bottom level itself
- ③ `level = levels − 2` down to 0 (int, because it counts down), positions left to right
- ④ `triangle[level][position] + max(best[position], best[position + 1])`
- ⑤ `best[0]`

{{map:ex02m1_triangle 1=18 2=19-20 3=21-25 4=26 5=28}}

{{prob:ex03e1_lcs}}

**New: two sequences.** `lcs[i][j]` is the answer for the first i letters of one string and the first j of the other. The last letters either match (use both: up-left + 1) or one of them is unused (max of up and left). Row 0 and column 0 are empty prefixes: 0.

- ① `lcs[i][j]`
- ② row 0 and column 0 stay 0
- ③ `i = 1..`, then `j = 1..`
- ④ match → `lcs[i−1][j−1] + 1`, else `max(lcs[i−1][j], lcs[i][j−1])`
- ⑤ `lcs[firstLength][secondLength]`

{{map:ex03e1_lcs 1=13,15 2=14 3=16-19 4=20-21 5=24}}

{{prob:da68_f_hidden_palindrome}}

**New: an interval, and the order goes against the index.** `best(left, right)` reads `best(left + 1, …)`, a **larger** left, so `left` runs from n − 1 down to 0. Equal ends wrap the inside (+2); different ends cannot both be used, so drop one. Row `left` only needs row `left + 1`, so two rows (`row`, `below`) swapped each step replace the n × n table.

- ① `best(left, right)` in the rows `row` / `below`
- ② a single letter: 1
- ③ `left = n−1..0` (int, counting down), `right = left+1..n−1`
- ④ equal ends: inside + 2; else `max(below[right], row[right − 1])`; then swap the rows
- ⑤ `best(0, n − 1)`, which is in `below` after the last swap

{{map:da68_f_hidden_palindrome 1=13-16 2=19 3=17-18,20-21 4=22-25,27 5=29}}

## Traps

:::warn Mistakes that cost points
- **The wrong loop direction.** If a cell reads a value not computed yet, the answer is silently wrong. Draw the arrows first.
- **`size_t` counting down.** `for (size_t left = n − 1; left >= 0; left--)` never ends. Use `int`.
- **Overwriting a value still needed.** With one row, read before you write (Number Triangle goes left to right because `best[position + 1]` is read before it is overwritten in the next step).
- **Memory.** A 5000 × 5000 `int` table is 100 MB; keep two rows when the recurrence allows.
:::
==== th
## ทำงานอย่างไร

บางปัญหาย่อยต้องใช้**ตัวเลขสองตัว**ในการตั้งชื่อ: (n, k) ในสัมประสิทธิ์ทวินาม (level, position) ในสามเหลี่ยม (i, j) ส่วนหน้าของสตริงสองเส้น (left, right) ปลายของช่วง ตารางจึงเป็น 2 มิติ และการตัดสินใจห้าอย่างเดิมยังใช้ได้: สถานะ ฐาน ลำดับ การเปลี่ยนสถานะ คำตอบ

คำถามใหม่คือ**ลำดับ** วาดลูกศร: `table[i][j]` อ่านช่องไหนบ้าง แล้วเลือกลูปที่ไปถึงช่องเหล่านั้นก่อน

```diagram
two prefixes (LCS)            triangle, bottom-up            interval (palindrome)
      j-1   j                      row r:    x                  left fixed, right grows
i-1  [ \ ] [ | ]                   row r+1: [x] [x]             best(l, r) reads
i    [ - ] [ * ]                   * reads the two below        best(l+1, r-1), best(l+1, r), best(l, r-1)
* reads up-left, up, left     -> rows from the bottom up        -> left from n-1 down, right from left up
-> rows top to bottom,
   columns left to right
```

เมื่อแถวหนึ่งอ่านแค่แถวก่อนหน้า ให้เก็บ**หนึ่งหรือสองแถว**แทนทั้งตาราง

## ทำไมถึงถูก

:::proof ความสัมพันธ์เวียนเกิดมาจากการตัดสินใจครั้งสุดท้าย
- **สตริงสองเส้น**: ดูตัวอักษรสุดท้ายของทั้งสองส่วนหน้า ถ้าตรงกัน ลำดับย่อยร่วมที่ดีที่สุดใช้ทั้งคู่ได้ ถ้าไม่ตรง อย่างน้อยหนึ่งตัวไม่ถูกใช้ จึงตัดทิ้ง ครอบคลุมทุกกรณี ค่ามากที่สุดของทุกกรณีจึงเป็นคำตอบ
- **ช่วง**: ดูปลายทั้งสองของช่วง: ปลายเท่ากันห่อข้างในไว้ ปลายต่างกันใช้ทั้งคู่ไม่ได้
- **ตาราง / สามเหลี่ยม**: เส้นทางที่ดีที่สุดจากช่องหนึ่งไปต่อผ่านลูกตัวหนึ่ง ซึ่งก็คือเส้นทางที่ดีที่สุดจากลูกตัวนั้น (optimal substructure)

การเติมตามลำดับที่เคารพลูกศรทำให้ทุกค่าที่อ่านเป็นค่าสุดท้ายแล้ว อุปนัยจึงใช้ได้เหมือนใน 1 มิติ
:::

## รูปแบบโค้ด

```cpp
// ① the table: best[i][j] = answer for the sub-problem named (i, j)
vector<vector<int>> best(n + 1, vector<int>(m + 1));
// ② the base row / column (empty prefixes, single letters, the bottom level)
for (int j = 0; j <= m; j++) best[0][j] = 0;
// ③ an order in which every cell read is already final
for (int i = 1; i <= n; i++)
    for (int j = 1; j <= m; j++)
        // ④ the recurrence: decide by the last letter / the ends / the children
        best[i][j] = a[i - 1] == b[j - 1] ? best[i - 1][j - 1] + 1
                                          : max(best[i - 1][j], best[i][j - 1]);
// ⑤ the answer cell
cout << best[n][m] << '\n';
```

## แผนที่

| ขั้น | โจทย์ | ① สถานะ | ③ ลำดับ | ④ ความสัมพันธ์ | หน่วยความจำ |
|---|---|---|---|---|---|
| 1 | ex02e2_cnk | `choose[n][k]` | แถวบนลงล่าง | ซ้ายบน + บน | ทั้งตาราง (31 × 31) |
| 2 | ex02m1_triangle | `best[position]` ของหนึ่งระดับ | ระดับ**ล่างขึ้นบน** | ช่อง + ค่ามากของสองช่องข้างล่าง | แถวเดียว เขียนทับ |
| 3 | ex03e1_lcs | `lcs[i][j]` ของสองส่วนหน้า | แถว แล้วคอลัมน์ | ตรงกัน: ซ้ายบน + 1 ไม่งั้น max(บน, ซ้าย) | ทั้งตาราง |
| 4 | da68_f_hidden_palindrome | `best(left, right)` | left จาก n−1 **ลง** right ขึ้น | ปลายเท่ากัน: ข้างใน + 2 ไม่งั้น max ของการทิ้งปลายหนึ่ง | สองแถว |

## ไล่ทีละข้อ

{{prob:ex02e2_cnk}}

**สามเหลี่ยมปาสคาล** ความสัมพันธ์ที่ให้มา C(n, k) = C(n − 1, k − 1) + C(n − 1, k) ดูแค่แถวบนหนึ่งแถว จึงเติมทีละแถว ฐานคือขอบสองข้างของทุกแถว: C(row, 0) = C(row, row) = 1

- ① `choose[31][31]`
- ② `choose[row][0] = choose[row][row] = 1`
- ③ แถว `0..n` คอลัมน์ `1..row−1`
- ④ `choose[row−1][column−1] + choose[row−1][column]`
- ⑤ `choose[n][k]`

{{map:ex02e2_cnk 1=4 2=13 3=11-12,14-15 4=16 5=18}}

{{prob:ex02m1_triangle}}

**ใหม่: เติมย้อนกลับ และเก็บแถวเดียว** เส้นทางที่ดีที่สุดจากช่องหนึ่งคือตัวเลขของมันบวกค่าที่ดีกว่าของเส้นทางที่ดีที่สุดจากลูกสองตัว จึงคำนวณจากล่างขึ้นบน คำตอบไปจบที่ยอด ภายในระดับเดียว `best[position]` ถูกเขียนทับหลังจากถูกอ่านแล้วเท่านั้น (ซ้ายไปขวา) อาร์เรย์เดียวจึงพอ

- ① `best[position]` = เส้นทางที่ดีที่สุดจาก (level, position) ลงไป
- ② ระดับล่างสุดเอง
- ③ `level = levels − 2` ลงถึง 0 (int เพราะนับถอยหลัง) ตำแหน่งซ้ายไปขวา
- ④ `triangle[level][position] + max(best[position], best[position + 1])`
- ⑤ `best[0]`

{{map:ex02m1_triangle 1=18 2=19-20 3=21-25 4=26 5=28}}

{{prob:ex03e1_lcs}}

**ใหม่: ลำดับสองเส้น** `lcs[i][j]` คือคำตอบของ i ตัวแรกของสตริงหนึ่งกับ j ตัวแรกของอีกสตริง ตัวสุดท้ายตรงกัน (ใช้ทั้งคู่: ซ้ายบน + 1) หรือมีตัวหนึ่งไม่ถูกใช้ (max ของบนกับซ้าย) แถว 0 และคอลัมน์ 0 คือส่วนหน้าว่าง: 0

- ① `lcs[i][j]`
- ② แถว 0 และคอลัมน์ 0 เป็น 0
- ③ `i = 1..` แล้ว `j = 1..`
- ④ ตรงกัน → `lcs[i−1][j−1] + 1` ไม่งั้น `max(lcs[i−1][j], lcs[i][j−1])`
- ⑤ `lcs[firstLength][secondLength]`

{{map:ex03e1_lcs 1=13,15 2=14 3=16-19 4=20-21 5=24}}

{{prob:da68_f_hidden_palindrome}}

**ใหม่: ช่วง และลำดับสวนทางกับดัชนี** `best(left, right)` อ่าน `best(left + 1, …)` ซึ่งมี left **มากกว่า** `left` จึงวิ่งจาก n − 1 ลงถึง 0 ปลายเท่ากันห่อข้างใน (+2) ปลายต่างกันใช้ทั้งคู่ไม่ได้จึงทิ้งปลายหนึ่ง แถว `left` ต้องการแค่แถว `left + 1` สองแถว (`row`, `below`) ที่สลับกันทุกก้าวจึงแทนตาราง n × n ได้

- ① `best(left, right)` ในแถว `row` / `below`
- ② ตัวอักษรเดี่ยว: 1
- ③ `left = n−1..0` (int นับถอยหลัง) `right = left+1..n−1`
- ④ ปลายเท่ากัน: ข้างใน + 2 ไม่งั้น `max(below[right], row[right − 1])` แล้วสลับแถว
- ⑤ `best(0, n − 1)` ซึ่งอยู่ใน `below` หลังการสลับครั้งสุดท้าย

{{map:da68_f_hidden_palindrome 1=13-16 2=19 3=17-18,20-21 4=22-25,27 5=29}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **ทิศของลูปผิด** ถ้าช่องหนึ่งอ่านค่าที่ยังไม่ได้คำนวณ คำตอบจะผิดเงียบ ๆ วาดลูกศรก่อน
- **`size_t` นับถอยหลัง** `for (size_t left = n − 1; left >= 0; left--)` ไม่มีวันจบ ใช้ `int`
- **เขียนทับค่าที่ยังต้องใช้** เมื่อใช้แถวเดียว ให้อ่านก่อนเขียน (Number Triangle เดินซ้ายไปขวาเพราะ `best[position + 1]` ถูกอ่านก่อนถูกเขียนทับในก้าวถัดไป)
- **หน่วยความจำ** ตาราง `int` 5000 × 5000 ใช้ 100 MB เก็บสองแถวเมื่อความสัมพันธ์อนุญาต
:::
