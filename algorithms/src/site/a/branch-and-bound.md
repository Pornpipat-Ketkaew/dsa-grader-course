complexity: exponential in the worst case; pruning decides how much of the tree is actually visited
==== en
## How it works

The recursion is the same as in [Backtracking I](alg-backtracking-generate.html): choose, explore, un-choose. The difference is the **goal**. Instead of printing every leaf, these problems want **the best** leaf (fewest colours, most hits, fewest students) or **whether some leaf exists** (a path of weight w). That makes a powerful cut possible:

```diagram
                         root                       best so far = 3
                 /                  \
           used 1                  used 1
          /      \                    \
      used 2    used 2   <- bound: "used 2, need at least 1 more" = 3 >= best
       ...        ✂                    cut this whole subtree without visiting it
```

At every node ask a **cheap question**: "even in the luckiest case, can this branch still beat the best answer found so far?" If not, return immediately. The whole subtree below is skipped.

Three tools make the cuts happen early:

| tool | what it does | example |
|---|---|---|
| **bound** | optimistic estimate of the best this branch can still reach | hits + towers left ≤ best hits → cut |
| **good order** | try the promising choice first, so a good "best" is found early and later bounds cut more | heaviest edges first, most constrained vertex first |
| **symmetry** | never explore two branches that are the same up to renaming | open only **one** new colour |

## Why it is correct

:::proof Pruning never loses the answer
The bound is **optimistic**: it is never worse than what the branch can really reach. So if even the optimistic value cannot beat the best answer found, no leaf below can, and cutting loses nothing. Every branch that is not cut is explored exactly as in plain backtracking, so the best leaf is still found. Symmetry cuts skip only branches that are copies (after renaming) of a branch that is explored.
:::

## The pattern

```cpp
// ① the partial solution and the best complete answer found so far
int best;                               // start worse than any real answer
void search(int position, int value) {
    // ② bound: even the luckiest finish cannot beat best -> cut
    if (value + optimisticRest(position) <= best) return;
    // ③ a complete answer: it is better than best (the bound let it through)
    if (position == n) { best = value; return; }
    // ④ every choice, promising ones first: choose, explore, un-choose
    for (int choice : choicesInGoodOrder(position)) {
        apply(choice);
        search(position + 1, value + gain(choice));
        undo(choice);
    }
}
```

## The map

| step | problem | ① what is built | ② the cut | ④ choices | extra trick |
|---|---|---|---|---|---|
| 1 | da66_f1_map_walk | a path of commands on the grid | outside, blocked or already on the path | A, B, C (right, down, up) | none: print every path |
| 2 | a64_q4_path_sum | a simple path in the graph | no open target in `[weight, weight + remainingGain]` | every neighbour not on the path | heaviest edges first; answer 8 queries at once |
| 3 | a66_q1a_day_cover | a set of invited students | already as many students as the best | invite, then skip | stop as soon as every day is covered; bitset OR |
| 4 | a65_q1_tower_defense | a target for every tower | hits + towers left ≤ best | every monster in range with power left, or no hit | |
| 5 | ex07e3_coloring | a colour for every vertex | colours used ≥ best | existing colours, then **one** new colour | most constrained vertex first (DSATUR) |

## Problem by problem

{{prob:da66_f1_map_walk}}

**Search with rule pruning.** Every path from (1, 1) to (R, C) must be printed, so there is no "best" yet; the cuts are the rules: stay inside the map, avoid blocked cells and never step on a cell already on the path. The moves are tried in the order A, B, C, so the paths come out in alphabetical order.

- ① `visited[][]` (cells on the current path) and `commands`
- ② skip a move that leaves the map, hits a blocked cell or revisits the path
- ③ reaching (R, C): print the commands
- ④ mark the cell and push the letter, recurse, pop and unmark

{{map:da66_f1_map_walk 1=5-13 2=25-26 3=17-20 4=21-24,27-32}}

