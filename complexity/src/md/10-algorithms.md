# บทที่ 10 · อัลกอริทึมกราฟ, DP, greedy และ P / NP

<p class="lead">บทนี้รวบรวมความซับซ้อนของอัลกอริทึมสำคัญนอกเหนือจากการเรียงลำดับ พร้อม <b>ที่มา</b> ของแต่ละตัวเลข แล้วปิดด้วยทฤษฎีความซับซ้อนของปัญหา: pseudo-polynomial, P, NP, NP-complete ซึ่งข้อสอบข้อเขียนมักมีคำถามเชิงแนวคิด</p>

## 10.1 การท่องกราฟ: BFS และ DFS

:::thm
BFS และ DFS ใช้เวลา $\Theta(V + E)$ บน adjacency list และ $\Theta(V^2)$ บน adjacency matrix
:::

:::proof เหตุผล (BFS; DFS เหมือนกัน)
- แต่ละจุดถูกใส่คิว (หรือถูกเรียก DFS) **ไม่เกินครั้งเดียว** เพราะถูกทำเครื่องหมายว่าเยี่ยมแล้ว: งานต่อจุด $O(1)$ รวม $O(V)$
- เมื่อจุด $u$ ถูกดึงออก จะไล่รายการเพื่อนบ้านของ $u$ หนึ่งครั้ง: รวม $\sum_u\deg(u) = 2E$ (หรือ $E$ ในกราฟมีทิศ) ได้ $O(E)$
- บน matrix การไล่เพื่อนบ้านของ $u$ ต้องดูทั้งแถว $\Theta(V)$ รวม $\Theta(V^2)$
:::

:::warn อย่าคูณ
"ลูปนอกไล่ $V$ จุด ลูปในไล่เพื่อนบ้านได้ถึง $V$ จึงเป็น $O(V^2)$" เป็นขอบเขตบนที่ถูกแต่ไม่แน่น ต้อง **รวม** ขนาดของทุก adjacency list ซึ่งเท่ากับ $2E$ ได้ $\Theta(V + E)$ (แนวคิดเดียวกับลูปในบทที่ 4)
:::

อัลกอริทึมที่สร้างบน BFS/DFS และเป็น $\Theta(V + E)$ ทั้งหมด: หา connected components, ตรวจ cycle, ตรวจกราฟสองส่วน (bipartite), topological sort, หา strongly connected components (Kosaraju, Tarjan), หาจุดตัด/สะพาน, shortest path บนกราฟไม่มีน้ำหนัก (BFS) และบน DAG

## 10.2 Shortest paths

| อัลกอริทึม | เงื่อนไข | เวลา |
|---|---|---|
| BFS | ไม่มีน้ำหนัก (หรือน้ำหนักเท่ากัน) | $\Theta(V + E)$ |
| DAG shortest path (topological order + relax) | กราฟไม่มี cycle, น้ำหนักติดลบได้ | $\Theta(V + E)$ |
| Dijkstra + array (หา min แบบไล่) | น้ำหนัก $\ge 0$ | $\Theta(V^2)$ |
| Dijkstra + binary heap | น้ำหนัก $\ge 0$ | $O((V + E)\log V)$ |
| Dijkstra + Fibonacci heap | น้ำหนัก $\ge 0$ | $O(E + V\log V)$ |
| Bellman-Ford | ติดลบได้ ตรวจ negative cycle ได้ | $\Theta(VE)$ |
| Floyd-Warshall (ทุกคู่) | ติดลบได้ ไม่มี negative cycle | $\Theta(V^3)$ |
| Dijkstra ทุกจุดต้นทาง (ทุกคู่) | น้ำหนัก $\ge 0$ | $O(V(V + E)\log V)$ |

:::proof ที่มาของ Dijkstra + binary heap
- extract-min เกิด $V$ ครั้ง ครั้งละ $O(\log V)$: $O(V\log V)$
- relax แต่ละเส้นหนึ่งครั้ง ($E$ ครั้ง) ถ้าระยะลดลงต้อง decrease-key (หรือ push ใหม่) $O(\log V)$: $O(E\log V)$

รวม $O((V + E)\log V)$ ถ้ากราฟเชื่อมต่อ $E \ge V - 1$ จึงเขียนเป็น $O(E\log V)$
(แบบ lazy ที่ push ซ้ำ heap มีได้ถึง $E$ ตัว ได้ $O(E\log E) = O(E\log V)$ เพราะ $\log E \le 2\log V$)
:::

