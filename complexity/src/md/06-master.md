# บทที่ 06 · Recursion tree และ Master theorem (II)

<p class="lead">Recursion tree ทำให้ "เห็น" ว่างานทั้งหมดของการเรียกซ้ำกระจายอยู่ที่ไหน ส่วน Master theorem คือสูตรสำเร็จที่สรุปผลของ recursion tree สำหรับ recurrence แบบ $T(n) = aT(n/b) + f(n)$ บทนี้ยังรวมเทคนิคสำหรับ recurrence ที่ Master theorem ใช้ไม่ได้ด้วย</p>

## 6.1 Recursion tree

**วิธีการ**
1. วาดต้นไม้: แต่ละโหนดคือการเรียกหนึ่งครั้ง เขียน **งานนอกการเรียกซ้ำ** ($f$ ของขนาดนั้น) ไว้ที่โหนด
2. หา **ผลรวมงานในแต่ละชั้น**
3. หา **จำนวนชั้น** (ความลึก) และ **จำนวนใบ**
4. รวมทุกชั้น (มักเป็นอนุกรมเรขาคณิต: ดูว่าชั้นบนสุด ชั้นล่างสุด หรือทุกชั้นเท่ากันที่ครอบงำ)

### ตัวอย่าง 1: $T(n) = 2T(n/2) + n$

```diagram
ชั้น 0                  n                       งานรวม n
                    ╱       ╲
ชั้น 1           n/2         n/2                 งานรวม n
                ╱   ╲       ╱   ╲
ชั้น 2       n/4   n/4   n/4   n/4               งานรวม n
               ⋮     ⋮     ⋮     ⋮
ชั้น log n   1  1  1  1 ... 1  1  1  (n ใบ)       งานรวม n
```
ทุกชั้นงานเท่ากัน ($n$) มี $\log_2 n + 1$ ชั้น รวม $\Theta(n\log n)$

### ตัวอย่าง 2: $T(n) = 3T(n/4) + n^2$

ชั้นที่ $i$ มี $3^i$ โหนด แต่ละโหนดขนาด $n/4^i$ งานต่อโหนด $(n/4^i)^2$
$$\text{งานชั้น } i = 3^i\left(\frac{n}{4^i}\right)^2 = \left(\frac{3}{16}\right)^i n^2$$
เป็นอนุกรมเรขาคณิต **ลดลง** ($r = 3/16$) ผลรวมถูกครอบงำด้วยชั้นบนสุด
$$T(n) \le n^2 \sum_{i=0}^{\infty}\left(\frac3{16}\right)^i + \Theta(\text{จำนวนใบ}) = \frac{16}{13}n^2 + \Theta(n^{\log_4 3}) \in \Theta(n^2)$$
(จำนวนใบ $3^{\log_4 n} = n^{\log_4 3} \approx n^{0.79}$ น้อยกว่า $n^2$)

### ตัวอย่าง 3: $T(n) = 4T(n/2) + n$

งานชั้น $i$: $4^i \cdot \frac{n}{2^i} = 2^i n$ เป็นเรขาคณิต **เพิ่มขึ้น** ชั้นล่างสุดครอบงำ จำนวนใบ $= 4^{\log_2 n} = n^2$ คำตอบ $\Theta(n^2)$

### ตัวอย่าง 4 (แบ่งไม่เท่ากัน): $T(n) = T(n/3) + T(2n/3) + n$

```diagram
ชั้น 0                    n                          รวม n
                    ╱            ╲
ชั้น 1           n/3             2n/3                 รวม n
               ╱    ╲          ╱      ╲
ชั้น 2      n/9    2n/9     2n/9     4n/9             รวม n
             ⋮       ⋮        ⋮        ⋮
กิ่งซ้ายสุดหมดที่ชั้น log₃ n     กิ่งขวาสุดหมดที่ชั้น log_{3/2} n
```
- ทุกชั้นที่ยังเต็ม มีงานรวม $n$ พอดี (เพราะ $\frac13 + \frac23 = 1$) ชั้นล่าง ๆ มีบางกิ่งหมดแล้ว จึงมีงาน $\le n$
- ต้นไม้ลึกสุด $\log_{3/2} n$ ชั้น ได้ขอบบน $T(n) \le n\log_{3/2} n + (\text{ใบ}) \in O(n\log n)$
- ชั้นที่ $0$ ถึง $\log_3 n$ เต็มทุกชั้น ได้ขอบล่าง $T(n) \ge n\log_3 n \in \Omega(n\log n)$

