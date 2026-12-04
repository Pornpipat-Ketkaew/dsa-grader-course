# ★ สรุปก่อนสอบ: Time Complexity

<p class="lead">หน้าเดียวจบสำหรับทบทวนนาทีสุดท้าย เนื้อหาเต็มและบทพิสูจน์อยู่ในบทที่อ้างอิงในวงเล็บ (กด Ctrl+P เพื่อพิมพ์ได้)</p>

## 1. นิยามที่ต้องเขียนได้ [บท 02](02-notation.html)

| | นิยาม | อ่านว่า | เทียบ |
|---|---|---|---|
| $f \in O(g)$ | $\exists c > 0, n_0: 0 \le f(n) \le c\,g(n)\ \forall n \ge n_0$ | โตไม่เร็วกว่า | $\le$ |
| $f \in \Omega(g)$ | $\exists c > 0, n_0: 0 \le c\,g(n) \le f(n)\ \forall n \ge n_0$ | โตไม่ช้ากว่า | $\ge$ |
| $f \in \Theta(g)$ | $\exists c_1, c_2 > 0, n_0: c_1 g(n) \le f(n) \le c_2 g(n)$ | โตเท่ากัน | $=$ |
| $f \in o(g)$ | $\forall c > 0\ \exists n_0: f(n) < c\,g(n)$ | ช้ากว่าแท้ | $<$ |
| $f \in \omega(g)$ | $\forall c > 0\ \exists n_0: f(n) > c\,g(n)$ | เร็วกว่าแท้ | $>$ |

**ลิมิต** $L = \lim f/g$: $L = 0 \Rightarrow o$ · $0 < L < \infty \Rightarrow \Theta$ · $L = \infty \Rightarrow \omega$ (ลิมิตไม่มีค่า ≠ สรุปไม่ได้ ให้กลับไปใช้นิยาม)

**พิสูจน์ O:** ทิ้งพจน์ลบ แล้วดันทุกพจน์บวกขึ้นเป็น $g$ เช่น $3n^2 + 10n + 5 \le 18n^2$ ($n \ge 1$) · **พิสูจน์ไม่เป็น O:** สมมติว่ามี $c$ จัดรูปจนได้ $n \le c$ ขัดแย้ง · **Θ** = O + Ω

## 2. ลำดับการเติบโต [บท 02](02-notation.html)

$$1 \prec \log\log n \prec \log n \prec \log^k n \prec n^{\varepsilon} \prec \sqrt n \prec n \prec n\log n \prec n^2 \prec n^3 \prec n^{\log n} \prec 2^n \prec 3^n \prec n! \prec n^n$$

- **log แพ้พหุนาม, พหุนามแพ้ exponential, exponential แพ้ factorial**
- ฐานของ log ไม่สำคัญ · ฐานของ exponential สำคัญ ($2^n \in o(3^n)$) · $2^{n+1} = \Theta(2^n)$ แต่ $2^{2n} \ne O(2^n)$
- $\log(n!) = \Theta(n\log n)$ · $a^{\log_b n} = n^{\log_b a}$ · $(\log n)^{\log n} = n^{\log\log n}$ · $n^{1/\log n} = 2$

## 3. ผลรวม [บท 03](03-math.html)

| ผลรวม | ค่า | Θ |
|---|---|---|
| $\sum_{i=1}^n i$ | $\frac{n(n+1)}{2}$ | $n^2$ |
| $\sum_{i=1}^n i^2$ | $\frac{n(n+1)(2n+1)}{6}$ | $n^3$ |
| $\sum_{i=1}^n i^k$ | | $n^{k+1}$ |
| $\sum_{i=0}^n r^i$ | $\frac{r^{n+1} - 1}{r - 1}$ | $r < 1$: $1$ · $r > 1$: $r^n$ |
| $\sum_{i=1}^n \frac1i$ | $\ln n + O(1)$ | $\log n$ |
| $\sum_{i=1}^n \log i$ | $\log n!$ | $n\log n$ |
| $\sum_{i=1}^n \log\frac ni$ | | $n$ |
| $\sum_{i \ge 0} \frac{i}{2^i}$ | $2$ | $1$ |