{{prob:a64_q4_path_sum}}

**New: an optimistic bound.** The path weight only grows, and it can grow by at most `remainingGain`, the sum of the heaviest edge of every node **not** on the path. If no open query lies in `[pathWeight, pathWeight + remainingGain]`, the branch is useless. All 8 queries share one search, and it stops completely once all are answered.

- ① `onPath[]`, `pathWeight`, `remainingGain`, `found[8]`
- ② `openQueryIn(pathWeight, pathWeight + remainingGain)`
- ③ every node reached answers the queries equal to its path weight
- ④ every neighbour not on the path, heaviest edge first (sorted once)

{{map:a64_q4_path_sum 1=6-14 2=16-22,26 3=27-32 4=33-42,61-67}}

{{prob:a66_q1a_day_cover}}

**New: minimise, with the classic bound.** Each student is invited or skipped. A branch that already invites as many students as the best answer cannot improve it. A branch whose days are already all covered is finished: inviting more never helps. The days of a student are a bitset, so "add these days" is one OR.

- ① `invited`, `covered`, and `bestCount` starting at "worse than anything"
- ② `invited >= bestCount`: cut
- ③ every day covered: a new best
- ④ invite (OR the bitset), then skip

{{map:a66_q1a_day_cover 1=5-9,38 2=14 3=15-16 4=17-18}}

{{prob:a65_q1_tower_defense}}

**New: maximise.** Each useful hit lowers the total power by exactly 1, so the answer is total power minus the most useful hits. Every remaining tower can add at most one hit, so `hits + towers left` is the optimistic value. The last choice of each tower is "no useful hit".

- ① `power[]` (changed and restored), `bestHits`
- ② `hits + (towerCount − tower) <= bestHits`: cut
- ③ all towers decided: a new best
- ④ every monster in range with power left, then the "no hit" option

{{map:a65_q1_tower_defense 1=6-8 2=13-14 3=15 4=16-25}}

{{prob:ex07e3_coloring}}

**New: symmetry and the choice of what to decide next.** Colours are interchangeable, so trying two different **new** colours is the same branch twice: open only one. The next vertex to colour is the one that already sees the most different colours (the most constrained), so contradictions show up near the root. With the bound "colours used ≥ best", 50 vertices finish quickly.

- ① `color[]`, `neighborsWithColor`, `distinctNeighborColors`, `bestColors`
- ② `colorsUsed >= bestColors`: cut
- ③ every vertex coloured: a new best
- ④ pick the most constrained vertex; try each existing colour no neighbour has, then one new colour (`paint` / `erase` are choose / un-choose)

{{map:ex07e3_coloring 1=4-10,69 2=31 3=32 4=12-27,33-52}}

## Traps

:::warn Mistakes that cost points
- **A bound that is not optimistic.** If the estimate can be worse than the truth, a branch holding the real answer gets cut and the answer is wrong. Always over-estimate what a branch can still gain.
- **Starting `best` at 0 when minimising.** Start it worse than any real answer (n + 1 colours, m + 1 students), or nothing ever passes the bound.
- **Forgetting to restore shared state.** `power[]`, `onPath[]`, `remainingGain`, `neighborsWithColor` must all be undone after the recursive call.
- **Trying every new colour.** Without the symmetry cut, colouring explodes by a factor of k! for k unused colours.
:::
==== th
## ทำงานอย่างไร

recursion เหมือนกับใน [Backtracking ภาค 1](alg-backtracking-generate.html): เลือก สำรวจ ถอน สิ่งที่ต่างคือ**เป้าหมาย** แทนที่จะพิมพ์ทุกใบ โจทย์เหล่านี้ต้องการใบที่**ดีที่สุด** (สีน้อยที่สุด ยิงโดนมากที่สุด นักเรียนน้อยที่สุด) หรือถามว่า**มีใบไหนไหม** (เส้นทางน้ำหนัก w) ทำให้ตัดได้อย่างทรงพลัง