สรุป $\Theta(n\log n)$ (บทเรียน: quicksort ที่แบ่งได้ด้วยสัดส่วนคงที่ใด ๆ เช่น 1:9 ก็ยังเป็น $\Theta(n\log n)$)

### ตัวอย่าง 5: $T(n) = T(n/2) + T(n/4) + n$

งานชั้น $i$ (ถ้ายังเต็ม) คือ $\left(\frac12 + \frac14\right)^i n = \left(\frac34\right)^i n$ ลดลงแบบเรขาคณิต รวม $\le 4n$ ได้ $\Theta(n)$
**กฎทั่วไป:** สำหรับ $T(n) = T(\alpha n) + T(\beta n) + n$ ถ้า $\alpha + \beta < 1$ ได้ $\Theta(n)$, ถ้า $\alpha + \beta = 1$ ได้ $\Theta(n \log n)$

## 6.2 Master theorem

:::thm Master theorem
ให้ $a \ge 1$ และ $b > 1$ เป็นค่าคงที่ $f(n)$ เป็นฟังก์ชันที่เป็นบวกเมื่อ $n$ ใหญ่ และ
$$T(n) = a\,T(n/b) + f(n)$$
(โดย $n/b$ จะเป็น $\lfloor n/b \rfloor$ หรือ $\lceil n/b \rceil$ ก็ได้) เปรียบเทียบ $f(n)$ กับ $n^{\log_b a}$ (จำนวนใบของต้นไม้)

1. ถ้า $f(n) = O(n^{\log_b a - \varepsilon})$ สำหรับค่าคงที่ $\varepsilon > 0$ บางค่า แล้ว $T(n) = \Theta(n^{\log_b a})$
2. ถ้า $f(n) = \Theta(n^{\log_b a})$ แล้ว $T(n) = \Theta(n^{\log_b a}\log n)$
3. ถ้า $f(n) = \Omega(n^{\log_b a + \varepsilon})$ สำหรับค่าคงที่ $\varepsilon > 0$ บางค่า **และ** $a f(n/b) \le c f(n)$ สำหรับค่าคงที่ $c < 1$ บางค่าเมื่อ $n$ ใหญ่ (เงื่อนไข regularity) แล้ว $T(n) = \Theta(f(n))$
:::

### ความหมายจาก recursion tree

| กรณี | ใครชนะ | งานต่อชั้น | คำตอบ |
|---|---|---|---|
| 1 | **ใบ** มีมากจนงานรวมชั้นล่างสุดชนะ | เพิ่มขึ้นแบบเรขาคณิตลงล่าง | จำนวนใบ $n^{\log_b a}$ |
| 2 | **เสมอ** | เท่ากันทุกชั้น | (งานต่อชั้น) × (จำนวนชั้น $\log n$) |
| 3 | **ราก** ชนะ | ลดลงแบบเรขาคณิตลงล่าง | งานที่ราก $f(n)$ |

:::warn "polynomially" สำคัญมาก
กรณี 1 และ 3 ต้องการให้ $f$ ต่างจาก $n^{\log_b a}$ **อย่างน้อยตัวคูณ $n^{\varepsilon}$** (polynomially smaller/larger) ไม่ใช่แค่ "เล็กกว่า/ใหญ่กว่า" เช่น $f(n) = n\log n$ เทียบกับ $n^{\log_2 2} = n$: ใหญ่กว่าจริง แต่ใหญ่กว่าแค่ $\log n$ ซึ่งน้อยกว่า $n^\varepsilon$ ทุก $\varepsilon > 0$ จึง **ไม่เข้ากรณี 3** (ตก "ช่องว่าง" ระหว่างกรณี 2 กับ 3)
:::

