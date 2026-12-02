complexity: O(number of answers × length), plus the dead branches that pruning did not cut
==== en
## How it works

Backtracking builds an answer **one position at a time**. At each position it tries every allowed choice in order, goes deeper with that choice, and then **undoes** it before trying the next. The calls form a tree; each root-to-leaf path is one complete answer.

```diagram
                       ""                       position 0: try A, then B
               /                \
             "A"                "B"             position 1: only what is still available
           /     \             /    \
        "AA"    "AB"        "BA"    "BB"        position 2 = length: print the leaf
```

Three lines repeat in every solution:

1. **choose**: mark the choice as used and write it at `position`,
2. **explore**: call `generate(position + 1)`,
3. **un-choose**: give the choice back, so the next sibling starts from the same state.

The **order** in which choices are tried decides the order of the output. Trying letters (or digits) in increasing order at every position prints the answers in dictionary order, with no sorting.

## Why it is correct

:::proof Every answer exactly once
- **Every answer is reached.** An answer is a sequence of choices; at each position the loop tries all choices that are allowed, so the path of any valid answer exists in the tree.
- **No answer twice.** Two leaves differ at the first position where their paths split, so they are different strings.
- **The state is right at every node.** "Un-choose" restores exactly what "choose" changed, so when the loop moves to the next choice, the state is the same as when the node was entered.
- **Dictionary order.** If two answers first differ at position p, the one with the smaller choice at p is generated first, because the loop at depth p tries smaller choices first.
:::

## The pattern

```cpp
// ① the partial answer, and what is still available
int remaining[LETTERS];
string word;
// position = how many places are already filled (word[0..position-1])
void generate(int position) {
    // ② base case: every place is filled, so record the answer
    if (position == length) { output += word; output += '\n'; return; }
    // ③ try every choice in the order the answers must come out; skip what is not allowed
    for (int letter = 0; letter < LETTERS; letter++) {
        if (remaining[letter] == 0) continue;
        // ④ choose, explore, un-choose
        remaining[letter]--;
        word[position] = char('A' + letter);
        generate(position + 1);
        remaining[letter]++;
    }
}
```

Print through one `string output`: there can be millions of lines.

## The map

| step | problem | ① state | ③ choices at each position | what is new |
|---|---|---|---|---|
| 1 | ex00e5 | `bits`, the current run of 1s, `found` | `'0'` then `'1'` | facts carried down as parameters |
| 2 | ex00e4 | `barcode`, `onesUsed` | `'0'` then `'1'`, if the 1s can still fit | a feasibility test before each choice |
| 3 | da67_f_abc_permutation | `word`, `remaining[3]` | A, B, C while copies are left | a multiset: counts instead of `used[]` |
| 4 | da68_f_abcd_permutation | `word`, `remaining[4]` | A, B, C, D | the same code with 4 letters |
| 5 | 69_AG1 | `bracelet`, `remaining[26]` | every bead kind still left | a test at the leaf: keep it only if ≤ its reverse |
| 6 | a64_q1_permu_before | `permutation`, `used[]` | values 0..n−1 not used and allowed by a rule | a precedence rule checked at the choice |
| 7 | ex07e1_nqueen | `columnUsed`, two diagonal arrays | every column of the row not attacked | the position is a row; O(1) attack test |

## Problem by problem

{{prob:ex00e5}}

**The tree of all bit strings.** Every position has two choices, `'0'` then `'1'`, which gives increasing numeric order. There is no "available" set to restore; instead two small facts travel down as **parameters** (the length of the current run of 1s and whether k ones in a row were already seen). Parameters are copied per call, so "un-choose" is automatic.

- ① `bits`, plus the parameters `currentRun` and `found`
- ② at `position == length`, print only if `found`
- ③ `'0'` first, then `'1'`
- ④ write the bit, recurse with the updated run

{{map:ex00e5 1=5-11 2=13-16 3=17 4=18-21}}

{{prob:ex00e4}}

