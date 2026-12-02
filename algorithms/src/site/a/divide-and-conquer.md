complexity: T(n) = a·T(n / b) + combine; here O(n), O(n log n) or O(log n)
==== en
## How it works

Divide and conquer solves a problem by solving **smaller copies of the same problem**:

```diagram
                    solve(0..8)                      divide: split the range in halves
               /                  \
        solve(0..4)            solve(4..8)           conquer: same function, smaller input
         /      \               /      \
     (0..2)   (2..4)        (4..6)   (6..8)          base case: small enough to answer directly
         \      /               \      /
        combine                 combine              combine: build the answer from the parts
               \                  /
                    combine  ->  answer
```

Four decisions make a D&C solution:

1. **Name a sub-problem by a few numbers** (a range `left..right`, a corner and a size, an exponent). Never copy sub-arrays: pass indices.
2. **The base case**: the smallest piece, answered directly.
3. **Divide**: usually into halves (or quarters for a matrix).
4. **Combine**: how the answers of the parts make the answer of the whole. Sometimes this is the whole difficulty (merge), sometimes it is nothing (pieces written in place).

## Why it is correct, and how fast

:::proof Induction on the size
If the base case is right, and the combine step is right **assuming** the parts are right, then every size is right: the parts are strictly smaller, so by induction they are right.
:::

The running time follows from the shape of the recursion:

| recurrence | meaning | total | problem |
|---|---|---|---|
| T(n) = T(n/2) + O(1) | one half, reused | O(log n) | Matrix Modulo (n = exponent) |
| T(n) = 2T(n/2) + O(1) | two halves, constant combine | O(n) | Virus, Virus 2 |
| T(n) = 2T(n/2) + O(n) | two halves, linear combine | O(n log n) | merge sort |
| T(N) = 4T(N/4) + O(1) | four quarters of N cells | O(N) | Recur Matrix |

Fast power is the key trick: A^n needs A^(n/2) **once** and uses it twice, so 2³⁰ becomes 30 levels.

## The pattern

```cpp
// ① a sub-problem is named by a range; pass indices, never copy
Result solve(int left, int right) {
    // ② base case: small enough to answer directly
    if (right - left == 1) return baseAnswer(left);
    // ③ divide and solve each part with the same function
    int middle = (left + right) / 2;
    Result leftPart = solve(left, middle);
    Result rightPart = solve(middle, right);
    // ④ combine the parts into the answer for the whole range
    return combine(leftPart, rightPart);
}
```

## The map

| step | problem | ① sub-problem | ② base | ③ divide | ④ combine |
|---|---|---|---|---|---|
| 1 | a62_q1a_recur | (level, value, top, left): one block | level 0: one cell | four quarters, values b, b−1, b+1, b | nothing: each quarter writes in place |
| 2 | a60_q1_matmod | an exponent e | e = 1 | e / 2, solved **once** | square it, times A if e is odd |
| 3 | a62_q1b_virus | a range, as virus or reversed virus | length 2: `0 1` / `1 0` | two halves | `&&` / `||` of the two tests |
| 4 | a63_q1b_virus2 | a range | length 2: always valid | two halves | both valid and their 1-counts differ by ≤ 1 |
| 5 | da68_f2_remaining_merge | a range of the array | one element | two halves | the merge, counting leftover appends |

## Problem by problem

{{prob:a62_q1a_recur}}

**The definition is the recursion.** H(a, b) is four copies of H(a − 1, ·) with values b, b − 1, b + 1 and b. The sub-problem is "write H(level, value) into the block whose top-left corner is (top, left)", so nothing is ever copied. The combine step is free: the four calls write directly into the final matrix.

- ① `build(level, value, top, left)`
- ② `level == 0`: write one cell
- ③ four calls with side `half = 2^(level−1)`
- ④ nothing to combine: the matrix is filled in place

{{map:a62_q1a_recur 1=7-9 2=10-13 3=14-18}}

{{prob:a60_q1_matmod}}

**New: one half, used twice.** A^e = (A^(e/2))² for even e, and (A^(e/2))²·A for odd e. Solving the half once and squaring makes the recursion depth about log₂ e: n ≤ 2³⁰ needs about 30 levels instead of 10⁹ multiplications. Reducing mod k after every multiplication keeps the numbers small.

- ① `power(A, exponent)`
- ② `exponent == 1`: return A
- ③ `power(A, exponent / 2)`, called once
- ④ `multiply(half, half)`, then times A when the exponent is odd (`multiply` reduces mod k)