### Master theorem แบบขยายกรณี 2 (ใช้บ่อยมาก)

:::thm กรณี 2 แบบขยาย
ถ้า $f(n) = \Theta(n^{\log_b a}\log^k n)$ สำหรับค่าคงที่ $k \ge 0$ แล้ว
$$T(n) = \Theta(n^{\log_b a}\log^{k+1} n)$$
(ส่วนกรณี $k = -1$ คือ $f = \Theta(n^{\log_b a}/\log n)$ ให้ $\Theta(n^{\log_b a}\log\log n)$ และ $k < -1$ ให้ $\Theta(n^{\log_b a})$)
:::

ตัวอย่าง: $T(n) = 2T(n/2) + n\log n$ มี $n^{\log_2 2} = n$, $f = n\log^1 n$ ได้ $k = 1$ จึง $T(n) = \Theta(n\log^2 n)$ ตรงกับที่คำนวณในบทที่ 5

### Master theorem ฉบับง่ายสำหรับ $f(n) = \Theta(n^d)$

:::thm
ถ้า $T(n) = aT(n/b) + \Theta(n^d)$ โดย $d \ge 0$ เปรียบเทียบ $a$ กับ $b^d$
$$T(n) = \begin{cases}\Theta(n^d) & \text{if } a < b^d \quad(\text{เท่ากับ } d > \log_b a)\\ \Theta(n^d\log n) & \text{if } a = b^d\\ \Theta(n^{\log_b a}) & \text{if } a > b^d\end{cases}$$
(กรณีนี้ regularity เป็นจริงอัตโนมัติ: $a(n/b)^d = \frac{a}{b^d}n^d$ และ $\frac{a}{b^d} < 1$)
:::

### วิธีใช้ในห้องสอบ (4 ขั้น)

1. **ตรวจรูป**: เป็น $aT(n/b) + f(n)$ จริงไหม ($a \ge 1$ ค่าคงที่, $b > 1$ ค่าคงที่, $f$ เป็นบวก)
2. **คำนวณ** $p = \log_b a$
3. **เทียบ** $f(n)$ กับ $n^p$: เล็กกว่าแบบ polynomial / เท่ากัน (อาจมี $\log^k$) / ใหญ่กว่าแบบ polynomial
4. **กรณี 3 ตรวจ regularity** (ถ้า $f$ เป็นพหุนามหรือพหุนาม × log ผ่านเสมอ)

### ตัวอย่างใช้ Master theorem

| Recurrence | $a, b$ | $n^{\log_b a}$ | $f(n)$ | กรณี | คำตอบ |
|---|---|---|---|---|---|
| $9T(n/3) + n$ | 9, 3 | $n^2$ | $n = O(n^{2-1})$ | 1 | $\Theta(n^2)$ |
| $T(2n/3) + 1$ | 1, 3/2 | $n^0 = 1$ | $1 = \Theta(1)$ | 2 | $\Theta(\log n)$ |
| $3T(n/4) + n\log n$ | 3, 4 | $n^{0.793}$ | $\Omega(n^{0.793 + 0.2})$ | 3 | $\Theta(n\log n)$ |
| $2T(n/2) + n$ | 2, 2 | $n$ | $\Theta(n)$ | 2 | $\Theta(n\log n)$ |
| $8T(n/2) + n^2$ | 8, 2 | $n^3$ | $O(n^{3-1})$ | 1 | $\Theta(n^3)$ |
| $7T(n/2) + n^2$ | 7, 2 | $n^{2.807}$ | $O(n^{2.807 - 0.8})$ | 1 | $\Theta(n^{\log_2 7})$ |
| $2T(n/4) + \sqrt n$ | 2, 4 | $n^{1/2}$ | $\Theta(n^{1/2})$ | 2 | $\Theta(\sqrt n\log n)$ |
| $T(n/2) + n$ | 1, 2 | $1$ | $\Omega(n^{0+1})$ | 3 | $\Theta(n)$ |
| $4T(n/2) + n^2\log n$ | 4, 2 | $n^2$ | $\Theta(n^2\log n)$ | 2 ขยาย ($k=1$) | $\Theta(n^2\log^2 n)$ |