**New: test before choosing.** Exactly A ones in B places. Before writing `'0'`, check the remaining places can still hold every needed 1; before writing `'1'`, check a 1 is still needed. Dead branches are never entered, so **every leaf is an answer**.

- ① `barcode` and `onesUsed`
- ② a full code is always valid thanks to the tests
- ③ `'0'` if `onesLeft <= placesLeft − 1`, `'1'` if `onesLeft > 0`
- ④ write, recurse

{{map:ex00e4 1=5-10 2=12-16 3=17-20,24-25 4=21-22,26-27}}

{{prob:da67_f_abc_permutation}}

**New: a multiset, so keep counts.** Each letter may be used a limited number of times. `remaining[letter]` is the available set: skip a letter at 0, decrement it to choose, increment it back to un-choose. The count must be printed **before** the strings, so the strings are buffered.

- ① `word`, `remaining[3]`
- ② record the string and count it
- ③ A, B, C in order, skipping used-up letters
- ④ `remaining--`, write, recurse, `remaining++`

{{map:da67_f_abc_permutation 1=5-10 2=14-19 3=20-22 4=23-26}}

{{prob:da68_f_abcd_permutation}}

**Nothing new: the pattern is reusable.** The only change from ABC is `LETTERS = 4` and one more count to read. This is the point of learning the pattern: the second problem is a one-line change.

- ① `word`, `remaining[4]`
- ② record and count
- ③ A, B, C, D in order
- ④ choose, explore, un-choose

{{map:da68_f_abcd_permutation 1=5-10 2=14-19 3=20-22 4=23-26}}

{{prob:69_AG1}}

**New: a filter at the leaf.** The generator is the ABC one with up to 26 kinds. A bracelet and its flip are the same bracelet, and the generator produces both. Keep only the one that is ≤ its reverse: comparing from the outside in, the first different pair decides. A palindrome equals its reverse and is kept once.

- ① `bracelet`, `remaining[26]`
- ② compare with the reverse, keep if not larger
- ③ every bead kind with beads left
- ④ choose, explore, un-choose

{{map:69_AG1 1=5-9 2=12-25 3=26-28 4=29-32}}

{{prob:a64_q1_permu_before}}

**New: a rule checked at the moment it could break.** "a must come before b" can only be broken when b is placed while a is not yet placed. Checking exactly then cuts the branch at once, so no dead branch survives a single step.

- ① `permutation`, `used[]`, `mustComeAfter[]`
- ② print the permutation
- ③ values 0..n−1 that are not used **and** whose required predecessor is already used
- ④ `used = true`, write, recurse, `used = false`

{{map:a64_q1_permu_before 1=5-11 2=14-21 3=22-26 4=27-30}}

{{prob:ex07e1_nqueen}}

**New: choose the position cleverly.** One queen per row, so the position is the row and rows never clash. The available set is three boolean arrays: columns, "\" diagonals (`row − column + n − 1`) and "/" diagonals (`row + column`). Testing a square is O(1), and choose / un-choose set and clear three flags.

- ① `columnUsed`, `diagonalUsed`, `antiDiagonalUsed`
- ② a full board: count it
- ③ every column of this row that no flag blocks
- ④ set the three flags, recurse, clear them

{{map:ex07e1_nqueen 1=4-10 2=12 3=13-16 4=17-19}}

## Traps

:::warn Mistakes that cost points
- **Forgetting to un-choose.** The next sibling then starts from a wrong state and answers disappear.
- **Sorting the output afterwards.** Not needed: try the choices in order and the answers come out sorted.
- **Printing with `endl` or one `cout` per character.** Millions of lines need one buffered `string`.
- **Testing a rule only at the leaf.** It works but explores many dead branches; test as early as the rule can be decided (Barcode, Permutation with Constraint).
:::
==== th
## ทำงานอย่างไร

Backtracking สร้างคำตอบ**ทีละตำแหน่ง** ในแต่ละตำแหน่ง ลองทุกตัวเลือกที่อนุญาตตามลำดับ ลงลึกต่อด้วยตัวเลือกนั้น แล้ว**ถอน**ตัวเลือกออกก่อนลองตัวถัดไป การเรียกฟังก์ชันเป็นต้นไม้ ทุกเส้นทางจากรากถึงใบคือคำตอบที่สมบูรณ์หนึ่งคำตอบ