{{map:a60_q1_matmod 1=18-21 2=22 3=23 4=12-16,24-26}}

{{prob:a62_q1b_virus}}

**New: two kinds of sub-problem.** A code is a virus if its right half is a virus and its left half is a virus **or a reversed virus**. So a second test is needed, and reversing a + b gives reverse(b) + reverse(a), which gives `isReversedVirus` the same shape. The two functions call each other. The combine is the boolean expression, and `&&` / `||` skip calls whose answer is already decided.

- ① `isVirus(left, right)` and `isReversedVirus(left, right)`
- ② length 2: exactly `0 1`, or exactly `1 0`
- ③ split at `middle`
- ④ right half virus `&&` (left half virus `||` reversed virus), and the mirrored rule

{{map:a62_q1b_virus 1=9-13,20-24 2=14,25 3=15,26 4=16-17,27-28}}

{{prob:a63_q1b_virus2}}

**New: return more than yes/no.** The joining rule compares the number of 1s in the halves. If the check only returned yes/no, the parent would have to count again. Returning **the count of 1s** (or `INVALID`) gives the parent both facts from one call per half: O(n) per code.

- ① `onesIfVirus(left, right)`
- ② length 2: the count of its 1s (always valid)
- ③ the two halves, stopping early on `INVALID`
- ④ counts differ by at most 1, return their sum

{{map:a63_q1b_virus2 1=8-10 2=11 3=12-16 4=17-18}}

{{prob:da68_f2_remaining_merge}}

**New: the combine step is the algorithm.** Merge sort splits in halves and sorts each, and all the work is in `merge`. The question counts how often the "leftover" loops run, so the merge is written exactly like the pseudocode, including the tie rule `<=` (take the left on equal values), which decides which half runs out first.

- ① `mergeSort(left, right)`
- ② `left >= right`: zero or one element
- ③ two halves
- ④ `merge`: take the smaller front while both have elements, then append the leftovers and count them

{{map:da68_f2_remaining_merge 1=24 2=25 3=26-28 4=8-21,29}}

## Traps

:::warn Mistakes that cost points
- **Copying sub-arrays.** Passing `vector`s by value at every level adds O(n log n) copying and memory, often enough to time out. Pass `left`, `right`.
- **Calling the half twice.** `multiply(power(A, e/2), power(A, e/2))` makes fast power O(e) again. Store the half.
- **Missing the base case for the smallest input.** Matrix Modulo with n = 1 must still reduce A mod k.
- **Changing the tie rule.** In Remaining Merge, `<` instead of `<=` changes which half empties first and the count is wrong.
:::
==== th
## ทำงานอย่างไร

Divide and conquer แก้ปัญหาโดยการแก้**ปัญหาเดิมที่เล็กลง**

```diagram
                    solve(0..8)                      divide: split the range in halves
               /                  \
        solve(0..4)            solve(4..8)           conquer: same function, smaller input
         /      \               /      \
     (0..2)   (2..4)        (4..6)   (6..8)          base case: small enough to answer directly
         \      /               \      /
        combine                 combine              combine: build the answer from the parts
               \                  /
                    combine  ->  answer
```

การตัดสินใจสี่อย่างประกอบเป็นเฉลย D&C

1. **ตั้งชื่อปัญหาย่อยด้วยตัวเลขไม่กี่ตัว** (ช่วง `left..right` มุมกับขนาด หรือเลขชี้กำลัง) อย่าคัดลอกอาร์เรย์ย่อย ให้ส่งดัชนี
2. **กรณีฐาน (base case)**: ชิ้นที่เล็กที่สุด ตอบได้ทันที
3. **แบ่ง**: ส่วนใหญ่แบ่งครึ่ง (หรือสี่ส่วนสำหรับเมทริกซ์)
4. **รวม**: คำตอบของชิ้นส่วนประกอบเป็นคำตอบของทั้งหมดอย่างไร บางครั้งนี่คือความยากทั้งหมด (merge) บางครั้งไม่ต้องทำอะไรเลย (เขียนลงที่เดิม)

## ทำไมถึงถูก และเร็วแค่ไหน

:::proof อุปนัยบนขนาด
ถ้ากรณีฐานถูก และขั้นรวมถูก**โดยสมมติ**ว่าชิ้นส่วนถูก ทุกขนาดก็ถูก: ชิ้นส่วนเล็กกว่าแท้ โดยอุปนัยจึงถูก
:::