:::proof ตรวจ regularity ของ $3T(n/4) + n\log n$
$a f(n/b) = 3\cdot\frac n4\log\frac n4 \le \frac34 n\log n = \frac34 f(n)$ เลือก $c = \frac34 < 1$ ผ่าน
:::

### เมื่อไหร่ Master theorem ใช้ไม่ได้

| Recurrence | ทำไมใช้ไม่ได้ | ใช้อะไรแทน / คำตอบ |
|---|---|---|
| $T(n) = T(n-1) + n$ | ลดแบบ **ลบ** ไม่ใช่ **หาร** | แทนค่าซ้ำ: $\Theta(n^2)$ |
| $T(n) = 2T(n/2) + \frac{n}{\log n}$ | $f$ เล็กกว่า $n$ ไม่ถึง polynomial (ช่องว่าง) | recursion tree: $\Theta(n\log\log n)$ |
| $T(n) = 2^n T(n/2) + n^n$ | $a$ ไม่ใช่ค่าคงที่ | ใช้ไม่ได้ |
| $T(n) = 0.5T(n/2) + n$ | $a < 1$ | ใช้ไม่ได้ (ไม่ใช่การแบ่งย่อยที่มีความหมาย) |
| $T(n) = 64T(n/8) - n^2\log n$ | $f$ ติดลบ | ใช้ไม่ได้ |
| $T(n) = T(n/3) + T(2n/3) + n$ | แบ่งไม่เท่ากัน | recursion tree หรือ Akra-Bazzi: $\Theta(n\log n)$ |
| $T(n) = T(\sqrt n) + 1$ | ไม่ใช่ $n/b$ | เปลี่ยนตัวแปร: $\Theta(\log\log n)$ |

:::proof $T(n) = 2T(n/2) + \frac{n}{\log_2 n}$ ด้วย recursion tree ($n = 2^k$)
ชั้น $i$ มี $2^i$ ปัญหาขนาด $n/2^i$ งานรวม $2^i\cdot\frac{n/2^i}{\log_2(n/2^i)} = \frac{n}{k - i}$
$$\sum_{i=0}^{k-1}\frac{n}{k-i} = n\left(\frac1k + \frac1{k-1} + \cdots + \frac11\right) = n H_k = \Theta(n\log k) = \Theta(n\log\log n)$$
:::

## 6.3 เปลี่ยนตัวแปร (change of variables)

ใช้เมื่อเห็น $\sqrt n$ หรือรูปที่ไม่ใช่ $n/b$ **ไอเดีย:** ให้ $m = \log_2 n$ (คือ $n = 2^m$) แล้ว $\sqrt n = 2^{m/2}$ เปลี่ยนรากที่สองให้เป็นการหารสอง

:::ex $T(n) = 2T(\sqrt n) + \log_2 n$
ให้ $m = \log_2 n$ และ $S(m) = T(2^m)$ แล้ว
$$S(m) = T(2^m) = 2T(2^{m/2}) + m = 2S(m/2) + m$$
Master theorem ได้ $S(m) = \Theta(m\log m)$ แปลงกลับ: $T(n) = S(\log_2 n) = \Theta(\log n\cdot\log\log n)$
:::

:::ex $T(n) = T(\sqrt n) + 1$
$S(m) = S(m/2) + 1 = \Theta(\log m)$ ได้ $T(n) = \Theta(\log\log n)$
:::

:::ex $T(n) = \sqrt n\,T(\sqrt n) + n$
หารด้วย $n$ ทั้งสองข้าง ให้ $U(n) = T(n)/n$:
$$\frac{T(n)}{n} = \frac{\sqrt n\,T(\sqrt n)}{n} + 1 = \frac{T(\sqrt n)}{\sqrt n} + 1 \;\Rightarrow\; U(n) = U(\sqrt n) + 1 = \Theta(\log\log n)$$
ดังนั้น $T(n) = \Theta(n\log\log n)$
:::

## 6.4 Recurrence แบบลดด้วยการลบ $T(n) = aT(n-b) + f(n)$