**อนุกรมเรขาคณิต = พจน์ใหญ่สุด:** ลดลง → พจน์แรก · เพิ่มขึ้น → พจน์สุดท้าย · เท่ากัน → จำนวนพจน์ × ขนาด

## 4. รูปแบบลูป [บท 04](04-loops.html)

| ลูป | Θ |
|---|---|
| `i++` ถึง $n$ | $n$ |
| `i *= 2` หรือ `i /= 2` | $\log n$ |
| `i * i <= n` | $\sqrt n$ |
| `i = i * i` | $\log\log n$ |
| ซ้อนสองชั้นอิสระ ($n \times n$) | $n^2$ |
| ซ้อน $j < i$ | $n^2/2 = \Theta(n^2)$ |
| ลูปนอก `i /= 2`, ลูปใน `j < i` | $n + n/2 + \cdots = \Theta(n)$ ⚠️ |
| ลูปนอก `i *= 2`, ลูปใน `j < i` | $\Theta(n)$ ⚠️ |
| ลูปนอก `i /= 2`, ลูปใน `j < n` | $n\log n$ |
| `j += i` (ทุกพหุคูณ) | $nH_n = \Theta(n\log n)$ |
| `j` ไม่ถูกรีเซ็ต (two pointers) | $\Theta(n)$ รวม ⚠️ |
| `s += i` จน `s >= n` | $\sqrt n$ |

**ขั้นตอน:** เขียนค่าตัวแปรลูป → งานต่อรอบ → $\sum$ → หาผลรวม → ตรวจด้วย $n$ เล็ก

## 5. Recurrence [บท 05](05-recurrences.html) · [บท 06](06-master.html)

**Master theorem** $T(n) = aT(n/b) + f(n)$ เทียบ $f$ กับ $n^{\log_b a}$:

| กรณี | เงื่อนไข | คำตอบ |
|---|---|---|
| 1 ใบชนะ | $f = O(n^{\log_b a - \varepsilon})$ | $\Theta(n^{\log_b a})$ |
| 2 เสมอ | $f = \Theta(n^{\log_b a}\log^k n)$, $k \ge 0$ | $\Theta(n^{\log_b a}\log^{k+1} n)$ |
| 3 รากชนะ | $f = \Omega(n^{\log_b a + \varepsilon})$ + regularity $af(n/b) \le cf(n)$, $c < 1$ | $\Theta(f(n))$ |

**ฉบับง่าย** $f = n^d$: $a < b^d \to n^d$ · $a = b^d \to n^d\log n$ · $a > b^d \to n^{\log_b a}$

**ใช้ไม่ได้เมื่อ:** $T(n-1)$ (ลบ) · $a$ ไม่คงที่ · $a < 1$ · $f$ ติดลบ · ตกช่องว่าง เช่น $2T(n/2) + n/\log n = \Theta(n\log\log n)$ · แบ่งไม่เท่ากัน

| ต้องจำ | คำตอบ |
|---|---|
| $T(n-1) + 1$ / $T(n-1) + n$ | $n$ / $n^2$ |
| $T(n/2) + 1$ / $T(n/2) + n$ | $\log n$ / $n$ |
| $2T(n/2) + 1$ / $2T(n/2) + n$ / $2T(n/2) + n\log n$ | $n$ / $n\log n$ / $n\log^2 n$ |
| $2T(n-1) + 1$ / $T(n-1) + T(n-2)$ | $2^n$ / $\varphi^n \approx 1.618^n$ |
| $T(\sqrt n) + 1$ / $2T(\sqrt n) + \log n$ | $\log\log n$ / $\log n\log\log n$ (ให้ $m = \log n$) |
| $T(\alpha n) + T(\beta n) + n$ | $\alpha + \beta < 1$: $n$ · $= 1$: $n\log n$ |
| $3T(n/2) + n$ / $7T(n/2) + n^2$ | $n^{1.585}$ (Karatsuba) / $n^{2.807}$ (Strassen) |