:::tip array หรือ heap
- กราฟ **หนาแน่น** ($E = \Theta(V^2)$): array $\Theta(V^2)$ ดีกว่า heap $O(V^2\log V)$
- กราฟ **เบาบาง** ($E = O(V)$): heap $O(V\log V)$ ดีกว่า array $\Theta(V^2)$
- จุดเท่ากันโดยประมาณเมื่อ $E \approx V^2/\log V$
:::

**Bellman-Ford:** relax ทุกเส้น $V - 1$ รอบ (เส้นทางสั้นสุดที่ไม่มี cycle มีไม่เกิน $V - 1$ เส้น) แต่ละรอบ $\Theta(E)$ รวม $\Theta(VE)$ รอบที่ $V$ ถ้ายังลดได้แสดงว่ามี negative cycle

**Floyd-Warshall:** สามลูปซ้อน $k, i, j$ แต่ละลูป $V$ รอบ ทำงาน $O(1)$ ได้ $\Theta(V^3)$ หน่วยความจำ $\Theta(V^2)$

## 10.3 Minimum spanning tree

| อัลกอริทึม | การ implement | เวลา |
|---|---|---|
| Prim | array (หา min แบบไล่) | $\Theta(V^2)$ |
| Prim | binary heap | $O(E\log V)$ |
| Prim | Fibonacci heap | $O(E + V\log V)$ |
| Kruskal | เรียงเส้น + union-find | $O(E\log E) = O(E\log V)$ |

**ที่มาของ Kruskal:** เรียงเส้น $O(E\log E)$ แล้วทำ find/union $O(E)$ ครั้ง ครั้งละ $O(\alpha(V))$ ส่วนการเรียงครอบงำ ถ้าเส้นเรียงมาแล้ว (หรือใช้ counting sort ได้) เหลือ $O(E\,\alpha(V))$

## 10.4 Dynamic programming

:::thm สูตรเวลาของ DP
$$\text{เวลา} = (\text{จำนวน state}) \times (\text{เวลาคำนวณแต่ละ state จาก state ย่อย})$$
$$\text{หน่วยความจำ} = \text{จำนวน state ที่ต้องเก็บพร้อมกัน}$$
:::

| ปัญหา | State | งานต่อ state | เวลา | หน่วยความจำ |
|---|---|---|---|---|
| Fibonacci (DP) | $n$ | $O(1)$ | $\Theta(n)$ | $\Theta(n)$ หรือ $O(1)$ (เก็บแค่ 2 ค่า) |
| LCS / edit distance ($m, n$) | $mn$ | $O(1)$ | $\Theta(mn)$ | $\Theta(mn)$ หรือ $O(\min(m,n))$ ถ้าต้องการแค่ค่า |
| 0/1 knapsack ($n$ ชิ้น, ความจุ $W$) | $nW$ | $O(1)$ | $\Theta(nW)$ | $\Theta(nW)$ หรือ $\Theta(W)$ |
| Coin change (เหรียญ $k$ แบบ, ยอด $V$) | $V$ | $O(k)$ | $\Theta(kV)$ | $\Theta(V)$ |
| LIS แบบธรรมดา | $n$ | $O(n)$ | $\Theta(n^2)$ | $\Theta(n)$ |
| LIS แบบ patience + binary search | | | $\Theta(n\log n)$ | $\Theta(n)$ |
| Matrix-chain multiplication | $n^2$ (คู่ $i, j$) | $O(n)$ (จุดแบ่ง $k$) | $\Theta(n^3)$ | $\Theta(n^2)$ |
| Floyd-Warshall | $V^2$ ต่อ $k$, $V$ รอบ | $O(1)$ | $\Theta(V^3)$ | $\Theta(V^2)$ |
| TSP (Held-Karp, bitmask) | $2^n\cdot n$ | $O(n)$ | $\Theta(n^2 2^n)$ | $\Theta(n2^n)$ |

:::warn DP ไม่ได้แปลว่าเร็วเสมอ
DP เร็วเพราะ **state ซ้ำกัน** (overlapping subproblems) ถ้าจำนวน state ที่ต่างกันมีมาก (เช่น $2^n$ ใน TSP) DP ก็ยังเป็น exponential แค่ดีกว่า brute force ($n!$)
:::

## 10.5 Greedy และ divide & conquer