:::thm ("Master theorem สำหรับการลบ")
ให้ $a > 0$, $b > 0$ และ $f(n) = \Theta(n^k)$ โดย $k \ge 0$
- $a < 1$: $T(n) = \Theta(n^k)$
- $a = 1$: $T(n) = \Theta(n^{k+1})$
- $a > 1$: $T(n) = \Theta(n^k a^{n/b})$ (ถ้า $f$ เป็นค่าคงที่ ได้ $\Theta(a^{n/b})$)
:::

| Recurrence | คำตอบ |
|---|---|
| $T(n-1) + 1$ | $\Theta(n)$ |
| $T(n-1) + n$ | $\Theta(n^2)$ |
| $2T(n-1) + 1$ | $\Theta(2^n)$ |
| $3T(n-2) + 1$ | $\Theta(3^{n/2}) = \Theta((\sqrt3)^n)$ |
| $2T(n-1) + n$ | $\Theta(2^n)$ |

:::warn กรณี $a > 1$ กับ $f(n) = n^k$
สูตร $\Theta(n^k a^{n/b})$ เป็นขอบเขตบนที่ปลอดภัย แต่จริง ๆ เมื่อ $a > 1$ คำตอบแน่นคือ $\Theta(a^{n/b})$ เพราะ $\sum_i a^i (n - ib)^k$ ถูกครอบงำด้วยใบ เช่น $T(n) = 2T(n-1) + n$ ได้ $T(n) = \Theta(2^n)$ (ค่าเป๊ะเมื่อ $T(0) = 0$ คือ $2^{n+1} - n - 2$) ถ้าข้อสอบถาม O ตอบ $O(n2^n)$ ได้ แต่ถ้าถาม Θ ตอบ $\Theta(2^n)$
:::

## 6.5 Recurrence เชิงเส้นแบบเอกพันธ์ (characteristic equation)

สำหรับ $T(n) = c_1 T(n-1) + c_2 T(n-2) + \cdots + c_k T(n-k)$ (ไม่มีพจน์อื่น)

1. เขียน **สมการลักษณะเฉพาะ** $r^k = c_1 r^{k-1} + c_2 r^{k-2} + \cdots + c_k$
2. หารากทั้งหมด ถ้ารากไม่ซ้ำ คำตอบทั่วไปคือ $T(n) = \alpha_1 r_1^n + \cdots + \alpha_k r_k^n$
3. หา $\alpha_i$ จากกรณีฐาน ใน Θ คำตอบคือ $\Theta(r_{\max}^n)$ (รากที่มีขนาดมากสุด ซึ่งสัมประสิทธิ์ไม่เป็นศูนย์)

:::ex ฟีโบนัชชี $F(n) = F(n-1) + F(n-2)$
$r^2 = r + 1 \Rightarrow r = \frac{1\pm\sqrt5}{2}$ ได้ $\varphi \approx 1.618$ และ $\psi \approx -0.618$ จาก $F(0)=0, F(1)=1$:
$$F(n) = \frac{\varphi^n - \psi^n}{\sqrt5} \in \Theta(\varphi^n)$$
:::

:::ex $T(n) = 5T(n-1) - 6T(n-2)$, $T(0) = 0$, $T(1) = 1$
$r^2 - 5r + 6 = 0 \Rightarrow r = 2, 3$ ได้ $T(n) = \alpha 2^n + \beta 3^n$ จากฐาน: $\alpha + \beta = 0$, $2\alpha + 3\beta = 1$ ได้ $\beta = 1, \alpha = -1$ ดังนั้น $T(n) = 3^n - 2^n \in \Theta(3^n)$
:::

## 6.6 Akra-Bazzi (สำหรับการแบ่งไม่เท่ากัน)

สำหรับ $T(n) = \sum_{i=1}^{k} a_i T(b_i n) + f(n)$ โดย $0 < b_i < 1$: หา $p$ ที่ทำให้ $\sum a_i b_i^p = 1$ แล้ว
$$T(n) = \Theta\left(n^p\left(1 + \int_1^n \frac{f(u)}{u^{p+1}}\,du\right)\right)$$