```diagram
                       ""                       position 0: try A, then B
               /                \
             "A"                "B"             position 1: only what is still available
           /     \             /    \
        "AA"    "AB"        "BA"    "BB"        position 2 = length: print the leaf
```

สามบรรทัดที่ซ้ำในทุกเฉลย

1. **เลือก (choose)**: ทำเครื่องหมายว่าตัวเลือกถูกใช้ และเขียนลงที่ `position`
2. **สำรวจ (explore)**: เรียก `generate(position + 1)`
3. **ถอน (un-choose)**: คืนตัวเลือก เพื่อให้พี่น้องตัวถัดไปเริ่มจากสถานะเดิม

**ลำดับ**การลองตัวเลือกกำหนดลำดับของผลลัพธ์ ลองตัวอักษร (หรือตัวเลข) จากน้อยไปมากในทุกตำแหน่ง คำตอบจะออกมาตามลำดับพจนานุกรมโดยไม่ต้องเรียง

## ทำไมถึงถูก

:::proof ทุกคำตอบ ครั้งเดียวพอดี
- **ทุกคำตอบถูกพบ** คำตอบคือลำดับของตัวเลือก ในทุกตำแหน่งลูปลองทุกตัวเลือกที่อนุญาต เส้นทางของคำตอบที่ถูกต้องใด ๆ จึงมีอยู่ในต้นไม้
- **ไม่มีคำตอบซ้ำ** ใบสองใบต่างกันตรงตำแหน่งแรกที่เส้นทางแยก จึงเป็นสตริงต่างกัน
- **สถานะถูกต้องทุกโหนด** "ถอน" คืนสิ่งที่ "เลือก" เปลี่ยนไปพอดี เมื่อลูปไปตัวเลือกถัดไป สถานะจึงเหมือนตอนเข้าโหนดนั้น
- **ลำดับพจนานุกรม** ถ้าคำตอบสองคำต่างกันครั้งแรกที่ตำแหน่ง p ตัวที่มีตัวเลือกเล็กกว่าที่ p ถูกสร้างก่อน เพราะลูปที่ระดับ p ลองตัวเลือกที่เล็กกว่าก่อน
:::

## รูปแบบโค้ด

```cpp
// ① the partial answer, and what is still available
int remaining[LETTERS];
string word;
// position = how many places are already filled (word[0..position-1])
void generate(int position) {
    // ② base case: every place is filled, so record the answer
    if (position == length) { output += word; output += '\n'; return; }
    // ③ try every choice in the order the answers must come out; skip what is not allowed
    for (int letter = 0; letter < LETTERS; letter++) {
        if (remaining[letter] == 0) continue;
        // ④ choose, explore, un-choose
        remaining[letter]--;
        word[position] = char('A' + letter);
        generate(position + 1);
        remaining[letter]++;
    }
}
```

พิมพ์ผ่าน `string output` ตัวเดียว เพราะอาจมีหลายล้านบรรทัด

## แผนที่

| ขั้น | โจทย์ | ① สถานะ | ③ ตัวเลือกในแต่ละตำแหน่ง | อะไรใหม่ |
|---|---|---|---|---|
| 1 | ex00e5 | `bits`, run ของ 1 ปัจจุบัน, `found` | `'0'` แล้ว `'1'` | ข้อเท็จจริงส่งลงไปเป็นพารามิเตอร์ |
| 2 | ex00e4 | `barcode`, `onesUsed` | `'0'` แล้ว `'1'` ถ้า 1 ยังใส่ได้พอ | ทดสอบความเป็นไปได้ก่อนเลือก |
| 3 | da67_f_abc_permutation | `word`, `remaining[3]` | A, B, C ขณะที่ยังเหลือ | multiset: ใช้จำนวนนับแทน `used[]` |
| 4 | da68_f_abcd_permutation | `word`, `remaining[4]` | A, B, C, D | โค้ดเดิม 4 ตัวอักษร |
| 5 | 69_AG1 | `bracelet`, `remaining[26]` | ลูกปัดทุกชนิดที่ยังเหลือ | ทดสอบที่ใบ: เก็บเฉพาะเมื่อ ≤ ตัวกลับด้าน |
| 6 | a64_q1_permu_before | `permutation`, `used[]` | ค่า 0..n−1 ที่ยังไม่ใช้และกฎอนุญาต | กฎลำดับก่อนหลังตรวจตอนเลือก |
| 7 | ex07e1_nqueen | `columnUsed` และอาร์เรย์แนวทแยงสองชุด | ทุกคอลัมน์ของแถวที่ไม่ถูกโจมตี | ตำแหน่งคือแถว ตรวจการโจมตีใน O(1) |

