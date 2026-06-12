---
version: 2.0.0
status: Draft
last_updated: 2026-06-12
depends_on: [README.md, 01-PRD.md]
---

# 02 — UX Strategy — Asiavoy

> HOW-IT-FEELS ของแพลตฟอร์ม: หลักการออกแบบ, user flows พร้อม error states, สเปกหน้าจอ, และกฎ microcopy — เป้าหมายเดียว: **"ดีกว่า Trip.com" ต้องพิสูจน์ได้ ไม่ใช่ความรู้สึก**
>
> **V2 (2026-06-12):** เพิ่มหลักการ UX-PR-08 (ภาษาของลูกค้า), flow นักท่องเที่ยวต่างชาติ (§3.6), Voucher 2 ภาษา + Communication Card, components กลุ่ม Corridor — รองรับ D-11/D-14
>
> ตาราง Pain → Fix ฉบับเต็มอยู่ที่ [PRD §3](01-PRD.md#3-competitive-pain-point-analysis) (single source) — เอกสารนี้แปลง pain เป็น**กฎ UI ที่บังคับใช้ได้**

---

## 1. Design Principles (UX-PR) — ทุกข้อ testable

| ID | หลักการ | กฎที่บังคับใช้ (ตรวจใน code review ได้) | แก้ Pain |
|----|----------|------------------------------------------|----------|
| UX-PR-01 | **ราคาที่เห็น = ราคาที่จ่าย** | ทุก component ที่แสดงราคา ต้องใช้ `PriceTag` (all-in เท่านั้น) — ห้าม render ตัวเลขราคาดิบ; ราคาเปลี่ยนหลัง re-quote ต้องผ่าน consent screen เท่านั้น | P-01, P-02, P-10 |
| UX-PR-02 | **ไม่มีความเร่งปลอม** | ห้ามมี component ประเภท countdown/viewer-count/scarcity ยกเว้น `ScarcityBadge` ที่รับค่าจาก allotment API จริงและแสดงเมื่อเหลือ ≤ 5 เท่านั้น (BR-ALT-04) | P-03 |
| UX-PR-03 | **หนึ่งหน้าจอ หนึ่งโปรโม** | ทุก template มี slot โปรโมชันได้สูงสุด 1 ตำแหน่ง — เพิ่ม banner ที่สอง = ต้องลบอันแรก | P-08 |
| UX-PR-04 | **ไม่เลือกแทนลูกค้า** | ห้ามมี checkbox/add-on ที่ default = checked; ตัวเลือก refundable ต้องมองเห็นเสมอโดยไม่ต้องกดขยาย | P-04, P-19 |
| UX-PR-05 | **ทุกทางตันมีทางออก** | ทุก error/empty state ต้องมี ≥ 1 ปุ่ม action ที่พาไปต่อได้ (ห้ามจบที่ "เกิดข้อผิดพลาด") — มี catalog states ใน §3.5 | P-06, P-18 |
| UX-PR-06 | **ภาษาคน ไม่ใช่ภาษาระบบ** | Error ทุกข้อความตามสูตร 3 ส่วน: เกิดอะไร → เพราะอะไร → ทำอะไรต่อ (§6) — ห้ามโชว์ error code โดดๆ ให้ลูกค้า | P-13 |
| UX-PR-07 | **มือถือ + แอปที่ลูกค้าอยู่ คือบ้านของลูกค้า** | ออกแบบที่ 390px ก่อนเสมอ; CTA หลักอยู่ thumb zone; ทุก flow ต้องผ่านการทดสอบใน in-app browser ของตลาดนั้น (ไทย: LINE · จีน: WeChat — V1) | P-17 |
| UX-PR-08 | **ภาษาของลูกค้า ไม่ใช่ภาษาของเรา** (V2) | ทุก string ผ่าน i18n catalog ห้าม hardcode · นโยบาย/facility/itinerary ต้อง render จาก structured data (ห้ามแปล free-text ด้วยมือเป็นรายชิ้น) · วันที่/สกุลเงินผ่าน formatter กลางตาม locale · เนื้อหาที่เป็น MT ยังไม่ผ่าน review ต้องติดป้าย "แปลอัตโนมัติ" | AP-1, AP-6 |

## 2. Information Architecture

```mermaid
flowchart TD
    HOME["/ หน้าแรก<br/>(search-first, ไม่ใช่ banner-first)"]
    HOME --> SR["/search ผลค้นหา<br/>list ⇄ map toggle"]
    HOME --> DH["/hotels/{จังหวัด} Destination Landing (SEO)"]
    HOME --> DT["/tours/{จังหวัด} Destination Landing (SEO)"]
    DH --> HD["/hotels/{จังหวัด}/{hotel-slug} Hotel Detail"]
    DT --> TD2["/tours/{จังหวัด}/{tour-slug} Tour Detail"]
    SR --> HD
    SR --> TD2
    HD --> CO["/checkout/{quoteId}<br/>one-page"]
    TD2 --> CO
    CO --> PAY["จ่ายเงิน (PSP hosted)"]
    PAY --> BK["/booking/{ref} Confirmation + Voucher<br/>(tokenized link — guest เข้าได้)"]
    BK --> ACC["/account/bookings Member Dashboard"]
    ACC --> CXL["ยกเลิก self-service + Refund Tracker"]
    HOME -.-> HELP["/help ศูนย์ช่วยเหลือ + LINE OA"]
    HOME -.-> LEGAL["/policy/* privacy · cookies · terms"]
```

**กฎ URL:** ทุก public page เป็น SSR + slug ภาษาอังกฤษ (จังหวัดใช้ชื่อโรมัน: `chiang-mai`) · `/booking/{ref}` ใช้ token ยาวเดาไม่ได้สำหรับ guest · query params ของ search serialize ได้ (แชร์ลิงก์ผลค้นหาได้)

## 3. Key User Flows

### 3.1 Flow หลัก: ค้นหา → จอง → Voucher (โรงแรม)

```mermaid
flowchart TD
    S1[ค้นหา: ปลายทาง + วัน + คน] --> S2[ผลค้นหา all-in price]
    S2 --> S3[Hotel Detail + Rate Matrix]
    S3 --> S4{เลือก Rate Plan}
    S4 --> S5[Checkout: live re-quote]
    S5 --> Q{Quote ผล?}
    Q -- ราคาเดิม --> S6[กรอกข้อมูล 1 หน้า]
    Q -- ราคาเปลี่ยน --> PC[Consent: เทียบราคาเก่า/ใหม่<br/>ปุ่ม: ยอมรับ / หาที่อื่น]
    PC -- ยอมรับ --> S6
    PC -- หาที่อื่น --> S2
    Q -- ห้องหมด --> SO[Sold-out: เสนอ 3 ตัวเลือกใกล้เคียง<br/>ห้องอื่นโรงแรมเดิม > โรงแรมใกล้กัน]
    SO --> S2
    S6 --> S7[เลือกช่องทางจ่าย]
    S7 --> P{ผลชำระเงิน}
    P -- สำเร็จ --> C{Supplier confirm?}
    P -- ล้มเหลว/timeout --> PF[แจ้ง: ยังไม่ถูกตัดเงิน<br/>ปุ่ม: ลองใหม่ / เปลี่ยนช่องทาง]
    PF --> S7
    C -- สำเร็จ --> V[Confirmation + Voucher ทันที<br/>email + SMS]
    C -- ล้มเหลว --> CF[สถานะ: กำลังยืนยันกับโรงแรม<br/>แจ้งภายใน 30 นาที]
    CF -- saga สำเร็จ --> V
    CF -- saga ล้มเหลว --> AR[ขอโทษ + คืนเงินเต็มอัตโนมัติ<br/>+ ตัวเลือกใกล้เคียง + ส่วนลดครั้งหน้า]
```

**กฎสำคัญของ flow:** ระหว่าง `CONFIRMING` ลูกค้าเห็นหน้า "กำลังยืนยันกับโรงแรม" พร้อมความถี่อัปเดตจริง — **ห้ามแสดงหน้า success ก่อน CONFIRMED** (ที่มาของ P-15)

### 3.2 Flow ทัวร์ (จุดต่างจากโรงแรม)

เลือกวันจากปฏิทิน → เลือกรอบ (Session + ที่ว่างจริง) → เลือกจำนวนต่อ Pax Tier (เห็นนิยามอายุตรงนั้น) → เลือกจุดรับ/จุดนัดพบ → checkout เหมือนโรงแรม · **on-request:** หลังจ่าย แสดงสถานะ "รอ operator ยืนยันภายใน {SLA} ชม." + นับถอยหลัง → ยืนยัน = voucher QR / เกิน SLA = auto-refund + แจ้งทุกช่องทาง (F-TUR-04)

### 3.3 Flow ยกเลิก + Refund (self-service)

```mermaid
flowchart TD
    A[Member Dashboard → เลือก booking] --> B[หน้านโยบาย: คืนเท่าไร ณ ตอนนี้<br/>เวลาท้องถิ่นโรงแรม + countdown]
    B --> C{อยู่ในสิทธิ์?}
    C -- ใช่ --> D[ยืนยันยกเลิก 1 คลิก]
    D --> E[Cancel ที่ Supplier สำเร็จ → CANCELLED<br/>Refund เริ่มอัตโนมัติ BR-CXL-05]
    E --> F[Refund Tracker: ยอด + ช่องทาง + SLA<br/>PromptPay 1-3 วัน / บัตร 5-15 วัน]
    C -- เกินสิทธิ์ --> G[ฟอร์มขอความช่วยเหลือ → คิว F-ADM-04<br/>แจ้งตรงๆ ว่าได้คืนเท่าไรตามเงื่อนไข ไม่ให้ความหวังลมๆ]
```

### 3.4 Flow Affiliate (V1 — สรุป UX, สเปกเต็ม PRD §15)

สมัคร (`/partners`) → รออนุมัติ (สถานะชัด + เวลาคาด) → dashboard: การ์ดรายได้เดือนนี้เด่นสุด → สร้างลิงก์จากหน้า product ใดก็ได้ใน ≤ 3 คลิก (ลิงก์สั้น + QR + การ์ดรูปพร้อมแชร์) → ลูกค้าที่กดลิงก์เห็นหน้า product **ปกติทุกประการ** (ไม่มี banner "มาจากลิงก์แนะนำ" — ราคาเท่ากันเสมอ จึงไม่มีอะไรต้องแจ้งฝั่งเรา; หน้าที่ disclosure อยู่ที่ตัว creator ตาม ToS — C-CP-05) → รายได้ขึ้น dashboard แบบ near-real-time พร้อมสถานะ pending/confirmed/paid ที่อธิบายตัวเอง ("จะจ่ายได้เมื่อลูกค้าเข้าพักแล้ว — กันยอดจากการยกเลิก")

### 3.5 Catalog ของ Error/Edge States (บังคับมีครบก่อน launch)

| State | หน้าจอ/พฤติกรรม |
|-------|------------------|
| Supplier ล่มตอนค้นหา | แสดงผลจาก cache + ป้าย "ราคาอัปเดตล่าสุด {เวลา}" — ไม่ใช่หน้าขาว |
| Supplier ล่มตอน quote | "โรงแรมนี้ตอบช้าผิดปกติ" + ปุ่มลองใหม่ + ตัวเลือกใกล้เคียง |
| ราคาเปลี่ยนตอน re-quote | Consent screen เทียบราคา (3.1) — บันทึก consent ลง booking |
| ห้อง/รอบหมดตอน quote | Sold-out recovery: 3 ตัวเลือกใกล้เคียง |
| จ่ายไม่ผ่าน / 3DS fail | "ยังไม่ถูกตัดเงิน" + ลองใหม่/เปลี่ยนช่องทาง — quote ยังถือไว้ถ้าไม่หมดอายุ |
| PromptPay QR หมดอายุ | สร้าง QR ใหม่ได้ 1 คลิก (re-quote ก่อนถ้า quote หมดอายุ) |
| Quote หมดอายุระหว่างกรอกฟอร์ม (เกิน 20 นาที) | re-quote อัตโนมัติเงียบๆ ถ้าราคาเดิม — ถ้าเปลี่ยน แสดง consent screen ก่อนจ่ายเสมอ |
| Confirm ล้มเหลวหลังจ่าย | หน้า CONFIRMING → saga (3.1) — ห้ามเงียบ |
| เน็ตหลุดกลาง checkout | ฟอร์ม persist ใน local storage — กลับมาแล้วข้อมูลไม่หาย |
| ผลค้นหาว่างเปล่า | แนะนำ: คลายฟิลเตอร์ / ขยับวัน / ปลายทางใกล้เคียง |

### 3.6 Flow นักท่องเที่ยวต่างชาติ — corridor (V2, persona Wei)

เปิดเว็บครั้งแรก → ตรวจ `Accept-Language` เสนอภาษา (ไม่บังคับเปลี่ยน — ผู้ใช้คุม) → ค้นหาด้วยภาษาตัวเอง ("清迈" เจอเชียงใหม่ — alias dictionary) → product page: นโยบายยกเลิก/สิ่งอำนวยความสะดวก render เป็นภาษาผู้ใช้แบบแม่นยำ (structured data — ไม่ใช่ MT ทั้งหน้า), รีวิวแปลอัตโนมัติ + toggle ดูต้นฉบับ, ราคา ฿ + "(≈ ¥620)" ป้ายอัตราโดยประมาณ → จ่ายด้วย Alipay+/UnionPay (V1 — F-CORE-07) → **Voucher 2 ภาษา** (ฝั่งภาษาผู้ใช้ + ฝั่งไทยให้พนักงานอ่าน) → ปุ่ม **"ยื่นให้พนักงานดู" เปิด Communication Card** เต็มจอ: เลขจอง/ชื่อ/ห้อง/วันที่/คำขอพิเศษ 2 ภาษาเคียงกัน ตัวอักษรใหญ่ — **voucher + การ์ด cache offline (PWA) ตั้งแต่โหลดครั้งแรก** (AP-5: ไม่มีเน็ตหน้า counter คือเคสปกติ)

## 4. Page-Level Wireframe Specs (text anatomy, มือถือ 390px ก่อน)

**หน้าแรก** — search box ใหญ่กลางจอ (tab: โรงแรม/ทัวร์) → quick destination chips (ภูเก็ต เชียงใหม่ พัทยา...) → โปรโมหนึ่งช่อง (UX-PR-03) → trust strip (เลขใบอนุญาต, DBD badge, "ราคาไม่มีบวกเพิ่ม") — **ไม่มี** carousel แบนเนอร์ซ้อนกัน

**Result Card (โรงแรม)** — รูป 16:9 → ชื่อ + ดาว → ย่าน + ระยะจากจุดสนใจ → คะแนนรีวิว (จำนวนรีวิวจริง) → `ScarcityBadge` (เฉพาะเงื่อนไข BR-ALT-04) → **PriceTag all-in** + "รวมภาษีแล้ว" + ราคา refundable ถูกสุดถ้าต่างจากราคาโชว์ (P-19)

**Rate Matrix (หน้าโรงแรม)** — group ตามประเภทห้อง (รูป + ขนาด + เตียง + วิว) → ใต้ห้องแต่ละประเภท: rate rows ⟨badge ยกเลิกฟรีถึง {วัน} เวลาโรงแรม 🟢 / ไม่คืนเงิน ⚪ + 🍳 อาหารเช้า⟩ ⟨PriceTag⟩ ⟨ปุ่มจอง⟩ — เรียง: refundable ก่อนเมื่อราคาต่างกัน < 15%

**Checkout (หน้าเดียว)** — สรุปรายการ (แก้วัน/คนได้โดยไม่หลุดหน้า) → ผู้เข้าพัก: ชื่อโรมัน (hint: "ตามพาสปอร์ต/บัตร — โรงแรมใช้ตอนเช็คอิน") → ติดต่อ: มือถือ + email → ใบกำกับภาษี (collapsed, opt-in — F-CORE-12) → คูปอง (collapsed) → PriceBreakdown เต็ม → ช่องทางจ่าย → ปุ่มเดียว: "ยืนยันและชำระเงิน ฿X,XXX" (ยอดอยู่บนปุ่ม) → ใต้ปุ่ม: นโยบายยกเลิกย่อ 1 บรรทัด + ลิงก์ privacy

**หน้า PromptPay QR** — QR ใหญ่กลางจอ + ยอดเงิน → countdown 15:00 → "เปิดแอปธนาคารแล้วสแกน" → สถานะ polling: "รอชำระเงิน..." → จ่ายปุ๊บเปลี่ยนเป็น ✓ อัตโนมัติภายใน 3 วิ (ห้ามให้ลูกค้ากด "ฉันจ่ายแล้ว" เอง) → ปุ่มบันทึก QR สำหรับเปิดแอปเครื่องเดียวกัน

**Voucher** — สถานะใหญ่ชัด: ✓ ยืนยันแล้ว → เลขยืนยันของโรงแรม/operator (ตัวใหญ่ copy ได้) → QR (ทัวร์) → วัน-เวลา + แผนที่จุดนัด → เบอร์โรงแรม/operator กดโทรได้ → นโยบายยกเลิก + countdown → เลขใบอนุญาตนำเที่ยว → ปุ่ม: เพิ่มลงปฏิทิน / แชร์ LINE / PDF

**Refund Tracker** — timeline 4 ขั้น: ยกเลิกแล้ว → Supplier ยืนยัน → ส่งคืนผ่าน {ช่องทาง} → ถึงบัญชี (สถานะปัจจุบัน + วันที่คาด) — anti-P-06 ตัวจริง

## 5. Content & Microcopy Guidelines

- **เสียงของแบรนด์ (ไทย):** เพื่อนที่รู้เรื่องการเดินทาง — สุภาพ ตรงไปตรงมา ไม่ขายของเกินจริง ไม่ใช้คำสั่ง ("กรุณา" ใช้เท่าที่จำเป็น) · ละสรรพนามได้ตามธรรมชาติภาษาไทย · ไม่ใช้ "ค่ะ/ครับ" ใน UI (ใช้ในแชทซัพพอร์ตเท่านั้น)
- **สูตร error 3 ส่วน:** `เกิดอะไร` + `เพราะอะไร (ถ้ารู้)` + `ทำอะไรต่อ` — ตัวอย่าง: "ยังไม่สามารถยืนยันห้องกับโรงแรมได้ — ระบบของโรงแรมตอบช้ากว่าปกติ เราจะอัปเดตภายใน 30 นาที และถ้าไม่สำเร็จจะคืนเงินเต็มจำนวนอัตโนมัติ"
- **ห้ามพูด:** "ขออภัยในความไม่สะดวก" ลอยๆ (ต้องตามด้วย next step), "เกิดข้อผิดพลาด (Error 500)", urgency words ("รีบจองด่วน!")
- **วันที่:** ย่อ "ศ. 14 ส.ค. 2569" · เต็ม "วันศุกร์ที่ 14 สิงหาคม 2569" · EN: "Fri, 14 Aug 2026" (ค.ศ.) — formatter กลางตัวเดียว (C-LOC-01/02)
- **เงิน:** "฿1,290" ในการ์ด/ปุ่ม · "1,290 บาท" ในประโยค · ไม่มีทศนิยม .00 · EN: "฿1,290 (~$36)" เมื่อเปิด currency hint
- **Multi-language (V2):** ห้ามแปลเครื่องโดยไม่ review สำหรับ funnel หลัก (คิวแปล F-ADM-06) · เนื้อหา MT ที่ยังไม่ review ติดป้าย "แปลอัตโนมัติ" เสมอ · ศัพท์ยึด glossary ต่อภาษา · ชื่อสถานที่ใช้ชื่อทางการ + alias ที่คนตลาดนั้นเรียกจริง (清迈/チェンマイ) · ภาษาใน UI ไม่ผสมสองภาษาในประโยคเดียว ยกเว้นชื่อเฉพาะ

## 6. Trust & Transparency Framework

| กลไก | สเปก |
|-------|------|
| Price breakdown มาตรฐาน | ทุกจุดราคา expand ได้: ราคาห้อง/ทัวร์ + ภาษีและค่าธรรมเนียม (รวมเป็นก้อนเดียว ตัวเลขจริง) = ยอดจ่าย — ไม่มี "service fee" โผล่ทีหลัง |
| Policy ก่อนตัดสินใจ | นโยบายยกเลิก render ภาษาคน (BR-CXL-01) **ก่อน**กดเลือก rate ไม่ใช่ใน fine print หลังจ่าย |
| Review authenticity | เฉพาะ verified booking + ป้าย "เข้าพักจริง {เดือน ปี}" · cold-start: "คะแนนจาก Google" ติดป้ายแหล่งที่มาชัดเจน ไม่ปนกับรีวิวเรา (P-07) |
| Sort โปร่งใส | ป้าย "เรียงตามความคุ้มค่า" กดดูคำอธิบายสูตรได้ (P-12) |
| Trust strip | Footer ทุกหน้า: เลขใบอนุญาตนำเที่ยว + DBD Registered + ช่องทางติดต่อจริง (C-LIC-03, C-REG-02) |
| สัญญาที่วัดได้ | หน้า "ทำไมต้องเรา": แสดง M-05/M-06/M-07 ตัวจริง (เมื่อมีข้อมูลพอ) — กล้าโชว์ตัวเลขเพราะระบบถูกออกแบบให้ทำได้ |

## 7. Mobile-First & Performance UX

- **Thumb zone:** CTA หลักตรึงล่างจอ (sticky) ทุก funnel page · ระยะกด ≥ 44px (NFR-06)
- **LINE in-app browser (Webview) — ทดสอบบังคับทุก release:** จุดตาย: redirect 3DS/PSP อาจเปิด external browser แล้วกลับมาไม่ถูก session → checkout ต้อง resume ได้จาก `/booking/{ref}` token (ลิงก์ส่งใน SMS ทันทีหลังเริ่มจ่าย), ห้ามพึ่ง popup, ระวัง viewport สูงไม่เท่า Safari
- **Skeleton ทุกจุดรอ:** ผลค้นหา (การ์ดโครง), quote (แถบราคาเต้น "กำลังเช็คราคาล่าสุดกับโรงแรม...") — การรอที่อธิบายตัวเองได้ไม่ทำให้คนหนี (NFR-01/02)
- **รูป:** WebP/AVIF + lazy load + LQIP blur — งบ LCP < 2.5s บนมือถือ 4G (NFR-05)
- **Offline-ish:** voucher เปิดซ้ำได้จาก cache (PWA-lite) — สัญญาณเน็ตหน้างานทัวร์มักห่วย

## 8. Accessibility Baseline (subset WCAG 2.1 AA — NFR-06)

Contrast ≥ 4.5:1 (เช็คกับฟอนต์ไทยจริง) · focus ring มองเห็นทุก interactive element · ฟอร์มทุกช่องมี `<label>` จริง + error ผูกกับช่อง (`aria-describedby`) · DatePicker/Map ใช้คีย์บอร์ดได้ + มีทางเลือก list view · ฟอนต์ไทยอ่านง่ายที่ 16px ขึ้นไป (เลือกฟอนต์ที่หางอักษรชัด เช่น IBM Plex Sans Thai / Noto Sans Thai — ตัดสินใจตอนทำ design system) · ไม่ใช้สีเดียวสื่อความหมาย (badge มี icon+text เสมอ)

## 9. Component Inventory (backlog ของ design system)

| กลุ่ม | Components |
|-------|------------|
| Search & Discovery | `SearchBox` (autocomplete TH/EN), `DateRangePicker` (พ.ศ./ค.ศ.), `OccupancyPicker`, `PaxTierPicker`, `FilterSheet`, `SortSelect`, `ResultCard` (hotel/tour), `MapView` + `PricePin`, `DestinationChip`, `ScarcityBadge` |
| Pricing & Trust | `PriceTag` (all-in — component เดียวทั้งระบบ), `PriceBreakdown`, `RateBadge`, `RateMatrix`, `PolicyCard` (+countdown), `TrustStrip`, `SortExplainer`, `CurrencyApprox` |
| Checkout & Payment | `CheckoutSummary`, `GuestForm` (ชื่อโรมัน), `TaxInvoiceFields`, `CouponField`, `PaymentMethodSelector`, `PromptPayQR` (countdown+polling), `PriceChangeConsent`, `StickyCTA` |
| Post-booking | `VoucherCard` (+QR), `BookingTimeline`, `RefundTracker`, `CancelFlow`, `ClaimBookingForm` |
| System | `SkeletonLoader`, `EmptyState`, `ErrorState` (สูตร 3 ส่วน), `Toast`, `LanguageSwitcher`, `ConsentBanner`, `LineCTA` |
| Affiliate (V1) | `AffiliateSignupForm` (KYC), `EarningsCard` (pending/confirmed/paid), `LinkGenerator` (ลิงก์+QR+การ์ดแชร์), `ConversionTable`, `PayoutHistory` (+ดาวน์โหลด 50 ทวิ) |
| Corridor (V2) | `CommunicationCard` (2 ภาษา, offline, ตัวอักษรใหญ่), `BilingualVoucher`, `TranslatedBadge` ("แปลอัตโนมัติ"), `ReviewTranslateToggle`, `LocaleSuggestBanner` (เสนอภาษาจาก Accept-Language) |

> การ implement design system + visual design จริง = งาน Phase 1 (หลังเอกสารชุดนี้ approve) — แนะนำเริ่มจาก clickable HTML mockup ของ 5 หน้า core ก่อน commit Figma/โค้ดจริง