ตัวอย่าง $T(n) = T(n/3) + T(2n/3) + n$: $\left(\frac13\right)^p + \left(\frac23\right)^p = 1$ ได้ $p = 1$ แล้ว $\int_1^n \frac{u}{u^2}du = \ln n$ จึงได้ $\Theta(n\log n)$ (ข้อสอบส่วนใหญ่คาดหวังให้ใช้ recursion tree มากกว่า)

## 6.7 แผนผังเลือกวิธี

```diagram
recurrence
 ├─ รูป aT(n/b) + f(n), a ≥ 1, b > 1 ค่าคงที่ ?
 │     └─ ใช่ → Master theorem (ตกช่องว่าง เช่น n/log n → recursion tree)
 ├─ รูป aT(n−b) + f(n) ?            → แทนค่าซ้ำ / สูตรการลบ (6.4)
 ├─ มี √n หรือ n^(1/k) ?             → เปลี่ยนตัวแปร m = log n (6.3)
 ├─ แบ่งไม่เท่ากัน T(αn)+T(βn)+f ?   → recursion tree (หรือ Akra-Bazzi)
 ├─ เชิงเส้นไม่มีพจน์อื่น ?            → สมการลักษณะเฉพาะ (6.5)
 └─ ต้องการพิสูจน์อย่างเป็นทางการ ?    → เดาด้วยวิธีข้างบน แล้วพิสูจน์ด้วย substitution (บทที่ 5)
```

## 6.8 แบบฝึกหัด

:::q 1 Master theorem ชุด A
ใช้ Master theorem (ระบุกรณี) หาคำตอบ
1. $T(n) = 4T(n/2) + n$
2. $T(n) = 4T(n/2) + n^2$
3. $T(n) = 4T(n/2) + n^3$
4. $T(n) = T(n/2) + 1$
:::sol
$n^{\log_2 4} = n^2$ ในข้อ 1–3
1. $f = n = O(n^{2-1})$ กรณี 1: $\Theta(n^2)$
2. $f = \Theta(n^2)$ กรณี 2: $\Theta(n^2\log n)$
3. $f = n^3 = \Omega(n^{2+1})$ และ $4(n/2)^3 = \frac12 n^3$ ผ่าน regularity กรณี 3: $\Theta(n^3)$
4. $n^{\log_2 1} = 1$, $f = \Theta(1)$ กรณี 2: $\Theta(\log n)$
:::

:::q 2 Master theorem ชุด B
1. $T(n) = 3T(n/3) + n/2$
2. $T(n) = 6T(n/3) + n^2\log n$
3. $T(n) = \sqrt2\,T(n/2) + \log n$
4. $T(n) = 16T(n/4) + n!$
5. $T(n) = 3T(n/3) + \sqrt n$
6. $T(n) = 7T(n/3) + n^2$
:::sol
1. $n^{\log_3 3} = n$, $f = n/2 = \Theta(n)$ กรณี 2: $\Theta(n\log n)$
2. $\log_3 6 \approx 1.63$, $f = n^2\log n = \Omega(n^{1.63 + 0.3})$ regularity: $6\cdot\frac{n^2}{9}\log\frac n3 \le \frac23 n^2\log n$ ✓ กรณี 3: $\Theta(n^2\log n)$
3. $\log_2\sqrt2 = \frac12$, $f = \log n = O(n^{1/2 - 0.1})$ กรณี 1: $\Theta(\sqrt n)$
4. $n^{\log_4 16} = n^2$, $f = n!$ ใหญ่กว่า polynomial ใด ๆ regularity: $16\,(n/4)! \le c\, n!$ จริงเมื่อ $n$ ใหญ่ กรณี 3: $\Theta(n!)$
5. $n^{\log_3 3} = n$, $f = \sqrt n = O(n^{1 - 1/2})$ กรณี 1: $\Theta(n)$
6. $\log_3 7 \approx 1.77 < 2$, $f = n^2 = \Omega(n^{1.77 + 0.2})$ regularity $7(n/3)^2 = \frac79 n^2$ ✓ กรณี 3: $\Theta(n^2)$
:::