## ไล่ทีละข้อ

{{prob:ex00e5}}

**ต้นไม้ของสตริงบิตทั้งหมด** ทุกตำแหน่งมีสองตัวเลือก `'0'` แล้ว `'1'` ซึ่งให้ลำดับตัวเลขจากน้อยไปมาก ไม่มีเซต "ที่ยังเหลือ" ให้คืน แต่มีข้อเท็จจริงเล็ก ๆ สองอย่างส่งลงไปเป็น**พารามิเตอร์** (ความยาว run ของ 1 ปัจจุบัน และเคยเจอ 1 ติดกัน k ตัวแล้วหรือยัง) พารามิเตอร์ถูกคัดลอกต่อการเรียก "ถอน" จึงเกิดเองอัตโนมัติ

- ① `bits` และพารามิเตอร์ `currentRun` กับ `found`
- ② ที่ `position == length` พิมพ์เฉพาะเมื่อ `found`
- ③ `'0'` ก่อน แล้ว `'1'`
- ④ เขียนบิต แล้วเรียกต่อด้วย run ที่อัปเดต

{{map:ex00e5 1=5-11 2=13-16 3=17 4=18-21}}

{{prob:ex00e4}}

**ใหม่: ทดสอบก่อนเลือก** ต้องมี 1 พอดี A ตัวใน B ตำแหน่ง ก่อนเขียน `'0'` ตรวจว่าตำแหน่งที่เหลือยังใส่ 1 ที่ต้องการได้ครบ ก่อนเขียน `'1'` ตรวจว่ายังต้องการ 1 อยู่ กิ่งที่ไปไม่รอดจะไม่ถูกเข้าเลย **ทุกใบจึงเป็นคำตอบ**

- ① `barcode` และ `onesUsed`
- ② โค้ดที่ครบถูกต้องเสมอเพราะการทดสอบ
- ③ `'0'` ถ้า `onesLeft <= placesLeft − 1` และ `'1'` ถ้า `onesLeft > 0`
- ④ เขียน แล้วเรียกต่อ

{{map:ex00e4 1=5-10 2=12-16 3=17-20,24-25 4=21-22,26-27}}

{{prob:da67_f_abc_permutation}}

**ใหม่: multiset จึงเก็บจำนวนนับ** แต่ละตัวอักษรใช้ได้จำนวนจำกัด `remaining[letter]` คือเซตที่ยังเหลือ: ข้ามตัวที่เป็น 0 ลดลงตอนเลือก เพิ่มกลับตอนถอน ต้องพิมพ์จำนวน**ก่อน**สตริง จึงเก็บสตริงไว้ในบัฟเฟอร์

- ① `word`, `remaining[3]`
- ② บันทึกสตริงและนับ
- ③ A, B, C ตามลำดับ ข้ามตัวที่หมดแล้ว
- ④ `remaining--` เขียน เรียกต่อ `remaining++`

{{map:da67_f_abc_permutation 1=5-10 2=14-19 3=20-22 4=23-26}}

{{prob:da68_f_abcd_permutation}}

**ไม่มีอะไรใหม่: รูปแบบนำกลับมาใช้ได้** สิ่งเดียวที่เปลี่ยนจาก ABC คือ `LETTERS = 4` และอ่านจำนวนเพิ่มอีกตัว นี่คือประโยชน์ของการเรียนรูปแบบ: โจทย์ข้อที่สองแก้แค่บรรทัดเดียว