| อัลกอริทึม | เวลา | ส่วนที่ครอบงำ |
|---|---|---|
| Activity selection | $\Theta(n\log n)$ | การเรียงตามเวลาจบ (ถ้าเรียงแล้ว $\Theta(n)$) |
| Fractional knapsack | $\Theta(n\log n)$ | การเรียงตามอัตราส่วนมูลค่า/น้ำหนัก |
| Huffman coding ($n$ สัญลักษณ์) | $\Theta(n\log n)$ | $n - 1$ รอบ แต่ละรอบ pop 2 push 1 บน heap |
| Binary search | $\Theta(\log n)$ | $T(n) = T(n/2) + 1$ |
| Fast exponentiation $a^n$ | $\Theta(\log n)$ การคูณ | $T(n) = T(n/2) + 1$ |
| Maximum subarray (D&C) | $\Theta(n\log n)$ | $2T(n/2) + \Theta(n)$ (Kadane ทำได้ $\Theta(n)$) |
| Closest pair of points | $\Theta(n\log n)$ | $2T(n/2) + \Theta(n)$ หลังเรียงล่วงหน้า |
| Karatsuba (คูณเลข $n$ หลัก) | $\Theta(n^{\log_2 3}) \approx n^{1.585}$ | $3T(n/2) + \Theta(n)$ |
| Strassen (คูณเมทริกซ์) | $\Theta(n^{\log_2 7}) \approx n^{2.807}$ | $7T(n/2) + \Theta(n^2)$ |
| คูณเมทริกซ์แบบธรรมดา | $\Theta(n^3)$ | สามลูปซ้อน |

## 10.6 Brute force และ backtracking

| สิ่งที่ไล่ | จำนวน | เวลารวมโดยทั่วไป |
|---|---|---|
| ทุกเซตย่อยของ $n$ ตัว | $2^n$ | $\Theta(2^n)$ ถึง $\Theta(n2^n)$ (ถ้าต้องตรวจ/พิมพ์แต่ละเซต $O(n)$) |
| ทุก permutation ของ $n$ ตัว | $n!$ | $\Theta(n!)$ ถึง $\Theta(n\cdot n!)$ |
| ทุกสตริงยาว $n$ จากอักษร $k$ ตัว | $k^n$ | $\Theta(k^n)$ |
| ทุกเซตย่อยขนาด $r$ | $\binom nr$ | $\Theta(\binom nr\cdot r)$ |
| TSP brute force | $(n-1)!$ ทัวร์ | $\Theta(n!)$ |

:::note ทำไมต้นไม้ permutation มี $\Theta(n!)$ โหนด ไม่ใช่ $n\cdot n!$
ชั้นที่ $k$ ของต้นไม้ (เลือกไปแล้ว $k$ ตัว) มี $\frac{n!}{(n-k)!}$ โหนด ผลรวมทุกชั้น $= n!\sum_{j=0}^{n}\frac1{j!} < e\cdot n!$ จึงเป็น $\Theta(n!)$ โหนด ถ้าทำงาน $O(n)$ ต่อโหนด (เช่นตรวจว่าใช้ตัวไหนไปแล้วด้วยการไล่) ได้ $O(n\cdot n!)$
:::

Backtracking ด้วยการ **pruning** (ตัดกิ่ง) ไม่เปลี่ยน worst case ในทางทฤษฎีบ่อยครั้ง (เช่น N-Queens ยังเป็น exponential) แต่ลดเวลาในทางปฏิบัติได้มาก

## 10.7 Pseudo-polynomial

:::def
อัลกอริทึมเป็น **pseudo-polynomial** ถ้าเวลาเป็นพหุนามใน **ค่าตัวเลข** ของอินพุต แต่ไม่เป็นพหุนามใน **ขนาดอินพุต** (จำนวนบิต)
:::

0/1 knapsack ใช้ $\Theta(nW)$ แต่ $W$ เขียนด้วย $b = \lceil\log_2(W + 1)\rceil$ บิต จึง $W \approx 2^b$ และเวลาคือ $\Theta(n\cdot 2^b)$ ซึ่ง **exponential** ในขนาดอินพุต ถ้า $W$ เพิ่มจาก $10^3$ เป็น $10^{18}$ ขนาดอินพุตเพิ่มขึ้นแค่ประมาณ 50 บิต แต่เวลาเพิ่ม $10^{15}$ เท่า

ตัวอย่างอื่น: subset sum $O(nS)$, coin change $O(kV)$, ตรวจจำนวนเฉพาะด้วยการหาร $O(\sqrt N)$