```diagram
                         root                       best so far = 3
                 /                  \
           used 1                  used 1
          /      \                    \
      used 2    used 2   <- bound: "used 2, need at least 1 more" = 3 >= best
       ...        ✂                    cut this whole subtree without visiting it
```

ทุกโหนดถาม**คำถามราคาถูก**: "แม้โชคดีที่สุด กิ่งนี้ยังชนะคำตอบที่ดีที่สุดที่เจอแล้วได้ไหม" ถ้าไม่ได้ ให้ return ทันที ต้นไม้ย่อยทั้งหมดข้างใต้ถูกข้ามไป

เครื่องมือสามอย่างที่ทำให้ตัดได้เร็ว

| เครื่องมือ | ทำอะไร | ตัวอย่าง |
|---|---|---|
| **bound** | ค่าประมาณแบบมองโลกในแง่ดีของสิ่งที่กิ่งนี้ยังไปถึงได้ | hits + ป้อมที่เหลือ ≤ best hits → ตัด |
| **ลำดับที่ดี** | ลองตัวเลือกที่มีแววก่อน จะได้ "best" ที่ดีเร็ว และ bound ภายหลังตัดได้มากขึ้น | เส้นหนักก่อน จุดที่ถูกบังคับมากที่สุดก่อน |
| **สมมาตร** | ไม่สำรวจสองกิ่งที่เหมือนกันถ้าเปลี่ยนชื่อ | เปิดสีใหม่แค่**สีเดียว** |

## ทำไมถึงถูก

:::proof การตัดกิ่งไม่ทำให้คำตอบหาย
bound เป็นค่า**มองโลกในแง่ดี**: ไม่เคยแย่กว่าสิ่งที่กิ่งไปถึงได้จริง ถ้าแม้ค่าในแง่ดียังชนะคำตอบที่ดีที่สุดไม่ได้ ใบไหนข้างใต้ก็ชนะไม่ได้ การตัดจึงไม่เสียอะไร ทุกกิ่งที่ไม่ถูกตัดถูกสำรวจเหมือน backtracking ปกติ ใบที่ดีที่สุดจึงยังถูกพบ การตัดด้วยสมมาตรข้ามเฉพาะกิ่งที่เป็นสำเนา (หลังเปลี่ยนชื่อ) ของกิ่งที่ถูกสำรวจแล้ว
:::

## รูปแบบโค้ด

```cpp
// ① the partial solution and the best complete answer found so far
int best;                               // start worse than any real answer
void search(int position, int value) {
    // ② bound: even the luckiest finish cannot beat best -> cut
    if (value + optimisticRest(position) <= best) return;
    // ③ a complete answer: it is better than best (the bound let it through)
    if (position == n) { best = value; return; }
    // ④ every choice, promising ones first: choose, explore, un-choose
    for (int choice : choicesInGoodOrder(position)) {
        apply(choice);
        search(position + 1, value + gain(choice));
        undo(choice);
    }
}
```

## แผนที่

| ขั้น | โจทย์ | ① สิ่งที่สร้าง | ② การตัด | ④ ตัวเลือก | เทคนิคเสริม |
|---|---|---|---|---|---|
| 1 | da66_f1_map_walk | เส้นทางคำสั่งบนตาราง | ออกนอกแผนที่ ติดสิ่งกีดขวาง หรืออยู่บนเส้นทางแล้ว | A, B, C (ขวา ลง ขึ้น) | ไม่มี: พิมพ์ทุกเส้นทาง |
| 2 | a64_q4_path_sum | เส้นทางเชิงเดียวในกราฟ | ไม่มีเป้าที่ยังเปิดอยู่ใน `[weight, weight + remainingGain]` | เพื่อนบ้านทุกตัวที่ไม่อยู่บนเส้นทาง | เส้นหนักก่อน ตอบ 8 คำถามพร้อมกัน |
| 3 | a66_q1a_day_cover | เซตนักเรียนที่เชิญ | เชิญมากเท่ากับ best แล้ว | เชิญ แล้วข้าม | หยุดทันทีเมื่อครอบคลุมทุกวัน ใช้ OR ของ bitset |
| 4 | a65_q1_tower_defense | เป้าของทุกป้อม | hits + ป้อมที่เหลือ ≤ best | มอนสเตอร์ในระยะที่ยังมีพลัง หรือไม่ยิงโดน | |
| 5 | ex07e3_coloring | สีของทุกจุด | สีที่ใช้ ≥ best | สีที่มีอยู่ แล้วสีใหม่**หนึ่ง**สี | จุดที่ถูกบังคับมากที่สุดก่อน (DSATUR) |