**Substitution:** เดา → induction ด้วย **$c$ ตัวเดิม** · ถ้าเกินมาค่าคงที่ ให้ **ลบพจน์อันดับต่ำ** ($cn - d$) · ห้ามสรุป "$= O(n)$" กลางทาง

## 6. Amortized [บท 07](07-amortized.html)

- **ไม่ใช้ความน่าจะเป็น** · รับประกันผลรวมของลำดับคำสั่งใด ๆ
- **Aggregate:** รวมทั้งลำดับหาร $n$ · **Accounting:** จ่ายเกินเก็บเครดิต เครดิตต้อง $\ge 0$ · **Potential:** $\hat c = c + \Delta\Phi$, $\Phi_0 = 0$, $\Phi \ge 0$
- Dynamic array ×2: $\hat c = 3$ ($\Phi = 2\,\text{num} - \text{size}$) · Counter: $\hat c = 2$ ($\Phi$ = จำนวนบิต 1) · Multipop: $\hat c = 2$ ($\Phi$ = ขนาด)
- ขยาย $+k$ → $\Theta(n)$ ต่อคำสั่ง · หดที่ 1/4 ไม่ใช่ 1/2 (thrashing)

## 7. โครงสร้างข้อมูล [บท 08](08-data-structures.html)

| | ค้นหา | แทรก | ลบ | min |
|---|---|---|---|---|
| Array เรียง | $\log n$ | $n$ | $n$ | $1$ |
| Linked list | $n$ | $1$ (หัว) | $1$ (มี pointer, doubly) | $n$ |
| Binary heap | $n$ | $\log n$ | $\log n$ (top) | $1$ |
| BST ธรรมดา | $h$ (ถึง $n$) | $h$ | $h$ | $h$ |
| AVL / RB tree | $\log n$ | $\log n$ | $\log n$ | $\log n$ |
| Hash table | $1$ คาดหวัง ($n$ worst) | $1$ | $1$ | $n$ |

- **build-heap $= \Theta(n)$** ($\sum_h \frac{n}{2^{h+1}}h = O(n)$) · push ทีละตัว $= \Theta(n\log n)$
- **AVL:** $N(h) = N(h-1) + N(h-2) + 1$ → $h < 1.44\log_2 n$ · RB: $h \le 2\log_2(n+1)$
- **Chaining:** $\Theta(1 + \alpha)$ · **Union-find:** rank + compression $O(\alpha(n))$; rank อย่างเดียว $O(\log n)$
- **กราฟ:** matrix $V^2$ พื้นที่, ตรวจเส้น $O(1)$ · list $V + E$ พื้นที่, $\sum\deg = 2E$

## 8. Sorting และขอบเขตล่าง [บท 09](09-sorting.html)

| | Best | Avg | Worst | Space | Stable |
|---|---|---|---|---|---|
| Insertion | $n$ | $n^2$ | $n^2$ | $1$ | ✓ |
| Selection | $n^2$ | $n^2$ | $n^2$ | $1$ | ✗ |
| Bubble (ธง) | $n$ | $n^2$ | $n^2$ | $1$ | ✓ |
| Merge | $n\log n$ | $n\log n$ | $n\log n$ | $n$ | ✓ |
| Quick | $n\log n$ | $n\log n$ | $n^2$ | $\log n$ | ✗ |
| Heap | $n\log n$ | $n\log n$ | $n\log n$ | $1$ | ✗ |
| Counting | $n + k$ | | $n + k$ | $n + k$ | ✓ |
| Radix | $d(n + k)$ | | $d(n + k)$ | $n + k$ | ✓ |