- ① `word`, `remaining[4]`
- ② บันทึกและนับ
- ③ A, B, C, D ตามลำดับ
- ④ เลือก สำรวจ ถอน

{{map:da68_f_abcd_permutation 1=5-10 2=14-19 3=20-22 4=23-26}}

{{prob:69_AG1}}

**ใหม่: ตัวกรองที่ใบ** ตัวสร้างคือแบบ ABC ที่มีได้ถึง 26 ชนิด กำไลกับกำไลที่พลิกกลับคือกำไลเดียวกัน และตัวสร้างสร้างออกมาทั้งสองแบบ เก็บเฉพาะแบบที่ ≤ ตัวกลับด้าน: เทียบจากนอกเข้าใน คู่แรกที่ต่างกันเป็นตัวตัดสิน palindrome เท่ากับตัวกลับด้านจึงถูกเก็บครั้งเดียว

- ① `bracelet`, `remaining[26]`
- ② เทียบกับตัวกลับด้าน เก็บถ้าไม่มากกว่า
- ③ ลูกปัดทุกชนิดที่ยังเหลือ
- ④ เลือก สำรวจ ถอน

{{map:69_AG1 1=5-9 2=12-25 3=26-28 4=29-32}}

{{prob:a64_q1_permu_before}}

**ใหม่: ตรวจกฎตอนที่กฎอาจถูกละเมิด** "a ต้องมาก่อน b" ถูกละเมิดได้เฉพาะตอนวาง b ขณะที่ a ยังไม่ถูกวาง การตรวจตอนนั้นพอดีตัดกิ่งทันที ไม่มีกิ่งตายที่อยู่รอดเกินหนึ่งก้าว

- ① `permutation`, `used[]`, `mustComeAfter[]`
- ② พิมพ์ permutation
- ③ ค่า 0..n−1 ที่ยังไม่ใช้ **และ**ตัวที่ต้องมาก่อนถูกใช้แล้ว
- ④ `used = true` เขียน เรียกต่อ `used = false`

{{map:a64_q1_permu_before 1=5-11 2=14-21 3=22-26 4=27-30}}

{{prob:ex07e1_nqueen}}

**ใหม่: เลือกตำแหน่งอย่างฉลาด** ราชินีแถวละหนึ่งตัว ตำแหน่งจึงคือแถว และแถวไม่มีวันชนกัน เซตที่ยังเหลือคืออาร์เรย์ boolean สามชุด: คอลัมน์ แนวทแยง "\" (`row − column + n − 1`) และแนวทแยง "/" (`row + column`) การตรวจช่องใช้ O(1) และการเลือก / ถอนคือการตั้งและล้างธงสามตัว

- ① `columnUsed`, `diagonalUsed`, `antiDiagonalUsed`
- ② กระดานเต็ม: นับหนึ่ง
- ③ ทุกคอลัมน์ของแถวนี้ที่ไม่มีธงไหนกั้น
- ④ ตั้งธงสามตัว เรียกต่อ แล้วล้าง

{{map:ex07e1_nqueen 1=4-10 2=12 3=13-16 4=17-19}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **ลืมถอน** พี่น้องตัวถัดไปจะเริ่มจากสถานะผิด และคำตอบหายไป
- **เรียงผลลัพธ์ภายหลัง** ไม่จำเป็น: ลองตัวเลือกตามลำดับแล้วคำตอบจะออกมาเรียงเอง
- **พิมพ์ด้วย `endl` หรือ `cout` ทีละตัวอักษร** หลายล้านบรรทัดต้องใช้ `string` บัฟเฟอร์ตัวเดียว
- **ตรวจกฎเฉพาะที่ใบ** ได้ผลแต่สำรวจกิ่งตายจำนวนมาก ให้ตรวจเร็วที่สุดเท่าที่กฎตัดสินได้ (Barcode, Permutation with Constraint)
:::