## ไล่ทีละข้อ

{{prob:da66_f1_map_walk}}

**ค้นหาพร้อมตัดตามกฎ** ต้องพิมพ์ทุกเส้นทางจาก (1, 1) ถึง (R, C) จึงยังไม่มี "best" การตัดคือกฎ: อยู่ในแผนที่ ไม่เข้าช่องต้องห้าม และไม่เหยียบช่องที่อยู่บนเส้นทางแล้ว ลองการเดินตามลำดับ A, B, C เส้นทางจึงออกมาเรียงตามตัวอักษร

- ① `visited[][]` (ช่องบนเส้นทางปัจจุบัน) และ `commands`
- ② ข้ามการเดินที่ออกนอกแผนที่ ชนช่องต้องห้าม หรือกลับมาบนเส้นทาง
- ③ ถึง (R, C): พิมพ์คำสั่ง
- ④ ทำเครื่องหมายช่องและต่อตัวอักษร เรียกต่อ แล้วตัดตัวอักษรและลบเครื่องหมาย

{{map:da66_f1_map_walk 1=5-13 2=25-26 3=17-20 4=21-24,27-32}}

{{prob:a64_q4_path_sum}}

**ใหม่: bound แบบมองโลกในแง่ดี** น้ำหนักเส้นทางโตขึ้นอย่างเดียว และโตได้ไม่เกิน `remainingGain` ซึ่งคือผลรวมของเส้นที่หนักที่สุดของทุกโหนดที่**ไม่**อยู่บนเส้นทาง ถ้าไม่มีคำถามที่ยังเปิดอยู่ใน `[pathWeight, pathWeight + remainingGain]` กิ่งนี้ไร้ประโยชน์ คำถามทั้ง 8 ใช้การค้นหาเดียวกัน และหยุดทั้งหมดเมื่อตอบครบ

- ① `onPath[]`, `pathWeight`, `remainingGain`, `found[8]`
- ② `openQueryIn(pathWeight, pathWeight + remainingGain)`
- ③ ทุกโหนดที่ไปถึงตอบคำถามที่เท่ากับน้ำหนักเส้นทางของมัน
- ④ เพื่อนบ้านทุกตัวที่ไม่อยู่บนเส้นทาง เส้นหนักก่อน (เรียงครั้งเดียว)

{{map:a64_q4_path_sum 1=6-14 2=16-22,26 3=27-32 4=33-42,61-67}}

{{prob:a66_q1a_day_cover}}

**ใหม่: หาค่าน้อยที่สุดด้วย bound แบบคลาสสิก** นักเรียนแต่ละคนถูกเชิญหรือข้าม กิ่งที่เชิญมากเท่ากับคำตอบที่ดีที่สุดแล้วไม่มีทางดีกว่า กิ่งที่ครอบคลุมทุกวันแล้วถือว่าจบ: เชิญเพิ่มไม่ช่วย วันว่างของนักเรียนแต่ละคนเป็น bitset "เพิ่มวันเหล่านี้" จึงเป็น OR ครั้งเดียว