:::q 2 ใช้ได้หรือไม่
บอกว่า Master theorem (แบบพื้นฐาน 3 กรณี) ใช้ได้หรือไม่ ถ้าไม่ได้ให้บอกเหตุผล
1. $T(n) = 2T(n/2) + n\log n$
2. $T(n) = nT(n/2) + n$
3. $T(n) = 2T(n-1) + 1$
4. $T(n) = 4T(n/2) + \frac{n^2}{\log n}$
:::sol
1. **ไม่ได้** (แบบพื้นฐาน) $f = n\log n$ ใหญ่กว่า $n$ แต่ไม่ถึง polynomial แบบขยาย ($k = 1$) ให้ $\Theta(n\log^2 n)$
2. **ไม่ได้** $a = n$ ไม่ใช่ค่าคงที่
3. **ไม่ได้** ลดแบบลบ คำตอบ $\Theta(2^n)$
4. **ไม่ได้** $f = n^2/\log n$ เล็กกว่า $n^2$ แต่ไม่ถึง polynomial (เป็นกรณี $k = -1$) คำตอบคือ $\Theta(n^2\log\log n)$
:::

:::q 2 recursion tree
ใช้ recursion tree หาคำตอบของ $T(n) = 3T(n/2) + n$ บอกงานในชั้นที่ $i$ จำนวนชั้น และจำนวนใบ
:::sol
ชั้น $i$: $3^i$ โหนด ขนาด $n/2^i$ งานรวม $\left(\frac32\right)^i n$ (เพิ่มขึ้นแบบเรขาคณิต) จำนวนชั้น $\log_2 n + 1$ จำนวนใบ $3^{\log_2 n} = n^{\log_2 3} \approx n^{1.585}$
ผลรวมถูกครอบงำด้วยชั้นล่างสุด:
$$\sum_{i=0}^{\log_2 n}\left(\tfrac32\right)^i n = n\cdot\Theta\left(\left(\tfrac32\right)^{\log_2 n}\right) = n\cdot\Theta\left(\frac{n^{\log_2 3}}{n}\right) = \Theta(n^{\log_2 3})$$
:::

:::q 3 แบ่งไม่เท่ากัน
หา Θ ของ $T(n) = T(n/4) + T(3n/4) + n$ และ $T(n) = T(n/5) + T(7n/10) + n$
:::sol
- $\frac14 + \frac34 = 1$: ทุกชั้นเต็มมีงาน $n$ ความลึกระหว่าง $\log_4 n$ ถึง $\log_{4/3} n$ ได้ $\Theta(n\log n)$
- $\frac15 + \frac7{10} = \frac9{10} < 1$: งานชั้น $i \le \left(\frac9{10}\right)^i n$ รวม $\le 10n$ ได้ $\Theta(n)$ (นี่คือ recurrence ของ median-of-medians ในบทที่ 9)
:::

:::q 2 เปลี่ยนตัวแปร
หา Θ ของ (ก) $T(n) = 2T(\sqrt n) + 1$ (ข) $T(n) = 4T(\sqrt n) + \log^2 n$
:::sol
ให้ $m = \log_2 n$, $S(m) = T(2^m)$
- (ก) $S(m) = 2S(m/2) + 1 = \Theta(m)$ ได้ $T(n) = \Theta(\log n)$
- (ข) $S(m) = 4S(m/2) + m^2$ กรณี 2 ($m^{\log_2 4} = m^2$) ได้ $S(m) = \Theta(m^2\log m)$ ดังนั้น $T(n) = \Theta(\log^2 n\,\log\log n)$
:::

:::q 2 ลดแบบลบ
หา Θ ของ (ก) $T(n) = T(n-1) + n^2$ (ข) $T(n) = 3T(n-1) + 1$ (ค) $T(n) = T(n-3) + \log n$
:::sol
- (ก) $\sum_{i=1}^n i^2 = \Theta(n^3)$
- (ข) $\Theta(3^n)$ (ค่าเป๊ะเมื่อ $T(0) = 0$: $\frac{3^n - 1}{2}$)
- (ค) ประมาณ $\frac n3$ พจน์ แต่ละพจน์ $\le\log n$ และครึ่งหนึ่ง $\ge\log(n/2)$ ได้ $\Theta(n\log n)$
:::