เวลาทำงานมาจากรูปร่างของ recursion

| ความสัมพันธ์เวียนเกิด | ความหมาย | รวม | โจทย์ |
|---|---|---|---|
| T(n) = T(n/2) + O(1) | ครึ่งเดียว ใช้ซ้ำ | O(log n) | Matrix Modulo (n = เลขชี้กำลัง) |
| T(n) = 2T(n/2) + O(1) | สองครึ่ง รวมใช้เวลาคงที่ | O(n) | Virus, Virus 2 |
| T(n) = 2T(n/2) + O(n) | สองครึ่ง รวมใช้เวลาเชิงเส้น | O(n log n) | merge sort |
| T(N) = 4T(N/4) + O(1) | สี่ส่วนของ N ช่อง | O(N) | Recur Matrix |

fast power คือเทคนิคหลัก: A^n ต้องการ A^(n/2) **ครั้งเดียว** แล้วใช้สองครั้ง 2³⁰ จึงเหลือ 30 ระดับ

## รูปแบบโค้ด

```cpp
// ① a sub-problem is named by a range; pass indices, never copy
Result solve(int left, int right) {
    // ② base case: small enough to answer directly
    if (right - left == 1) return baseAnswer(left);
    // ③ divide and solve each part with the same function
    int middle = (left + right) / 2;
    Result leftPart = solve(left, middle);
    Result rightPart = solve(middle, right);
    // ④ combine the parts into the answer for the whole range
    return combine(leftPart, rightPart);
}
```

## แผนที่

| ขั้น | โจทย์ | ① ปัญหาย่อย | ② ฐาน | ③ แบ่ง | ④ รวม |
|---|---|---|---|---|---|
| 1 | a62_q1a_recur | (level, value, top, left): หนึ่งบล็อก | level 0: หนึ่งช่อง | สี่ส่วน ค่า b, b−1, b+1, b | ไม่มี: แต่ละส่วนเขียนลงที่เดิม |
| 2 | a60_q1_matmod | เลขชี้กำลัง e | e = 1 | e / 2 แก้**ครั้งเดียว** | ยกกำลังสอง คูณ A ถ้า e คี่ |
| 3 | a62_q1b_virus | ช่วง ในฐานะ virus หรือ virus กลับด้าน | ยาว 2: `0 1` / `1 0` | สองครึ่ง | `&&` / `||` ของสองการทดสอบ |
| 4 | a63_q1b_virus2 | ช่วง | ยาว 2: ใช้ได้เสมอ | สองครึ่ง | ใช้ได้ทั้งคู่ และจำนวน 1 ต่างกัน ≤ 1 |
| 5 | da68_f2_remaining_merge | ช่วงของอาร์เรย์ | หนึ่งตัว | สองครึ่ง | merge พร้อมนับการต่อท้ายที่เหลือ |

## ไล่ทีละข้อ

{{prob:a62_q1a_recur}}

**นิยามคือ recursion** H(a, b) คือ H(a − 1, ·) สี่ชุด ค่า b, b − 1, b + 1 และ b ปัญหาย่อยคือ "เขียน H(level, value) ลงบล็อกที่มุมบนซ้ายอยู่ที่ (top, left)" จึงไม่มีการคัดลอกเลย ขั้นรวมฟรี: การเรียกทั้งสี่เขียนลงเมทริกซ์สุดท้ายโดยตรง

- ① `build(level, value, top, left)`
- ② `level == 0`: เขียนหนึ่งช่อง
- ③ เรียกสี่ครั้งด้วยด้าน `half = 2^(level−1)`
- ④ ไม่ต้องรวม: เมทริกซ์ถูกเติมที่เดิม

{{map:a62_q1a_recur 1=7-9 2=10-13 3=14-18}}

{{prob:a60_q1_matmod}}

**ใหม่: ครึ่งเดียว ใช้สองครั้ง** A^e = (A^(e/2))² เมื่อ e คู่ และ (A^(e/2))²·A เมื่อ e คี่ การแก้ครึ่งเดียวแล้วยกกำลังสองทำให้ความลึกเหลือราว log₂ e: n ≤ 2³⁰ ใช้ราว 30 ระดับแทนการคูณ 10⁹ ครั้ง และ mod k หลังการคูณทุกครั้งทำให้ตัวเลขเล็ก

