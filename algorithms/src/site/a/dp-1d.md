complexity: O(n × number of terms looked back)
==== en
## How it works

Dynamic programming is recursion **without repeated work**. When a recursive definition asks for the same sub-answer many times, compute each sub-answer **once**, store it in a table, and fill the table in an order where everything an entry needs is already there.

```diagram
plain recursion F(5)                         table, filled left to right
            F5                                 i      0  1  2  3  4  5
         /      \                              F[i]   0  1  1  2  3  5
       F4        F3                                         ^  ^
      /  \      /  \                                        |  └ F[3] = F[2] + F[1]
    F3   F2   F2   F1     F3 twice, F2 three    each entry: two look-ups, computed once
   ...                    times: exponential    total O(n)
```

Five decisions give every DP solution:

1. **State**: what does `table[i]` mean, in one sentence?
2. **Base**: the entries you know without the recurrence.
3. **Order**: fill so that every entry an entry needs is already final.
4. **Transition**: the recurrence, found by asking "what happened **last**?"
5. **Answer**: which entry (or which combination) is asked for.

In one dimension, the state is one number (a length, an index, an amount), and the order is simply increasing.

## Why it is correct

:::proof Same values, computed once
Each `table[i]` is defined by the recurrence from smaller indices. Filling in increasing order means those smaller entries are already final when `table[i]` is computed, so by induction every entry equals the value of the recursive definition. Each entry is computed once, so the time is (number of entries) × (work per entry).
:::

**"Decide by the last step"** is how the recurrence is found in counting problems: split every object of size n by what its last part is. The groups do not overlap and together contain everything, so the count is the sum of the group counts.

## The pattern

```cpp
// ① the table: value[i] = the answer for size i
vector<long long> value(n + 1);
// ② the base entries
value[0] = 0;
value[1] = 1;
// ③ increasing order: everything value[i] needs is already filled
for (int i = 2; i <= n; i++) {
    // ④ the recurrence: look back at smaller sizes
    value[i] = value[i - 1] + value[i - 2];
}
// ⑤ the answer
cout << value[n] << '\n';
```

## The map

| step | problem | ① state | ② base | ④ recurrence | what is new |
|---|---|---|---|---|---|
| 1 | ex02e1_fibo | `fib[i] = F(i)` | F(0), F(1) | `fib[i−1] + fib[i−2]` | the idea itself |
| 2 | da66_f1_linear_recurrence | `value[i] = R(i) mod 32717` | the k given values | Σ c_j · value[i − j] | k terms back, modulo after each step |
| 3 | a62_q1b_chocolate | `ways[L]` = ways to eat L pieces | `ways[0] = 1` | Σ ways[L − s] over allowed s | the recurrence is derived, not given |

## Problem by problem

{{prob:ex02e1_fibo}}

**The pattern in four lines.** The recursive definition calls F(i) exponentially often; the table computes each of the N + 1 values once. F(45) is about 1.1·10⁹, so `long long` is comfortable.

- ① `fib[46]`
- ② `fib[0] = 0`, `fib[1] = 1`
- ③ `index = 2..n`
- ④ `fib[index − 1] + fib[index − 2]`
- ⑤ `fib[n]`

{{map:ex02e1_fibo 1=9 2=10-11 3=12 4=13 5=14}}

{{prob:da66_f1_linear_recurrence}}

**New: k terms back, and a modulus.** R(i) needs the k values before it, so the transition is an inner loop over `back = 1..k`. Reducing mod 32717 after every multiply-add keeps the numbers small; the product of two values below 32717 fits in `long long` easily.

- ① `value[index] = R(index) mod 32717`
- ② the k starting values, reduced
- ③ `index = k..n`
- ④ inner loop: `sum += c[back] · value[index − back]`, mod each time
- ⑤ `value[n]`

{{map:da66_f1_linear_recurrence 1=13-14 2=17-21 3=22-23 4=24-28 5=30}}

{{prob:a62_q1b_chocolate}}

**New: find the recurrence yourself.** Split every way of eating L pieces by **the last day**: if it ate s pieces, the days before ate L − s pieces in any valid way. So `ways[L] = Σ ways[L − s]` over the allowed s ≤ L. The base `ways[0] = 1` means "nothing left to eat: exactly one way (stop)".