:::tip เมื่อไหร่ใช้ได้ดี
pseudo-polynomial ใช้ได้ดีเมื่อค่าตัวเลขเล็ก (เช่น $W \le 10^5$) ข้อสอบมักถามว่า "knapsack DP $O(nW)$ เป็น polynomial-time หรือไม่" คำตอบคือ **ไม่** และนี่ไม่ขัดกับการที่ knapsack เป็น NP-complete
:::

## 10.8 P, NP, NP-complete, NP-hard

ส่วนนี้พูดถึง **ปัญหา** ไม่ใช่อัลกอริทึม และนิยามบน **ปัญหาตัดสินใจ** (decision problem: คำตอบใช่/ไม่ใช่) เช่น "มีเส้นทางยาวไม่เกิน $k$ ไหม" แทน "เส้นทางสั้นสุดยาวเท่าไร"

:::def คลาสของปัญหา
- **P:** ปัญหาที่ **แก้** ได้ในเวลาพหุนาม $O(n^k)$
- **NP:** ปัญหาที่ถ้าคำตอบคือ "ใช่" มี **ใบรับรอง (certificate)** ที่ **ตรวจสอบ** ได้ในเวลาพหุนาม (NP ย่อมาจาก **N**ondeterministic **P**olynomial ไม่ใช่ "Non-Polynomial")
- **NP-hard:** ปัญหา $X$ ที่ทุกปัญหาใน NP **ลดรูป (reduce)** มาเป็น $X$ ได้ในเวลาพหุนาม ("ยากอย่างน้อยเท่ากับทุกปัญหาใน NP")
- **NP-complete:** ปัญหาที่อยู่ใน NP **และ** เป็น NP-hard
:::

```diagram
 (picture assumes P ≠ NP)
 ┌───────────────────────────── NP-hard ──────────────────┐
 │                                                         │
 │  ┌───────────────── NP ─────────────────┐              │
 │  │                                       │  halting     │
 │  │  ┌───── P ──────┐  ┌── NP-complete ──┤  problem,    │
 │  │  │ sorting, MST │  │ SAT, 3-SAT,     │  TSP (find   │
 │  │  │ shortest path│  │ CLIQUE,         │  the minimum │
 │  │  │ 2-SAT        │  │ Hamiltonian cyc.│  tour)       │
 │  │  └──────────────┘  └─────────────────┤              │
 │  └───────────────────────────────────────┘              │
 └─────────────────────────────────────────────────────────┘
```
ภาพนี้สมมติว่า $P \ne NP$ (ถ้า $P = NP$ P, NP และ NP-complete จะเป็นเซตเดียวกัน ยกเว้นปัญหาไร้สาระสองปัญหาที่ตอบ "ใช่" หรือ "ไม่ใช่" ตลอด)

**ข้อเท็จจริงที่ต้องรู้**

- $P \subseteq NP$ (ถ้าแก้ได้ในเวลาพหุนาม ก็ตรวจได้ด้วยการแก้ใหม่) แต่ **ยังไม่มีใครรู้** ว่า $P = NP$ หรือไม่
- ถ้าพบอัลกอริทึมเวลาพหุนามสำหรับปัญหา NP-complete **ใดปัญหาหนึ่ง** จะได้ $P = NP$
- **การลดรูป** $A \le_p B$ (A ลดรูปเป็น B ได้ในเวลาพหุนาม) หมายความว่า B ยากอย่างน้อยเท่า A **วิธีพิสูจน์ว่า $X$ เป็น NP-complete:** (1) แสดงว่า $X \in NP$ (2) ลดรูปปัญหา NP-complete ที่รู้อยู่แล้วมาเป็น $X$ (**ทิศทางสำคัญ**: จากปัญหาที่รู้ว่ายาก **ไปหา** $X$)
- SAT เป็นปัญหา NP-complete แรก (ทฤษฎีบท Cook-Levin)

| ง่าย (อยู่ใน P) | คู่ที่คล้ายกันแต่ยาก (NP-complete / NP-hard) |
|---|---|
| Shortest path | Longest simple path |
| Euler circuit (ใช้ทุก **เส้น** ครั้งเดียว) | Hamiltonian cycle (ผ่านทุก **จุด** ครั้งเดียว) |
| MST | Steiner tree, TSP |
| 2-SAT | 3-SAT |
| 2-coloring (bipartite) | 3-coloring |
| Fractional knapsack | 0/1 knapsack |
| Matching | 3-dimensional matching |