- ① `power(A, exponent)`
- ② `exponent == 1`: คืน A
- ③ `power(A, exponent / 2)` เรียกครั้งเดียว
- ④ `multiply(half, half)` แล้วคูณ A เมื่อเลขชี้กำลังคี่ (`multiply` mod k ให้)

{{map:a60_q1_matmod 1=18-21 2=22 3=23 4=12-16,24-26}}

{{prob:a62_q1b_virus}}

**ใหม่: ปัญหาย่อยสองแบบ** โค้ดเป็น virus ถ้าครึ่งขวาเป็น virus และครึ่งซ้ายเป็น virus **หรือ virus กลับด้าน** จึงต้องมีการทดสอบที่สอง และการกลับด้าน a + b ได้ reverse(b) + reverse(a) ทำให้ `isReversedVirus` มีรูปร่างเดียวกัน สองฟังก์ชันเรียกกันไปมา ขั้นรวมคือนิพจน์ boolean และ `&&` / `||` ข้ามการเรียกที่รู้ผลแล้ว

- ① `isVirus(left, right)` และ `isReversedVirus(left, right)`
- ② ยาว 2: ต้องเป็น `0 1` หรือ `1 0` พอดี
- ③ แบ่งที่ `middle`
- ④ ครึ่งขวาเป็น virus `&&` (ครึ่งซ้ายเป็น virus `||` virus กลับด้าน) และกฎที่สะท้อนกัน

{{map:a62_q1b_virus 1=9-13,20-24 2=14,25 3=15,26 4=16-17,27-28}}

{{prob:a63_q1b_virus2}}

**ใหม่: คืนค่ามากกว่าใช่/ไม่ใช่** กฎการต่อเทียบจำนวน 1 ในสองครึ่ง ถ้าการตรวจคืนแค่ใช่/ไม่ใช่ ตัวแม่ต้องนับใหม่ การคืน**จำนวน 1** (หรือ `INVALID`) ทำให้ตัวแม่ได้ข้อเท็จจริงทั้งสองจากการเรียกครั้งเดียวต่อครึ่ง: O(n) ต่อหนึ่งโค้ด

- ① `onesIfVirus(left, right)`
- ② ยาว 2: จำนวน 1 ของมัน (ใช้ได้เสมอ)
- ③ สองครึ่ง หยุดเร็วเมื่อเจอ `INVALID`
- ④ จำนวนต่างกันไม่เกิน 1 แล้วคืนผลรวม

{{map:a63_q1b_virus2 1=8-10 2=11 3=12-16 4=17-18}}

{{prob:da68_f2_remaining_merge}}

**ใหม่: ขั้นรวมคือตัวอัลกอริทึม** merge sort แบ่งครึ่งแล้วเรียงแต่ละครึ่ง งานทั้งหมดอยู่ใน `merge` คำถามนับว่าลูป "ที่เหลือ" ทำงานกี่ครั้ง จึงเขียน merge ตาม pseudocode ทุกประการ รวมถึงกฎเมื่อเท่ากัน `<=` (ค่าเท่ากันเอาฝั่งซ้าย) ซึ่งเป็นตัวกำหนดว่าครึ่งไหนหมดก่อน

- ① `mergeSort(left, right)`
- ② `left >= right`: ศูนย์หรือหนึ่งตัว
- ③ สองครึ่ง
- ④ `merge`: หยิบตัวหน้าที่เล็กกว่าขณะที่ทั้งสองยังมี แล้วต่อท้ายที่เหลือพร้อมนับ

{{map:da68_f2_remaining_merge 1=24 2=25 3=26-28 4=8-21,29}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **คัดลอกอาร์เรย์ย่อย** การส่ง `vector` แบบ by value ทุกระดับทำให้เกิดการคัดลอกหน่วยความจำ O(n log n) และมักเกินเวลา ส่ง `left`, `right` แทน
- **เรียกครึ่งสองครั้ง** `multiply(power(A, e/2), power(A, e/2))` ทำให้ fast power กลับเป็น O(e) เก็บครึ่งไว้ในตัวแปร
- **ขาดกรณีฐานของข้อมูลที่เล็กที่สุด** Matrix Modulo เมื่อ n = 1 ยังต้อง mod A ด้วย k
- **เปลี่ยนกฎเมื่อเท่ากัน** ใน Remaining Merge ถ้าใช้ `<` แทน `<=` ครึ่งที่หมดก่อนจะเปลี่ยน และนับผิด
:::