- ① `ways[length]`
- ② `ways[0] = 1`
- ③ `length = 1..pieces`
- ④ add `ways[length − s]` for every allowed s ≤ length, mod 1 000 003
- ⑤ `ways[pieces]`

{{map:a62_q1b_chocolate 1=16-19 2=20 3=21-22 4=23-26 5=28}}

## Traps

:::warn Mistakes that cost points
- **Plain recursion without a table.** Correct, but exponential; Fibonacci 45 already takes seconds.
- **Wrong base for counting.** `ways[0] = 1`, not 0: the empty plan is one plan. With 0 every count becomes 0.
- **Taking the modulus only at the end.** The intermediate sums overflow long before. Reduce after every addition or multiplication.
- **Index below 0.** Check `s <= length` before reading `ways[length − s]`.
:::
==== th
## ทำงานอย่างไร

Dynamic programming คือ recursion **ที่ไม่ทำงานซ้ำ** เมื่อนิยามแบบ recursive ถามหาคำตอบย่อยเดิมหลายครั้ง ให้คำนวณแต่ละคำตอบย่อย**ครั้งเดียว** เก็บลงตาราง และเติมตารางตามลำดับที่ทุกอย่างที่ช่องหนึ่งต้องการมีอยู่แล้ว

```diagram
plain recursion F(5)                         table, filled left to right
            F5                                 i      0  1  2  3  4  5
         /      \                              F[i]   0  1  1  2  3  5
       F4        F3                                         ^  ^
      /  \      /  \                                        |  └ F[3] = F[2] + F[1]
    F3   F2   F2   F1     F3 twice, F2 three    each entry: two look-ups, computed once
   ...                    times: exponential    total O(n)
```

การตัดสินใจห้าอย่างให้เฉลย DP ทุกข้อ

1. **สถานะ (state)**: `table[i]` หมายถึงอะไร ในหนึ่งประโยค
2. **ฐาน (base)**: ช่องที่รู้ค่าโดยไม่ต้องใช้ความสัมพันธ์เวียนเกิด
3. **ลำดับ (order)**: เติมให้ทุกช่องที่ช่องหนึ่งต้องการเป็นค่าสุดท้ายแล้ว
4. **การเปลี่ยนสถานะ (transition)**: ความสัมพันธ์เวียนเกิด หาได้โดยถามว่า "อะไรเกิดขึ้น**สุดท้าย**"
5. **คำตอบ**: ช่องไหน (หรือรวมช่องไหน) ที่โจทย์ถาม

ในหนึ่งมิติ สถานะคือตัวเลขหนึ่งตัว (ความยาว ดัชนี จำนวน) และลำดับก็แค่จากน้อยไปมาก

## ทำไมถึงถูก

:::proof ค่าเดิม คำนวณครั้งเดียว
แต่ละ `table[i]` นิยามด้วยความสัมพันธ์เวียนเกิดจากดัชนีที่เล็กกว่า การเติมจากน้อยไปมากทำให้ช่องที่เล็กกว่าเป็นค่าสุดท้ายแล้วเมื่อคำนวณ `table[i]` โดยอุปนัย ทุกช่องจึงเท่ากับค่าของนิยามแบบ recursive แต่ละช่องคำนวณครั้งเดียว เวลาจึงเท่ากับ (จำนวนช่อง) × (งานต่อช่อง)
:::

**"ตัดสินจากก้าวสุดท้าย"** คือวิธีหาความสัมพันธ์เวียนเกิดในโจทย์นับ: แบ่งทุกสิ่งขนาด n ตามชิ้นสุดท้ายของมัน กลุ่มไม่ซ้อนกันและรวมกันได้ครบทุกอย่าง จำนวนทั้งหมดจึงเท่ากับผลรวมของจำนวนในแต่ละกลุ่ม

## รูปแบบโค้ด

```cpp
// ① the table: value[i] = the answer for size i
vector<long long> value(n + 1);
// ② the base entries
value[0] = 0;
value[1] = 1;
// ③ increasing order: everything value[i] needs is already filled
for (int i = 2; i <= n; i++) {
    // ④ the recurrence: look back at smaller sizes
    value[i] = value[i - 1] + value[i - 2];
}
// ⑤ the answer
cout << value[n] << '\n';
```

## แผนที่