:::q 3 สมการลักษณะเฉพาะ
แก้ $T(n) = T(n-1) + 2T(n-2)$, $T(0) = 2$, $T(1) = 1$ แบบตรงเป๊ะ และบอก Θ
:::sol
$r^2 = r + 2 \Rightarrow (r-2)(r+1) = 0 \Rightarrow r = 2, -1$ ได้ $T(n) = \alpha 2^n + \beta(-1)^n$
ฐาน: $\alpha + \beta = 2$, $2\alpha - \beta = 1$ ได้ $\alpha = 1$, $\beta = 1$ ดังนั้น $T(n) = 2^n + (-1)^n \in \Theta(2^n)$
ตรวจ: $T(2) = T(1) + 2T(0) = 1 + 4 = 5 = 4 + 1$ ✓
:::

:::q 3 เขียน recurrence จากโค้ดแล้วแก้
```cpp
int f(int n) {
    if (n <= 1) return 1;
    int s = 0;
    for (int i = 1; i * i <= n; i++) s += i;   // ~√n รอบ
    return s + f(n / 4) + f(n / 4);
}
```
:::sol
$T(n) = 2T(n/4) + \Theta(\sqrt n)$ ได้ $n^{\log_4 2} = n^{1/2}$ เท่ากับ $f$ กรณี 2: $\Theta(\sqrt n\log n)$
:::

:::q 3 เทียบอัลกอริทึม
อัลกอริทึม A แก้ปัญหาด้วยการแบ่งเป็น 5 ปัญหาย่อยขนาดครึ่งหนึ่ง แล้วรวมใน $\Theta(n)$ อัลกอริทึม B แบ่งเป็น 2 ปัญหาย่อยขนาด $n - 1$ แล้วรวมใน $O(1)$ อัลกอริทึม C แบ่งเป็น 9 ปัญหาย่อยขนาด $n/3$ แล้วรวมใน $\Theta(n^2)$ จงหาเวลาของแต่ละตัวและเลือกตัวที่ดีที่สุด
:::sol
- A: $5T(n/2) + n$ ได้ $\Theta(n^{\log_2 5}) \approx \Theta(n^{2.32})$
- B: $2T(n-1) + 1$ ได้ $\Theta(2^n)$
- C: $9T(n/3) + n^2$ ได้ $\Theta(n^2\log n)$

C ดีที่สุด (เพราะ $n^2\log n = o(n^{2.32})$) (ข้อนี้มาจากแบบฝึกหัดคลาสสิกของ Dasgupta et al.)
:::

:::q 3 กรณี 3 ที่ regularity ล้ม
อธิบายว่าทำไม regularity condition จำเป็น โดยพิจารณาว่าเงื่อนไข $af(n/b) \le cf(n)$ มีความหมายอะไรใน recursion tree
:::sol
งานรวมของชั้นที่ 1 คือ $af(n/b)$ และของชั้น 0 คือ $f(n)$ เงื่อนไขบอกว่างานแต่ละชั้น **ลดลงอย่างน้อยตัวคูณ $c < 1$** ทุกชั้น ผลรวมทุกชั้นจึงเป็นอนุกรมเรขาคณิตลดลงที่ถูกครอบงำด้วยราก $\le \frac{f(n)}{1-c}$ ถ้าไม่มีเงื่อนไขนี้ $f$ ที่แกว่ง (เช่นมีค่าเล็กมากที่ $n$ บางค่าแต่ใหญ่ที่ $n/b$) อาจทำให้ชั้นล่างมีงานมากกว่าราก แล้วคำตอบ $\Theta(f(n))$ ก็ไม่จริง สำหรับ $f$ ที่เป็นพหุนาม ($f = n^d$ กับ $d > \log_b a$) เงื่อนไขเป็นจริงเสมอเพราะ $c = a/b^d < 1$
:::