- **Comparison sort $\Omega(n\log n)$:** decision tree มี $\ge n!$ ใบ → สูง $\ge\log_2 n! = \Omega(n\log n)$
- ค้นหาแบบเปรียบเทียบ $\Omega(\log n)$ · หา max $n - 1$ · max+min $\lceil 3n/2\rceil - 2$
- Quicksort: $\Pr[z_i \text{ เทียบ } z_j] = \frac{2}{j - i + 1}$ → $\approx 1.39\,n\log_2 n$ · Insertion $= \Theta(n + \text{inversions})$, เฉลี่ย $\frac{n(n-1)}{4}$ inversions
- Selection: quickselect คาดหวัง $n$ · median of medians $T(n/5) + T(7n/10) + n = \Theta(n)$

## 9. กราฟ, DP, P/NP [บท 10](10-algorithms.html)

| อัลกอริทึม | เวลา |
|---|---|
| BFS / DFS / topo sort / SCC | $V + E$ (list) · $V^2$ (matrix) |
| Dijkstra | array $V^2$ · heap $(V + E)\log V$ · Fib heap $E + V\log V$ |
| Bellman-Ford / Floyd-Warshall | $VE$ / $V^3$ |
| Prim / Kruskal | heap $E\log V$, array $V^2$ / $E\log E = E\log V$ |
| DP | (จำนวน state) × (งานต่อ state) |
| LCS / knapsack / matrix chain / TSP bitmask | $mn$ / $nW$ / $n^3$ / $n^2 2^n$ |
| ทุกเซตย่อย / ทุก permutation | $2^n$ / $n!$ |

- **Pseudo-polynomial:** $O(nW)$ เป็นพหุนามใน **ค่า** $W$ แต่ exponential ใน **จำนวนบิต** → knapsack DP **ไม่ใช่** polynomial-time
- **P** แก้ได้ในเวลาพหุนาม · **NP** ตรวจใบรับรองได้ในเวลาพหุนาม (ไม่ใช่ Non-Polynomial) · $P \subseteq NP$
- **NP-complete** = ใน NP + NP-hard · พิสูจน์: แสดง $X \in NP$ แล้ว **ลดรูปปัญหาที่ยากอยู่แล้วมาเป็น $X$** (known $\le_p X$)
- คู่ง่าย/ยาก: shortest/longest path · Euler/Hamiltonian · 2-SAT/3-SAT · MST/TSP · fractional/0-1 knapsack

## 10. กับดัก 12 ข้อที่เสียคะแนนบ่อยที่สุด

1. O ไม่ใช่ worst case, Θ ไม่ใช่ average case — เป็นแค่ขอบเขตของฟังก์ชัน
2. ตอบ $O(n\log n)$ ทั้งที่คำถามขอ Θ และจริงคือ $\Theta(n)$ (ลูป `i /= 2` กับ `j < i`)
3. คูณจำนวนรอบนอกกับจำนวนรอบในที่ **แย่สุด** แทนการ **รวมจริง** (two pointers, BFS)
4. `f(n/2) + f(n/2)` คือ 2 การเรียก, `2 * f(n/2)` คือ 1 การเรียก
5. binary search คือ $T(n/2)$ ไม่ใช่ $2T(n/2)$
6. Master theorem กับ $n\log n$ เทียบ $n$: ไม่ใช่กรณี 3 (ไม่ถึง polynomial) → $n\log^2 n$
7. Master theorem ใช้กับ $T(n-1)$ ไม่ได้
8. Substitution: ได้ $(c+1)n$ แล้วเขียน "$= O(n)$" ผิด
9. build-heap $= \Theta(n)$ ไม่ใช่ $n\log n$
10. hash table $O(1)$ เป็นค่า **คาดหวัง** worst case $\Theta(n)$
11. $2^{n/2} \ne \Theta(2^n)$ และ $\log(n^2) = \Theta(\log n)$ แต่ $(\log n)^2 \ne \Theta(\log n)$
12. ขนาดอินพุตของตัวเลข $N$ คือ $\log N$ บิต → $O(N)$ หรือ $O(\sqrt N)$ เป็น exponential