| ขั้น | โจทย์ | ① สถานะ | ② ฐาน | ④ ความสัมพันธ์เวียนเกิด | อะไรใหม่ |
|---|---|---|---|---|---|
| 1 | ex02e1_fibo | `fib[i] = F(i)` | F(0), F(1) | `fib[i−1] + fib[i−2]` | ตัวแนวคิดเอง |
| 2 | da66_f1_linear_recurrence | `value[i] = R(i) mod 32717` | ค่าเริ่มต้น k ตัว | Σ c_j · value[i − j] | ย้อนหลัง k พจน์ mod ทุกก้าว |
| 3 | a62_q1b_chocolate | `ways[L]` = จำนวนวิธีกิน L ชิ้น | `ways[0] = 1` | Σ ways[L − s] ทุก s ที่อนุญาต | ต้องหาความสัมพันธ์เอง ไม่ได้ให้มา |

## ไล่ทีละข้อ

{{prob:ex02e1_fibo}}

**รูปแบบในสี่บรรทัด** นิยามแบบ recursive เรียก F(i) จำนวนครั้งแบบเอกซ์โพเนนเชียล ตารางคำนวณค่าทั้ง N + 1 ค่าค่าละครั้ง F(45) ราว 1.1·10⁹ ใช้ `long long` สบาย ๆ

- ① `fib[46]`
- ② `fib[0] = 0`, `fib[1] = 1`
- ③ `index = 2..n`
- ④ `fib[index − 1] + fib[index − 2]`
- ⑤ `fib[n]`

{{map:ex02e1_fibo 1=9 2=10-11 3=12 4=13 5=14}}

{{prob:da66_f1_linear_recurrence}}

**ใหม่: ย้อนหลัง k พจน์ และมีการ mod** R(i) ต้องใช้ k ค่าก่อนหน้า การเปลี่ยนสถานะจึงเป็นลูปข้างใน `back = 1..k` การ mod 32717 หลังการคูณบวกทุกครั้งทำให้ตัวเลขเล็ก ผลคูณของค่าสองค่าที่น้อยกว่า 32717 ใส่ใน `long long` ได้สบาย

- ① `value[index] = R(index) mod 32717`
- ② ค่าเริ่มต้น k ตัว mod แล้ว
- ③ `index = k..n`
- ④ ลูปข้างใน: `sum += c[back] · value[index − back]` mod ทุกครั้ง
- ⑤ `value[n]`

{{map:da66_f1_linear_recurrence 1=13-14 2=17-21 3=22-23 4=24-28 5=30}}

{{prob:a62_q1b_chocolate}}

**ใหม่: หาความสัมพันธ์เวียนเกิดเอง** แบ่งทุกวิธีกิน L ชิ้นตาม**วันสุดท้าย**: ถ้าวันนั้นกิน s ชิ้น วันก่อนหน้าก็กิน L − s ชิ้นด้วยวิธีที่ถูกต้องวิธีใดก็ได้ จึงได้ `ways[L] = Σ ways[L − s]` ทุก s ≤ L ที่อนุญาต ฐาน `ways[0] = 1` หมายถึง "ไม่เหลืออะไรให้กิน: มีหนึ่งวิธีพอดี (หยุด)"

- ① `ways[length]`
- ② `ways[0] = 1`
- ③ `length = 1..pieces`
- ④ บวก `ways[length − s]` ทุก s ≤ length ที่อนุญาต mod 1 000 003
- ⑤ `ways[pieces]`

{{map:a62_q1b_chocolate 1=16-19 2=20 3=21-22 4=23-26 5=28}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **recursion ล้วนไม่มีตาราง** ถูกแต่เป็นเอกซ์โพเนนเชียล Fibonacci 45 ก็ใช้หลายวินาทีแล้ว
- **ฐานผิดในโจทย์นับ** `ways[0] = 1` ไม่ใช่ 0: แผนว่างคือหนึ่งแผน ถ้าเป็น 0 ทุกจำนวนจะเป็น 0
- **mod ตอนท้ายครั้งเดียว** ผลรวมระหว่างทาง overflow ไปนานแล้ว mod หลังการบวกหรือคูณทุกครั้ง
- **ดัชนีต่ำกว่า 0** ตรวจ `s <= length` ก่อนอ่าน `ways[length − s]`
:::