:::warn ความเข้าใจผิดที่พบบ่อย
1. "NP = ปัญหาที่ไม่มีอัลกอริทึมเวลาพหุนาม" **ผิด** NP คือตรวจได้ในเวลาพหุนาม และ P อยู่ใน NP
2. "NP-hard ทุกปัญหาอยู่ใน NP" **ผิด** เช่น halting problem เป็น NP-hard แต่ไม่อยู่ใน NP (แก้ไม่ได้เลย)
3. "ลดรูป X ไปเป็นปัญหา NP-complete แสดงว่า X ยาก" **ผิดทิศ** นั่นแสดงแค่ว่า X ไม่ยากกว่าปัญหานั้น
4. "knapsack มี DP $O(nW)$ จึงอยู่ใน P" **ผิด** เพราะเป็น pseudo-polynomial (10.7)
:::

## 10.9 แบบฝึกหัด

:::q 1 BFS บนกราฟสองแบบ
BFS บนกราฟ $V$ จุดที่เป็น complete graph (ทุกคู่มีเส้น) ใช้เวลาเท่าไรบน adjacency list และบน adjacency matrix
:::sol
complete graph มี $E = \frac{V(V-1)}{2} = \Theta(V^2)$ ดังนั้น list ใช้ $\Theta(V + E) = \Theta(V^2)$ และ matrix ก็ $\Theta(V^2)$ เท่ากัน (สำหรับกราฟหนาแน่น list ไม่ได้เปรียบ)
:::

:::q 2 เลือก Dijkstra
กราฟมี $V = 10^4$ จุด เส้นมี $E = 5\times10^7$ เส้น (หนาแน่น) Dijkstra แบบ array หรือแบบ binary heap เร็วกว่า ประมาณจำนวนขั้นตอน
:::sol
- array: $V^2 = 10^8$
- heap: $(V + E)\log_2 V \approx 5\times10^7\times 13.3 \approx 6.6\times10^8$

แบบ array เร็วกว่าประมาณ 6 เท่า (เพราะกราฟหนาแน่น $E \approx V^2/2$)
:::

:::q 2 Bellman-Ford บนกราฟหนาแน่น
Bellman-Ford บนกราฟที่ $E = \Theta(V^2)$ ใช้เวลาเท่าไร ถ้าต้องการระยะทางสั้นสุดทุกคู่ด้วยการรัน Bellman-Ford จากทุกจุด เทียบกับ Floyd-Warshall
:::sol
หนึ่งครั้ง $\Theta(VE) = \Theta(V^3)$ รันทุกจุด $\Theta(V^4)$ ช้ากว่า Floyd-Warshall $\Theta(V^3)$
:::

:::q 2 Kruskal
ทำไม Kruskal เขียนได้ทั้ง $O(E\log E)$ และ $O(E\log V)$
:::sol
กราฟธรรมดามี $E \le V^2$ จึง $\log E \le 2\log V$ ได้ $O(E\log E) = O(E\log V)$ (ต่างกันแค่ค่าคงที่ 2)
:::

:::q 2 เวลาของ DP
ปัญหาหนึ่งมี state $dp[i][j]$ สำหรับ $0 \le i \le n$, $0 \le j \le m$ และแต่ละ state คำนวณจาก $dp[i-1][k]$ ทุก $k \le j$ จงหาเวลา และเสนอวิธีลดเวลา
:::sol
state $(n+1)(m+1)$ ตัว แต่ละตัวใช้ $O(m)$ (ไล่ $k$) รวม $O(nm^2)$ ถ้าการรวมคือผลรวมหรือค่าสูงสุดของ $dp[i-1][0..j]$ ให้เก็บ **prefix sum / prefix max** ของแถว $i - 1$ ไว้ จะเหลือ $O(1)$ ต่อ state รวม $\Theta(nm)$
:::

:::q 2 pseudo-polynomial
Subset sum: มีจำนวนเต็มบวก $n$ ตัว และเป้าหมาย $S$ DP ใช้ $O(nS)$ ถ้า $n = 100$ และ $S = 2^{60}$ ใช้ได้ไหม อธิบายด้วยคำว่า pseudo-polynomial
:::sol
ไม่ได้ $nS = 100\times2^{60} \approx 1.2\times10^{20}$ ขั้นตอน เวลาเป็นพหุนามใน **ค่า** $S$ แต่ขนาดอินพุตของ $S$ คือ 60 บิต เวลา $O(n\cdot2^{60})$ จึง exponential ในจำนวนบิต (pseudo-polynomial) ใช้ได้เฉพาะเมื่อ $S$ เล็ก
:::