- ① `invited`, `covered` และ `bestCount` เริ่มที่ "แย่กว่าทุกคำตอบ"
- ② `invited >= bestCount`: ตัด
- ③ ครอบคลุมทุกวัน: best ใหม่
- ④ เชิญ (OR bitset) แล้วข้าม

{{map:a66_q1a_day_cover 1=5-9,38 2=14 3=15-16 4=17-18}}

{{prob:a65_q1_tower_defense}}

**ใหม่: หาค่ามากที่สุด** การยิงที่มีประโยชน์แต่ละครั้งลดพลังรวมลง 1 พอดี คำตอบจึงคือพลังรวมลบจำนวนการยิงที่มีประโยชน์มากที่สุด ป้อมที่เหลือแต่ละป้อมเพิ่มได้ไม่เกินหนึ่งครั้ง `hits + ป้อมที่เหลือ` จึงเป็นค่ามองโลกในแง่ดี ตัวเลือกสุดท้ายของแต่ละป้อมคือ "ไม่ยิงโดน"

- ① `power[]` (เปลี่ยนแล้วคืน) และ `bestHits`
- ② `hits + (towerCount − tower) <= bestHits`: ตัด
- ③ ตัดสินครบทุกป้อม: best ใหม่
- ④ มอนสเตอร์ทุกตัวในระยะที่ยังมีพลัง แล้วตัวเลือก "ไม่ยิงโดน"

{{map:a65_q1_tower_defense 1=6-8 2=13-14 3=15 4=16-25}}

{{prob:ex07e3_coloring}}

**ใหม่: สมมาตร และการเลือกว่าจะตัดสินอะไรต่อ** สีสลับกันได้ การลองสี**ใหม่**สองสีที่ต่างกันคือกิ่งเดียวกันสองครั้ง จึงเปิดสีใหม่แค่สีเดียว จุดถัดไปที่จะลงสีคือจุดที่เห็นสีต่างกันมากที่สุดแล้ว (ถูกบังคับมากที่สุด) ข้อขัดแย้งจึงโผล่ใกล้ราก เมื่อใช้ bound "สีที่ใช้ ≥ best" 50 จุดก็จบเร็ว

- ① `color[]`, `neighborsWithColor`, `distinctNeighborColors`, `bestColors`
- ② `colorsUsed >= bestColors`: ตัด
- ③ ลงสีครบ: best ใหม่
- ④ เลือกจุดที่ถูกบังคับมากที่สุด ลองทุกสีที่มีอยู่ที่ไม่มีเพื่อนบ้านใช้ แล้วสีใหม่หนึ่งสี (`paint` / `erase` คือเลือก / ถอน)

{{map:ex07e3_coloring 1=4-10,69 2=31 3=32 4=12-27,33-52}}

## กับดัก

:::warn ความผิดพลาดที่ทำให้เสียคะแนน
- **bound ที่ไม่ได้มองโลกในแง่ดี** ถ้าค่าประมาณแย่กว่าความจริงได้ กิ่งที่มีคำตอบจริงจะถูกตัดและคำตอบผิด ต้องประมาณสิ่งที่กิ่งยังได้เพิ่มเกินจริงไว้เสมอ
- **เริ่ม `best` ที่ 0 เมื่อหาค่าน้อยที่สุด** เริ่มให้แย่กว่าทุกคำตอบจริง (n + 1 สี, m + 1 คน) ไม่อย่างนั้นไม่มีอะไรผ่าน bound เลย
- **ลืมคืนสถานะที่ใช้ร่วมกัน** `power[]`, `onPath[]`, `remainingGain`, `neighborsWithColor` ต้องคืนค่าหลังการเรียกทุกครั้ง
- **ลองสีใหม่ทุกสี** ถ้าไม่ตัดด้วยสมมาตร การลงสีจะพองขึ้น k! เท่าเมื่อมีสีที่ยังไม่ใช้ k สี
:::