:::q 1 จริงหรือเท็จ: P / NP
1. ทุกปัญหาใน P อยู่ใน NP
2. ถ้า $X$ เป็น NP-complete และ $X \in P$ แล้ว $P = NP$
3. ปัญหา NP-hard ทุกปัญหาอยู่ใน NP
4. การหาเส้นทางสั้นสุดเป็น NP-complete
5. NP ย่อมาจาก Non-Polynomial
:::sol
1. **จริง** ตรวจได้โดยการแก้ใหม่ในเวลาพหุนาม (ไม่ต้องใช้ใบรับรอง)
2. **จริง** ทุกปัญหาใน NP ลดรูปมาเป็น $X$ ได้ในเวลาพหุนาม แล้วแก้ $X$ ในเวลาพหุนาม
3. **เท็จ** เช่น halting problem เป็น NP-hard แต่ไม่อยู่ใน NP
4. **เท็จ** อยู่ใน P (Dijkstra, Bellman-Ford) แต่ longest simple path เป็น NP-hard
5. **เท็จ** Nondeterministic Polynomial
:::

:::q 3 ทิศทางของการลดรูป
นักศึกษาต้องการพิสูจน์ว่าปัญหา $X$ เป็น NP-complete จึงแสดงว่า $X \in NP$ และแสดงการลดรูป $X \le_p \text{3-SAT}$ พิสูจน์นี้ถูกต้องไหม
:::sol
**ไม่ถูก** การลดรูป $X \le_p$ 3-SAT แสดงแค่ว่า $X$ **ไม่ยากกว่า** 3-SAT (ซึ่งจริงสำหรับทุกปัญหาใน NP อยู่แล้ว) ต้องลดรูป **จาก** ปัญหา NP-complete ที่รู้แล้ว **มาเป็น** $X$: 3-SAT $\le_p X$ เพื่อแสดงว่า $X$ ยากอย่างน้อยเท่า 3-SAT
:::

:::q 3 ใบรับรองสำหรับ NP
จงแสดงว่าปัญหา Hamiltonian cycle (กราฟมี cycle ที่ผ่านทุกจุดครั้งเดียวหรือไม่) อยู่ใน NP: ใบรับรองคืออะไร และตรวจในเวลาเท่าไร
:::sol
ใบรับรองคือลำดับของจุด $v_1, v_2, \dots, v_V$ การตรวจ: (1) ทุกจุดปรากฏครั้งเดียว: $O(V)$ ด้วย array ทำเครื่องหมาย (2) มีเส้น $(v_i, v_{i+1})$ ทุก $i$ และ $(v_V, v_1)$: $O(V)$ บน matrix หรือ $O(V + E)$ บน list รวมเป็นพหุนาม จึงอยู่ใน NP
:::

:::q 2 จำนวนโหนดของ backtracking
โปรแกรมสร้างทุกเซตย่อยของ $\{1, \dots, n\}$ ด้วยการเรียกซ้ำ "เลือก/ไม่เลือก" ตัวที่ $i$ แล้วพิมพ์เซตที่ได้ (พิมพ์ใช้ $O(n)$) เวลาทั้งหมดเท่าไร
:::sol
ต้นไม้การเรียกเป็นต้นไม้ไบนารีเต็มความสูง $n$ มี $2^{n+1} - 1$ โหนด (งาน $O(1)$ ต่อโหนด) ใบ $2^n$ ใบแต่ละใบพิมพ์ $O(n)$ รวม $\Theta(n\,2^n)$
:::

:::q 3 วิเคราะห์ Huffman
ทำไม Huffman coding กับ $n$ สัญลักษณ์ใช้ $\Theta(n\log n)$ ถ้าความถี่เรียงมาแล้ว ทำได้เร็วกว่านี้ไหม
:::sol
ใช้ min-heap: build $O(n)$ แล้ว $n - 1$ รอบ แต่ละรอบ pop 2 ครั้ง push 1 ครั้ง ครั้งละ $O(\log n)$ รวม $\Theta(n\log n)$
ถ้าความถี่เรียงแล้ว ใช้ **สองคิว** (คิวใบที่เรียงแล้ว และคิวโหนดใหม่ซึ่งจะถูกสร้างด้วยน้ำหนักไม่ลดลงเอง) แต่ละรอบหยิบค่าน้อยสุดจากหัวคิวทั้งสอง $O(1)$ รวม $\Theta(n)$
:::
