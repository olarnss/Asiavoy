---
version: 3.1.0
status: Draft
last_updated: 2026-06-13
depends_on: [README.md, 01-PRD.md]
---

# 02 — UX/UI Strategy — Asiavoy

> HOW-IT-FEELS ของแพลตฟอร์ม: หลักการออกแบบ, design system foundation, user flows พร้อม error states, สเปกหน้าจอ, กฎ microcopy, performance/SEO budgets และเส้นทางสู่ mobile app — เป้าหมายเดียว: **"ดีกว่า Trip.com" ต้องพิสูจน์ได้ ไม่ใช่ความรู้สึก**
>
> **V3 (2026-06-12):** เพิ่ม UX-PR-09..11 (AI/Rewards/Community) · §1.1 Design System Foundation (tokens/typography/สี) · flows ใหม่: Voy chat + Human Handoff, Points earn/burn, Creator 1-click, Trip Plan · §7 ยกเครื่องเป็น Performance budgets (7.1) + SEO architecture (7.2) + Mobile app path (7.3) · component ใหม่ ~22 ตัว — รองรับ D-15..D-20
>
> **V3.1 (2026-06-13 — จากงานวิจัยคู่แข่ง):** เพิ่ม UX-PR-12 (Guarantee มองเห็นได้) · flows ใหม่: Check-in + Disruption (§3.11), Travel SOS (§3.12), Local QR (§3.13) · error states + components สำหรับ F-GRT/F-AI-08/Local QR — รองรับ D-21/D-22/D-23
>
> ตาราง Pain → Fix ฉบับเต็มอยู่ที่ [PRD §3](01-PRD.md#3-competitive-pain-point-analysis) (single source) — เอกสารนี้แปลง pain เป็น**กฎ UI ที่บังคับใช้ได้**

---

## 1. Design Principles (UX-PR) — ทุกข้อ testable

| ID | หลักการ | กฎที่บังคับใช้ (ตรวจใน code review ได้) | แก้ Pain |
|----|----------|------------------------------------------|----------|
| UX-PR-01 | **ราคาที่เห็น = ราคาที่จ่าย** | ทุก component ที่แสดงราคา ต้องใช้ `PriceTag` (all-in เท่านั้น) — ห้าม render ตัวเลขราคาดิบ; ราคาเปลี่ยนหลัง re-quote ต้องผ่าน consent screen เท่านั้น · **รวมถึงราคาที่ Voy พูด — ตัวเลขทุกตัวมาจาก API ไม่ใช่โมเดล (BR-AI-02)** | P-01, P-02, P-10 |
| UX-PR-02 | **ไม่มีความเร่งปลอม** | ห้ามมี component ประเภท countdown/viewer-count/scarcity ยกเว้น `ScarcityBadge` ที่รับค่าจาก allotment API จริงและแสดงเมื่อเหลือ ≤ 5 เท่านั้น (BR-ALT-04) | P-03 |
| UX-PR-03 | **หนึ่งหน้าจอ หนึ่งโปรโม** | ทุก template มี slot โปรโมชันได้สูงสุด 1 ตำแหน่ง — เพิ่ม banner ที่สอง = ต้องลบอันแรก · **Honest Rewards ไม่นับเป็นข้อยกเว้น: earn preview ใน checkout เป็นบรรทัดข้อมูล ไม่ใช่ banner** | P-08 |
| UX-PR-04 | **ไม่เลือกแทนลูกค้า** | ห้ามมี checkbox/add-on ที่ default = checked; ตัวเลือก refundable ต้องมองเห็นเสมอโดยไม่ต้องกดขยาย · **การใช้ points = opt-in เสมอ ไม่ auto-apply** | P-04, P-19 |
| UX-PR-05 | **ทุกทางตันมีทางออก** | ทุก error/empty state ต้องมี ≥ 1 ปุ่ม action ที่พาไปต่อได้ — catalog states ใน §3.5 | P-06, P-18 |
| UX-PR-06 | **ภาษาคน ไม่ใช่ภาษาระบบ** | Error ทุกข้อความตามสูตร 3 ส่วน: เกิดอะไร → เพราะอะไร → ทำอะไรต่อ (§5) — ห้ามโชว์ error code โดดๆ ให้ลูกค้า | P-13 |
| UX-PR-07 | **มือถือ + แอปที่ลูกค้าอยู่ คือบ้านของลูกค้า** | ออกแบบที่ 390px ก่อนเสมอ; CTA หลักอยู่ thumb zone; ทุก flow ต้องผ่านการทดสอบใน in-app browser ของตลาดนั้น (ไทย: LINE · จีน: WeChat — V1) | P-17 |
| UX-PR-08 | **ภาษาของลูกค้า ไม่ใช่ภาษาของเรา** (V2) | ทุก string ผ่าน i18n catalog ห้าม hardcode · นโยบาย/facility/itinerary ต้อง render จาก structured data · วันที่/สกุลเงินผ่าน formatter กลางตาม locale · เนื้อหา MT ที่ยังไม่ review ติดป้าย "แปลอัตโนมัติ" | AP-1, AP-6 |
| **UX-PR-09 (V3)** | **AI โปร่งใส และมีทางถึงคนเสมอ** | ทุก surface ของ Voy มี `AIBadge` ("Voy · AI ผู้ช่วย") · ปุ่ม `HandoffButton` ("คุยกับคน") มองเห็นได้ตลอด ≤ 1 แตะ · คำตอบนโยบาย/ราคา render ผ่าน component กลาง (`PolicyCard`/`PriceTag`) ไม่ใช่ plain text จากโมเดล · AI ล่ม = funnel ปกติทำงาน 100% (NFR-10) | P-13, P-22 |
| **UX-PR-10 (V3)** | **ทุก reward แสดงมูลค่าบาทจริง กติกาสั้น** | Points แสดงคู่มูลค่าบาทเสมอ ("450 Points = ฿450") ผ่าน `PointsBalance`/`EarnPreview` เท่านั้น · กติกาแต่ละ mechanic ≤ 5 bullet บนหน้าเดียว · ไม่มี progress bar/ภารกิจที่ผลักให้ซื้อ · loyalty UI อยู่ในพื้นที่ member — ห้ามแทรก funnel นอก slot ที่กำหนด | P-08, P-23 |
| **UX-PR-11 (V3)** | **Community = ของจริงเท่านั้น** | ทุกโพสต์มี badge "เดินทางจริง {เดือน ปี}" จาก booking — ไม่มีทาง render โพสต์ที่ไม่มี booking ผูก · ลิงก์รับค่าแนะนำติดป้ายอัตโนมัติ · ตัวเลข like/comment เป็นของจริง ไม่มี seed | P-07, P-24 |
| **UX-PR-12 (V3.1)** | **เงินปลอดภัยจนได้ใช้บริการจริง — และมองเห็นได้** | จุดราคา/checkout/voucher แสดง `GuaranteeBadge` (เงินปลอดภัยจนเช็คอิน + คืน/จองใหม่เมื่อมีปัญหา) ผ่าน component กลาง · ปุ่ม **SOS** มองเห็นในหน้า booking/voucher ระหว่างเดินทาง · เมื่อเกิด disruption ทุก state มี action ที่พาไปต่อ (ห้ามจบที่ "ติดต่อ supplier เอง") · ถ้อยคำห้ามใช้ "ประกัน/insurance" (BR-GRT-04) | RP-1, RP-5 |

## 1.1 Design System Foundation (V3 ใหม่)

> เป้าหมายของ visual language: **"ความน่าเชื่อถือที่สงบ" (calm trust)** — ตรงข้ามกับความรก/แดงตะโกน/กระพริบของเจ้าตลาด ความเงียบของ UI คือ ตัว differentiator ที่มองเห็นได้ใน 3 วินาทีแรก · ทุกค่าด้านล่างคือ design token (`packages/ui/tokens`) — โค้ดห้าม hardcode ค่าเหล่านี้

| กลุ่ม Token | สเปก |
|--------------|------|
| **สี — Primary** | Deep teal-blue โทนทะเลเอเชีย (`brand-700` ≈ #0E5E6F แนวทาง — ค่าจริงล็อกตอนทำ visual design) + `brand-500/300/50` scale · ใช้กับ CTA หลัก, ลิงก์, focus |
| **สี — Accent** | Warm coral/sunrise (`accent-500`) — ใช้น้อยมาก: ราคา/CTA จ่ายเงิน เท่านั้น (1 accent ต่อ viewport) |
| **สี — Semantic** | `success` (ยืนยัน/refundable), `warning` (เงื่อนไข/ใกล้หมดอายุ), `danger` (ยกเลิก/error), `info` — ทุกตัวจับคู่ icon+text เสมอ (ไม่ใช้สีเดียวสื่อความหมาย — §8) |
| **สี — Neutral** | เทา 10 ขั้น (`gray-50..900`) สำหรับพื้น/เส้น/ตัวอักษรรอง · พื้นหลักขาว/เทาอ่อน — ไม่มี gradient ฉูดฉาด |
| **Dark-mode-ready** | ทุกสี define เป็น semantic alias (`surface`, `on-surface`, `surface-raised`...) — dark theme = สลับ palette ที่ token layer (เปิดใช้จริงเมื่อทำ mobile app — D-19) |
| **Typography** | ฟอนต์เดียวทั้งระบบ: **IBM Plex Sans Thai** (สำรอง: Noto Sans Thai) + Latin ใน family เดียวกัน — หางอักษรไทยชัด อ่านง่ายที่ 16px (§8) · Scale: 12/14/16(base)/18/20/24/30/38 — line-height ไทย ≥ 1.6 · ตัวเลขราคาใช้ tabular figures |
| **Spacing** | Scale 4px: 4/8/12/16/24/32/48/64 — component ภายในใช้ 8/12/16, ระหว่าง section 24/32 |
| **Radius / Elevation** | Radius: 8 (ปุ่ม/input), 12 (การ์ด), 20 (sheet/modal) · Shadow 3 ขั้น (resting/raised/overlay) — ไม่มี shadow สีสด |
| **Motion** | 150ms (micro: hover/press), 250ms (state: sheet/accordion), 400ms (page) · easing มาตรฐานเดียว · **ห้าม animation ที่เรียกร้องความสนใจซ้ำๆ (pulse/shake/blink) — ขัด UX-PR-02** · เคารพ `prefers-reduced-motion` |
| **Iconography** | ชุดเดียว (แนะนำ Lucide) stroke 1.5px ขนาด 16/20/24 — icon facility map จาก canonical amenity codes (doc 04 A1) |
| **Grid / Breakpoints** | มือถือ 390px (4 col, margin 16) → tablet 768 (8 col) → desktop 1200+ (12 col, max-width 1280 content) — ออกแบบเรียงจากเล็กไปใหญ่เสมอ (UX-PR-07) |
| **ภาพ** | อัตราส่วนการ์ด 16:9 · hero 3:2 · รูปคน/บรรยากาศจริงจาก property — ห้าม stock เจนเนอริก · ทุกรูปมี LQIP blur placeholder |

**กฎใช้ token (lint ได้):** สี/ระยะ/ฟอนต์ ทุกค่าอ้าง token เท่านั้น — ค่า hex/px ดิบใน component = fail review · token ชุดเดียว serve ทั้ง web, PWA, และ React Native ในอนาคต (D-19: export เป็น JSON ผ่าน style-dictionary)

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
    HD --> CO["/checkout/{quoteId}<br/>one-page (+ ช่อง Voy Points)"]
    TD2 --> CO
    HD -.->|"เพิ่มลงทริป (V1)"| TP["/trips/{tripId} Trip Plan<br/>(แชร์ได้ จองทั้งชุด)"]
    TD2 -.-> TP
    TP --> CO
    CO --> PAY["จ่ายเงิน (PSP hosted)"]
    PAY --> BK["/booking/{ref} Confirmation + Voucher<br/>(tokenized link — guest เข้าได้)"]
    BK --> ACC["/account/bookings Member Dashboard"]
    ACC --> CXL["ยกเลิก self-service + Refund Tracker"]
    ACC --> PTS["/account/points แต้ม + ประวัติ (MVP)"]
    ACC --> STP["/account/passport Stamp Passport (V1)"]
    ACC --> CRT["/account/creator Creator dashboard (V1)"]
    HOME -.-> CMF["/community Travel Feed (V2)"]
    CMF --> CMP["/community/{postId}"]
    CMF --> CPF["/@{creator} Creator Profile (V2)"]
    HOME -.-> HELP["/help ศูนย์ช่วยเหลือ + LINE OA"]
    HOME -.-> LEGAL["/policy/* privacy · cookies · terms · rewards"]
    VOY(("Voy launcher<br/>ทุกหน้า — FAB")) -.-> HELP
```

**กฎ URL:** ทุก public page เป็น SSR + slug ภาษาอังกฤษ (จังหวัดใช้ชื่อโรมัน: `chiang-mai`) · `/booking/{ref}` ใช้ token ยาวเดาไม่ได้สำหรับ guest · query params ของ search serialize ได้ (แชร์ลิงก์ผลค้นหาได้) · `/trips/{tripId}` แชร์ public แบบ read-only ได้ (มีปุ่ม copy ไปแก้เอง) · `/@{creator}` index ได้ (SEO — F-COM-05)

**ตำแหน่งของ Voy (สำคัญ — กัน UI รก):** launcher เป็น FAB เดี่ยวมุมล่างขวา **เหนือ sticky CTA และไม่ทับ** (offset ตาม token) · ในหน้า checkout/payment ซ่อน launcher (โฟกัสการจ่ายเงิน — Support เข้าจาก header ได้) · เปิดเป็น bottom sheet (มือถือ) / side panel 400px (desktop)

## 3. Key User Flows

### 3.1 Flow หลัก: ค้นหา → จอง → Voucher (โรงแรม)

```mermaid
flowchart TD
    S1[ค้นหา: ปลายทาง + วัน + คน] --> S2[ผลค้นหา all-in price]
    S2 --> S3[Hotel Detail + Rate Matrix]
    S3 --> S4{เลือก Rate Plan}
    S4 --> S5[Checkout: live re-quote]
    S5 --> Q{Quote ผล?}
    Q -- ราคาเดิม --> S6[กรอกข้อมูล 1 หน้า<br/>+ ช่องใช้ Voy Points ถ้าเป็น member]
    Q -- ราคาเปลี่ยน --> PC[Consent: เทียบราคาเก่า/ใหม่<br/>ปุ่ม: ยอมรับ / หาที่อื่น]
    PC -- ยอมรับ --> S6
    PC -- หาที่อื่น --> S2
    Q -- ห้องหมด --> SO[Sold-out: เสนอ 3 ตัวเลือกใกล้เคียง]
    SO --> S2
    S6 --> S7[เลือกช่องทางจ่าย]
    S7 --> P{ผลชำระเงิน}
    P -- สำเร็จ --> C{Supplier confirm?}
    P -- ล้มเหลว/timeout --> PF[แจ้ง: ยังไม่ถูกตัดเงิน<br/>ปุ่ม: ลองใหม่ / เปลี่ยนช่องทาง]
    PF --> S7
    C -- สำเร็จ --> V[Confirmation + Voucher ทันที<br/>+ บรรทัด Points ที่จะได้เมื่อเข้าพักเสร็จ]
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
    A[Member Dashboard → เลือก booking] --> B[หน้านโยบาย: คืนเท่าไร ณ ตอนนี้<br/>เวลาท้องถิ่นโรงแรม + countdown<br/>+ ถ้าใช้ points: แจ้งว่า points คืนเข้าบัญชี]
    B --> C{อยู่ในสิทธิ์?}
    C -- ใช่ --> D[ยืนยันยกเลิก 1 คลิก]
    D --> E[Cancel ที่ Supplier สำเร็จ → CANCELLED<br/>Refund เงิน + คืน points เริ่มอัตโนมัติ BR-CXL-05/06]
    E --> F[Refund Tracker: ยอดเงิน + points + ช่องทาง + SLA]
    C -- เกินสิทธิ์ --> G[ฟอร์มขอความช่วยเหลือ → คิว F-ADM-04<br/>แจ้งตรงๆ ว่าได้คืนเท่าไรตามเงื่อนไข]
```

### 3.4 Flow Affiliate / Creator (V1 — สรุป UX, สเปกเต็ม PRD §15)

**เส้นทาง creator มืออาชีพ (เดิม):** สมัคร (`/partners`) → รออนุมัติ → dashboard → สร้างลิงก์ ≤ 3 คลิก → รายได้ขึ้น near-real-time พร้อมสถานะ pending/confirmed/paid ที่อธิบายตัวเอง

**เส้นทาง member → creator (V3 — F-AFF-06):** ใน member dashboard การ์ด "แชร์ทริปให้เพื่อน ได้ส่วนแบ่งจริง" → กด "เปิดโหมด Creator" → ยอมรับ ToS (สรุป ≤ 5 bullet + ลิงก์ฉบับเต็ม) → ได้ ref code ทันที → ทุกปุ่มแชร์ (voucher/Stamp/Trip Plan) ติด ref อัตโนมัติ → การ์ดรายได้โผล่ใน dashboard · เมื่อยอดสะสมถึง 500 บาทครั้งแรก → ฟอร์ม KYC (อธิบายเหตุผล: "กฎหมายภาษีต้องใช้") → payout ปกติ · **Commission Tier**: หน้าเดียวแสดง tier ปัจจุบัน + เกณฑ์ถัดไปเป็นตัวเลขจริง — ไม่มี gauge เร้าอารมณ์

### 3.5 Catalog ของ Error/Edge States (บังคับมีครบก่อน launch)

| State | หน้าจอ/พฤติกรรม |
|-------|------------------|
| Supplier ล่มตอนค้นหา | แสดงผลจาก cache + ป้าย "ราคาอัปเดตล่าสุด {เวลา}" — ไม่ใช่หน้าขาว |
| Supplier ล่มตอน quote | "โรงแรมนี้ตอบช้าผิดปกติ" + ปุ่มลองใหม่ + ตัวเลือกใกล้เคียง |
| ราคาเปลี่ยนตอน re-quote | Consent screen เทียบราคา (3.1) — บันทึก consent ลง booking |
| ห้อง/รอบหมดตอน quote | Sold-out recovery: 3 ตัวเลือกใกล้เคียง |
| จ่ายไม่ผ่าน / 3DS fail | "ยังไม่ถูกตัดเงิน" + ลองใหม่/เปลี่ยนช่องทาง |
| PromptPay QR หมดอายุ | สร้าง QR ใหม่ได้ 1 คลิก (re-quote ก่อนถ้า quote หมดอายุ) |
| Quote หมดอายุระหว่างกรอกฟอร์ม | re-quote อัตโนมัติเงียบๆ ถ้าราคาเดิม — ถ้าเปลี่ยน แสดง consent ก่อนจ่ายเสมอ |
| Confirm ล้มเหลวหลังจ่าย | หน้า CONFIRMING → saga (3.1) — ห้ามเงียบ |
| เน็ตหลุดกลาง checkout | ฟอร์ม persist ใน local storage — กลับมาแล้วข้อมูลไม่หาย |
| ผลค้นหาว่างเปล่า | แนะนำ: คลายฟิลเตอร์ / ขยับวัน / ปลายทางใกล้เคียง |
| **(V3) Voy ตอบไม่ได้/ไม่มีข้อมูล** | "เรื่องนี้ Voy ยังตอบไม่ได้" + ปุ่ม "คุยกับคน" (handoff พร้อม context) + ลิงก์ FAQ — **ห้ามเดา ห้ามวน** (BR-AI-02/03) |
| **(V3) AI ล่ม/เกิน cost cap** | Launcher แสดงสถานะ "Voy พักชั่วคราว" → กดแล้วได้ FAQ + ช่องทางติดต่อคน · funnel ปกติไม่กระทบ (NFR-10) |
| **(V3) Handoff นอกเวลาทำการ** | แจ้งเวลาคาดตอบจริง + ฟอร์มทิ้งเรื่อง + ตัวเลือก LINE OA — ไม่หลอกว่า "เดี๋ยวมีคนมาตอบ" |
| **(V3) Points ไม่พอ/ต่ำกว่าขั้นต่ำ** | ช่อง points แสดง "มี 80 — ใช้ได้เมื่อถึง 100" — ไม่ block checkout |
| **(V3) Points จะหมดอายุระหว่าง pending booking** | แจ้งใน checkout ว่าแต้มล็อตไหนจะถูกใช้ (FIFO) — ไม่มี surprise |
| **(V3) Trip Plan: บางชิ้น sold-out ตอน quote รวม** | กระดานไฮไลต์ชิ้นที่หลุด + ตัวเลือก: หาตัวแทน (ใกล้เคียง 3 ชิ้น) / ตัดออก / ยกเลิกทั้งหมด — ราคารวมอัปเดตสด (BR-TRP-02) |
| **(V3) โพสต์ถูกซ่อน/ถูก report** | เจ้าของเห็นสถานะ + เหตุผลหมวด + ช่องทางอุทธรณ์ — ไม่หายเงียบ |
| **(V3.1) โรงแรมหาการจองไม่เจอ/ห้องไม่ตรงปก หน้างาน** | ปุ่ม "แจ้งปัญหา/SOS" ในหน้า voucher → `DisruptionReport` (ถ่ายรูป/พิกัด) → Voy crisis → คนจริง <60 วิ + คืนเงิน/จองใหม่ทันที (F-GRT-03/F-AI-08) — **ไม่บอกให้ลูกค้าไปคุยกับโรงแรมเอง** |
| **(V3.1) เช็คอินสำเร็จ** | สแกน QR ที่ property หรือ supplier ยืนยัน → voucher เปลี่ยนเป็น "เช็คอินแล้ว" + แจ้งว่าเงินถูกปล่อยให้ที่พัก (โปร่งใส) |
| **(V3.1) Local QR หมดอายุ/จ่ายผ่านเครือข่ายต่างประเทศ** | สร้าง QR ใหม่ 1 คลิก · แสดงยอด THB ชัดเจน + ป้าย "ไม่มีค่าแปลงสกุล" (True Price) — ถ้า rail ใดล่ม fallback เป็นบัตร/PromptPay |
| **(V3.1) Disruption ระหว่างปิดเคส (รอ ops)** | แสดง timeline เคส + SLA + ตัวเลือกชั่วคราว (จองที่ใหม่ทันที / รอคืนเงิน) — ไม่ทิ้งลูกค้าค้าง |

### 3.6 Flow นักท่องเที่ยวต่างชาติ — corridor (V2, persona Wei)

เปิดเว็บครั้งแรก → ตรวจ `Accept-Language` เสนอภาษา (ไม่บังคับเปลี่ยน) → ค้นหาด้วยภาษาตัวเอง ("清迈" เจอเชียงใหม่) → product page: นโยบาย render เป็นภาษาผู้ใช้แบบแม่นยำ, รีวิวแปลอัตโนมัติ + toggle ต้นฉบับ, ราคา ฿ + "(≈ ¥620)" → จ่ายด้วย Alipay+/UnionPay (V1) → Voucher 2 ภาษา + ปุ่ม "ยื่นให้พนักงานดู" เปิด Communication Card เต็มจอ → ทั้งคู่ cache offline (PWA) · **V3 เพิ่ม: Wei ถาม Voy เป็นภาษาจีนได้ทุกขั้น — Voy ตอบภาษาจีนโดยอ้าง structured data ชุดเดียวกัน + handoff ไปคิวภาษาจีน (เมื่อเปิด corridor)**

### 3.7 Flow Voy Support Bot + Human Handoff (V3 — MVP)

```mermaid
flowchart TD
    A[ผู้ใช้เปิด Voy จาก FAB/help] --> B["Voy แนะนำตัว: ป้าย AI ชัด<br/>+ suggestion chips: สถานะการจอง · นโยบายยกเลิก · วิธีจ่ายเงิน"]
    B --> C{ประเภทคำถาม}
    C -- "สถานะ booking" --> D{ระบุตัวได้?}
    D -- login แล้ว --> E[แสดง BookingTimeline ของ booking จริง]
    D -- guest --> F[ขอ booking ref + email/เบอร์ → verify → แสดง]
    C -- "นโยบาย/เงื่อนไข" --> G["ส่ง PolicyCard ที่ render จาก structured data<br/>(component เดียวกับหน้า product — ผิดไม่ได้)"]
    C -- "คำถามทั่วไป/FAQ" --> H[ตอบจาก knowledge ที่ ops ดูแล F-ADM-15]
    C -- นอกขอบเขต/ไม่มีข้อมูล --> I["'เรื่องนี้ Voy ยังตอบไม่ได้'<br/>+ เสนอ handoff ทันที"]
    E & F & G & H --> J{ผู้ใช้พอใจ?}
    J -- ใช่ --> K[จบ + ขอ CSAT 1 แตะ M-17]
    J -- ถามต่อ/ไม่ตรง --> L{ตอบไม่ตรง ≥ 2 ครั้ง?}
    L -- ยัง --> C
    L -- ใช่ --> I
    I --> M["Human Handoff: ส่ง transcript + booking context<br/>เวลาทำการ: คิว < 5 นาที / นอกเวลา: แจ้งเวลาคาด + LINE OA"]
    M --> N[คนรับช่วงต่อ — ลูกค้าไม่ต้องเล่าซ้ำ]
```

**กฎ UI ของแชท:** streaming ทุกคำตอบ (first token < 2s — NFR-10) · ปุ่ม "คุยกับคน" ตรึงใน header ของ panel ตลอดเวลา · การ์ดที่ Voy ส่ง (booking/policy/price) = component จริงของระบบ กดไปหน้าจริงได้ · history ของ session ค้างไว้เมื่อปิด/เปิด panel

### 3.8 Flow Voy Concierge → Trip Plan → จองทั้งชุด (V1)

ผู้ใช้พิมพ์โจทย์ ("ทะเลใกล้กรุงเทพ งบหมื่นนึง ศุกร์-อาทิตย์ 2 คน") → Voy ถามเฉพาะที่ขาดจริง (≤ 2 คำถาม) → เรียก search/quote API → เสนอ 2–3 ตัวเลือกเป็น `ResultCard` จริง (ราคา all-in) → ผู้ใช้เลือก/ถามเทียบ → Voy ประกอบ **Trip Plan** (โรงแรม + ทัวร์ที่เข้ากัน) → ผู้ใช้เปิดกระดาน `/trips/{id}` แก้เองได้ทุกชิ้น → กด "จองทั้งทริป" → quote ทุกชิ้นพร้อมกัน → checkout ปกติหน้าเดียว (1 Booking หลาย Booking Item) → จ่าย → confirm ราย item + voucher รวม · **Voy ไม่มีปุ่มจ่ายในแชท — ปลายทางคือ checkout ปกติเสมอ (BR-AI-04)**

### 3.9 Flow Points earn/burn (V3 — MVP)

**Earn:** จ่ายสำเร็จ → หน้า confirmation มีบรรทัด "จะได้รับ 45 Points (฿45) เมื่อเข้าพักเสร็จ" → booking COMPLETED → notification "ได้รับ 45 Points แล้ว" → balance ใน dashboard อัปเดต (pending → available แสดงแยกชัด)
**Burn:** ใน checkout (member ที่มีแต้ม ≥ 100) เห็นบรรทัด "ใช้ Voy Points — มี 450 (฿450)" → แตะ → เลือกจำนวน (slider/preset: ทั้งหมด/ครึ่ง/กำหนดเอง — สูงสุด 50% ของยอด) → PriceBreakdown แสดงบรรทัด "ส่วนลด Voy Points −฿300" → ยอดบนปุ่มจ่ายอัปเดต — **opt-in เสมอ ไม่ auto-apply (UX-PR-04)**

### 3.10 Flow แชร์ + Community (V1 Share Card → V2 Feed)

จาก voucher/Stamp/Trip Plan → ปุ่มแชร์ → `ShareCardGenerator`: เลือก layout (รูปเด่น/แสตมป์/แผนทริป) → ได้รูปการ์ด + ลิงก์ (creator = ติด ref + ป้าย disclosure) → แชร์ออก LINE/IG/TikTok · **V2:** ปุ่ม "โพสต์ลง Community" จาก trip ที่ COMPLETED → composer: รูป ≤ 10 + ข้อความ + tag product จากทริปตัวเอง → โพสต์แรกแจ้ง "รอตรวจก่อนเผยแพร่ ({SLA})" → เผยแพร่ → like/comment/follow → report flow ตาม F-COM-04

### 3.11 Flow Asiavoy Guarantee — เช็คอิน + Disruption (V3.1)

```mermaid
flowchart TD
    PAY[จ่ายเงิน — เงินถูกถือ FUNDS_HELD] --> ARV[ถึงที่พัก/จุดบริการ]
    ARV --> CK{เช็คอินสำเร็จ?}
    CK -- ใช่ (supplier ยืนยัน/สแกน QR) --> OK[Voucher: ✓ เช็คอินแล้ว<br/>เงินถูกปล่อยให้ที่พัก โปร่งใส]
    CK -- ปัญหา (หาการจองไม่เจอ/ห้องไม่ตรงปก) --> RPT[ปุ่ม 'แจ้งปัญหา' บน voucher<br/>DisruptionReport: ถ่ายรูป+พิกัด]
    RPT --> SOS[Voy crisis → Travel SOS<br/>คนจริง <60 วิ ในภาษาลูกค้า]
    SOS --> RES{ทางออก}
    RES -- จองที่ใหม่ระดับเดียวกัน --> NEW[ยืนยันที่ใหม่ทันที<br/>เราจัดการ — ลูกค้าไม่ต้องคุย supplier เอง]
    RES -- คืนเงินเต็ม --> RF[คืนเงินทันที เพราะเงินยังอยู่กับเรา<br/>+ คืน Points ถ้าใช้]
```

**กฎ:** ระหว่าง disruption ลูกค้าเห็น "เรากำลังจัดการให้" + ตัวเลือกที่พาไปต่อเสมอ — **ห้ามให้ลูกค้าไปตามเรื่องกับ supplier เอง** (นี่คือ anti-RP-1 ตัวจริง) · เงินถูกปล่อยให้ที่พักก็ต่อเมื่อเช็คอินจริง และระบบสื่อสารเรื่องนี้ตรงไปตรงมา (สร้างความเชื่อใจ)

### 3.12 Flow Travel SOS (V3.1)

ปุ่ม **SOS** ตรึงในหน้า booking/voucher ระหว่างเดินทาง (ไม่ใช่ซ่อนใน help) → กด → Voy ถามสั้นๆ ว่าเรื่องอะไร → ถ้าเข้าเกณฑ์ crisis (เช็คอินไม่ได้/ตกค้าง/ความปลอดภัย) → **ข้าม bot loop ทันที** เชื่อมคนจริงในภาษา corridor < 60 วินาที พร้อม context ครบ (booking + ตำแหน่ง) → คนมีอำนาจคืนเงิน/จองใหม่เลย · นอกเวลาทำการ corridor: แจ้งเวลาคาด + ช่องทางฉุกเฉิน (ไม่หลอกว่ามีคนตอบทันที)

### 3.13 Flow Local QR — Pay Like a Local (V3.1)

ลูกค้า corridor มาเลย์/อินเดีย/จีน เห็นวิธีจ่ายของบ้านตัวเอง (DuitNow/UPI/Alipay+) ใน `PaymentMethodSelector` → เลือก → `LocalQRPay`: QR + **ยอด THB ชัดเจน + ป้าย "ราคานี้คือราคาที่จ่าย ไม่มีค่าแปลงสกุล"** (True Price — แก้ RP-4) → สแกนด้วยแอปธนาคารบ้านตัวเอง → auto-detect จ่ายสำเร็จ (เหมือน PromptPay) · ไม่มีค่าธรรมเนียม/อัตราโผล่หน้าสุดท้าย

## 4. Page-Level Wireframe Specs (text anatomy, มือถือ 390px ก่อน)

**หน้าแรก** — search box ใหญ่กลางจอ (tab: โรงแรม/ทัวร์) → quick destination chips → โปรโมหนึ่งช่อง (UX-PR-03) → trust strip (เลขใบอนุญาต, DBD badge, "ราคาไม่มีบวกเพิ่ม") → **(V2 ระบบ) แถว community highlight 1 แถว (โพสต์เด่น 3 ใบ — ไม่ใช่ feed ทั้งแผง)** — ไม่มี carousel แบนเนอร์ซ้อนกัน · Voy FAB มุมล่างขวา

**Result Card (โรงแรม)** — รูป 16:9 → ชื่อ + ดาว → ย่าน + ระยะจากจุดสนใจ → คะแนนรีวิว (จำนวนรีวิวจริง) → `ScarcityBadge` (เฉพาะเงื่อนไข BR-ALT-04) → **PriceTag all-in** + "รวมภาษีแล้ว" + ราคา refundable ถูกสุดถ้าต่างจากราคาโชว์ (P-19) → **(V1) ปุ่มรอง "เพิ่มลงทริป"** (icon — ไม่แย่ง CTA หลัก)

**Rate Matrix (หน้าโรงแรม)** — group ตามประเภทห้อง (รูป + ขนาด + เตียง + วิว) → ใต้ห้องแต่ละประเภท: rate rows ⟨badge ยกเลิกฟรีถึง {วัน} เวลาโรงแรม 🟢 / ไม่คืนเงิน ⚪ + 🍳 อาหารเช้า⟩ ⟨PriceTag⟩ ⟨ปุ่มจอง⟩ — เรียง: refundable ก่อนเมื่อราคาต่างกัน < 15% · **(V1) AI Review Summary อยู่เหนือรีวิว: กล่องเดียว + ป้าย "สรุปโดย AI จากรีวิว {N} รายการ" + ลิงก์อ่านรีวิวจริง**

**Checkout (หน้าเดียว)** — สรุปรายการ (แก้วัน/คนได้โดยไม่หลุดหน้า) → ผู้เข้าพัก: ชื่อโรมัน (hint: "ตามพาสปอร์ต/บัตร") → ติดต่อ: มือถือ + email → ใบกำกับภาษี (collapsed, opt-in) → คูปอง (collapsed) → **Voy Points (member, collapsed): balance + slider + มูลค่าบาทตรงตัว (3.9)** → PriceBreakdown เต็ม (รวมบรรทัดส่วนลด points ถ้าใช้) → **EarnPreview 1 บรรทัด: "จองนี้ได้ {N} Points = ฿{N}"** → ช่องทางจ่าย → ปุ่มเดียว: "ยืนยันและชำระเงิน ฿X,XXX" → ใต้ปุ่ม: นโยบายยกเลิกย่อ 1 บรรทัด + ลิงก์ privacy · **ไม่มี Voy FAB ในหน้านี้**

**หน้า PromptPay QR** — QR ใหญ่กลางจอ + ยอดเงิน → countdown 15:00 → "เปิดแอปธนาคารแล้วสแกน" → สถานะ polling อัตโนมัติ (ห้ามให้ลูกค้ากด "ฉันจ่ายแล้ว" เอง) → ปุ่มบันทึก QR

**Voucher** — สถานะใหญ่ชัด: ✓ ยืนยันแล้ว → เลขยืนยันของโรงแรม/operator (ตัวใหญ่ copy ได้) → QR (ทัวร์) → วัน-เวลา + แผนที่ → เบอร์โรงแรมกดโทรได้ → นโยบายยกเลิก + countdown → เลขใบอนุญาตนำเที่ยว → ปุ่ม: เพิ่มลงปฏิทิน / แชร์ (Share Card) / Communication Card / PDF — ทั้งหน้า cache offline

**Refund Tracker** — timeline 4 ขั้น: ยกเลิกแล้ว → Supplier ยืนยัน → ส่งคืนผ่าน {ช่องทาง} → ถึงบัญชี (สถานะปัจจุบัน + วันที่คาด) + บรรทัดคืน points ถ้ามี — anti-P-06 ตัวจริง

**Voy Chat Panel (V3)** — header: "Voy" + `AIBadge` + ปุ่ม "คุยกับคน" ตรึงขวา → ข้อความ streaming → suggestion chips ตามบริบทหน้า (อยู่หน้าโรงแรม = "นโยบายยกเลิกห้องนี้?") → การ์ด interactive (booking/policy/result) กดไปหน้าจริงได้ → input + ปุ่มเสียง (V2) → footer: "Voy ตอบจากข้อมูลจริงของระบบ · อ่านวิธีใช้ข้อมูล"

**Stamp Passport (V1)** — header: จำนวนแสตมป์ + จังหวัดที่ไปแล้ว/77 → grid แสตมป์ (ได้แล้ว = สี, ยังไม่ได้ = โครงเทา — ไม่มี CTA "ไปเก็บเลย!" เร้าซื้อ) → แตะแสตมป์ = ทริปที่เกี่ยว → ปุ่มแชร์เป็นการ์ด · ใต้สุด: กติกา 3 bullet ("ได้จากการเดินทางจริงเท่านั้น")

**Points หน้า /account/points (MVP)** — บนสุด: balance ใหญ่ "450 Points = ฿450" + แยก pending → ตาราง ledger (วันที่ / รายการ / +− / หมดอายุ) → กติกาโปรแกรม ≤ 5 bullet บนหน้าเดียวกัน (UX-PR-10) → บรรทัดแต้มใกล้หมดอายุ (ถ้ามี) ขึ้นบนสุดพร้อมวันที่ชัด

**Travel Feed (V2)** — list การ์ดโพสต์: รูป → ชื่อ+badge "เดินทางจริง {เดือน ปี}" → ข้อความ (ตัดที่ 4 บรรทัด) → product chip ที่ tag (ราคาเริ่มต้น all-in) → like/comment/share → report ใน overflow menu · filter ตามจังหวัด · composer FAB เฉพาะคนที่มีทริป COMPLETED · **ไม่มี infinite-scroll แบบ autoplay วิดีโอ — โหลดทีละหน้า**

**Trip Plan Board (V1)** — header: ชื่อทริป + วันที่ + ผู้เดินทาง + **ราคารวม all-in (timestamp "อัปเดต {เวลา}")** → รายการต่อวัน: การ์ดชิ้น (โรงแรม/ทัวร์ → V2: transfer/ร้านอาหาร) ลาก-สลับ/ลบได้ → แผนที่รวมพับได้ → แถบ Voy ช่วยร่าง (V1 — F-TRP-02) → ปุ่มหลัก: "จองทั้งทริป ฿X,XXX" → รอง: แชร์ · บรรทัดเลขใบอนุญาตนำเที่ยว (BR-TRP-05)

## 5. Content & Microcopy Guidelines

- **เสียงของแบรนด์ (ไทย):** เพื่อนที่รู้เรื่องการเดินทาง — สุภาพ ตรงไปตรงมา ไม่ขายของเกินจริง ไม่ใช้คำสั่ง · ละสรรพนามได้ตามธรรมชาติภาษาไทย · ไม่ใช้ "ค่ะ/ครับ" ใน UI (ใช้ในแชทซัพพอร์ต*คน*เท่านั้น)
- **เสียงของ Voy (V3):** เหมือนแบรนด์แต่กระชับกว่า · ไม่ใช้ "ค่ะ/ครับ" (Voy ไม่ใช่คน — ความเป็นกันเองมาจากความช่วยได้จริง ไม่ใช่การเลียนแบบคน) · ยอมรับตรงๆ เมื่อไม่รู้: "เรื่องนี้ Voy ยังตอบไม่ได้ — ให้ต่อสายทีมงานไหม" · ไม่ขายของ: Voy เสนอตัวเลือกพร้อมเหตุผล ไม่ push ("ตัวนี้คุ้มสุดเพราะ X" ได้ / "รีบจองเลย!" ไม่ได้ — UX-PR-02 ครอบ AI ด้วย)
- **สูตร error 3 ส่วน:** `เกิดอะไร` + `เพราะอะไร (ถ้ารู้)` + `ทำอะไรต่อ` — ตัวอย่าง: "ยังไม่สามารถยืนยันห้องกับโรงแรมได้ — ระบบของโรงแรมตอบช้ากว่าปกติ เราจะอัปเดตภายใน 30 นาที และถ้าไม่สำเร็จจะคืนเงินเต็มจำนวนอัตโนมัติ"
- **ห้ามพูด:** "ขออภัยในความไม่สะดวก" ลอยๆ, "เกิดข้อผิดพลาด (Error 500)", urgency words ("รีบจองด่วน!") — รวมถึงในคำตอบของ Voy
- **ภาษาของ rewards (V3):** พูดมูลค่าเป็นบาทเสมอ ("450 Points = ฿450" ไม่ใช่ "450 คะแนนสุดคุ้ม!") · หมดอายุบอกวันที่จริง ("หมดอายุ 14 ส.ค. 2570" ไม่ใช่ "รีบใช้ก่อนหมด!") · ไม่ใช้คำว่า เหรียญ/coin/cash
- **วันที่:** ย่อ "ศ. 14 ส.ค. 2569" · เต็ม "วันศุกร์ที่ 14 สิงหาคม 2569" · EN: "Fri, 14 Aug 2026" — formatter กลางตัวเดียว (C-LOC-01/02)
- **เงิน:** "฿1,290" ในการ์ด/ปุ่ม · "1,290 บาท" ในประโยค · ไม่มีทศนิยม .00 · EN: "฿1,290 (~$36)" เมื่อเปิด currency hint
- **Multi-language (V2):** ห้ามแปลเครื่องโดยไม่ review สำหรับ funnel หลัก · เนื้อหา MT ติดป้าย "แปลอัตโนมัติ" เสมอ · ศัพท์ยึด glossary ต่อภาษา · ภาษาใน UI ไม่ผสมสองภาษาในประโยคเดียว ยกเว้นชื่อเฉพาะ

## 6. Trust & Transparency Framework

| กลไก | สเปก |
|-------|------|
| Price breakdown มาตรฐาน | ทุกจุดราคา expand ได้: ราคาห้อง/ทัวร์ + ภาษีและค่าธรรมเนียม (+ บรรทัดส่วนลด coupon/points) = ยอดจ่าย — ไม่มี "service fee" โผล่ทีหลัง |
| Policy ก่อนตัดสินใจ | นโยบายยกเลิก render ภาษาคน (BR-CXL-01) **ก่อน**กดเลือก rate — ทั้งบนหน้า product และในคำตอบ Voy (component เดียวกัน) |
| Review authenticity | เฉพาะ verified booking + ป้าย "เข้าพักจริง {เดือน ปี}" · AI Review Summary ติดป้าย + trace กลับรีวิวจริงได้ (F-AI-03) |
| Sort โปร่งใส | ป้าย "เรียงตามความคุ้มค่า" กดดูคำอธิบายสูตรได้ (P-12) · เกณฑ์เรียง feed ก็เปิดเผยเช่นกัน (F-COM-02) |
| **AI โปร่งใส (V3)** | ทุกคำตอบของ Voy มาจากระบบจริง — footer แชทอธิบายแหล่งข้อมูล + ลิงก์นโยบาย AI (C-AI-01) · เนื้อหาที่ AI สร้าง (summary/listing) ติดป้ายเสมอ (C-AI-05) |
| **Rewards โปร่งใส (V3)** | กติกา points/tier/stamps ทั้งหมดอยู่หน้า `/policy/rewards` เดียว อ่านจบ < 1 นาที · เปลี่ยนกติกาแจ้งล่วงหน้า ≥ 30 วัน (BR-PTS-04) |
| **Asiavoy Guarantee (V3.1)** | `GuaranteeBadge` ที่ product/checkout/voucher: "เงินของคุณปลอดภัยจนกว่าจะเช็คอิน — มีปัญหาเราคืนเงิน/จองใหม่ให้ทันที" + ลิงก์อธิบายเป็นภาษาคน · **ไม่ใช้คำว่า "ประกัน"** (BR-GRT-04) — เป็นคำสัญญาบริการที่วัดได้ (M-23) |
| **True Price (V3.1)** | จุดจ่ายเงินที่เป็น Local QR ติดป้าย "ราคานี้คือราคาที่จ่าย ไม่มีค่าแปลงสกุล" — แก้ RP-4 ตรงๆ |
| Trust strip | Footer ทุกหน้า: เลขใบอนุญาตนำเที่ยว + DBD Registered + ช่องทางติดต่อจริง (C-LIC-03, C-REG-02) |
| สัญญาที่วัดได้ | หน้า "ทำไมต้องเรา": แสดง M-05/M-06/M-07 ตัวจริง (เมื่อมีข้อมูลพอ) |

## 7. Mobile-First, Performance & SEO

- **Thumb zone:** CTA หลักตรึงล่างจอ (sticky) ทุก funnel page · ระยะกด ≥ 44px (NFR-06) · Voy FAB ไม่ทับ CTA (ตำแหน่ง token กลาง)
- **LINE in-app browser (Webview) — ทดสอบบังคับทุก release:** redirect 3DS/PSP อาจเปิด external browser → checkout ต้อง resume ได้จาก `/booking/{ref}` token, ห้ามพึ่ง popup
- **Skeleton ทุกจุดรอ:** ผลค้นหา (การ์ดโครง), quote (แถบราคา "กำลังเช็คราคาล่าสุดกับโรงแรม..."), คำตอบ Voy (streaming — ไม่มี spinner ค้าง)
- **รูป:** AVIF/WebP + lazy load + LQIP blur — งบ NFR-11

### 7.1 Performance Budgets (V3 — เป็น CI gate ตั้งแต่ Phase 1)

| Budget | เป้า (มือถือ 4G, อุปกรณ์กลางตลาด) | วิธีบังคับ |
|--------|--------------------------------------|-------------|
| LCP | < 2.5s ทุกหน้า public/funnel | Lighthouse CI ต่อ PR + field data (CrUX/RUM) รายสัปดาห์ |
| INP | < 200ms | RUM + ทดสอบ interaction หลัก (เปิด filter, เลือกวัน) |
| CLS | < 0.1 | ทุกภาพ/ad-slot/banner กำหนดขนาดล่วงหน้า — ไม่มี layout shift จากของโหลดช้า |
| JS เริ่มต้น (gz) | < 200KB หน้า funnel · < 250KB หน้าอื่น | bundle analyzer ใน CI — เกิน = build fail · Voy panel, map, feed = dynamic import ทั้งหมด |
| รูป hero | < 120KB (AVIF) | image pipeline บังคับผ่าน CDN resize |
| ฟอนต์ | subset ไทย+ละติน, `font-display: swap`, preload เฉพาะ weight ที่ใช้จริง (≤ 3 weights) | build-time subsetting |
| Autocomplete | ผลแรก < 300ms (F-CORE-01) | วัดที่ API + debounce 150ms |
| TTFB หน้า SSR | < 600ms (cache hit ที่ CDN/ISR) | ISR + edge cache ตาม ADR-12 |

**กติกาคุมน้ำหนักระยะยาว:** third-party script ต้องผ่าน review (งบรวม third-party < 50KB) · ทุก dependency ใหม่บน frontend แสดง cost ใน PR · กราฟ budget ขึ้น dashboard ทีมทุก sprint

### 7.2 SEO Architecture (V3 — ขยายจาก NFR-05)

- **Rendering:** ทุกหน้า public = SSR/ISR (Next.js) — ไม่มีหน้า SEO ที่ render ฝั่ง client · ISR revalidate ตาม content freshness (destination 24 ชม., product 1 ชม.)
- **Structured data:** `Hotel`/`Product`+`Offer` (ราคา all-in จริง), `BreadcrumbList`, `FAQPage` (จาก structured policy — สร้างอัตโนมัติ ไม่เขียนมือ), `AggregateRating` (เฉพาะรีวิว verified), V2: `Person` (creator profile), `SocialMediaPosting` (community)
- **hreflang + slug ต่อ locale:** `/hotels/chiang-mai` ↔ `/zh/hotels/chiang-mai` — ภาษาจีน/ญี่ปุ่น/เกาหลีคือ SEO surface ใหม่ทั้งแผงเมื่อเปิด corridor (ADR-06)
- **Internal linking clusters:** destination hub (จังหวัด) → ย่าน → property/tour → community posts ของจังหวัดนั้น (V2) — ทุก hub มีลิงก์ลง ≥ 10 และลิงก์ขวาง ≥ 3 · breadcrumb ทุกหน้า
- **UGC เป็น SEO asset (V2):** Community Post/Creator Profile = หน้า indexable ที่สดและยาวหาง ("รีวิวเที่ยวเชียงใหม่ 3 วัน") — เนื้อหาจริงจากคนจริง คือสิ่งที่ search engine ให้คุณค่าและคู่แข่งซื้อไม่ได้ · canonical ชัดเจน กัน duplicate กับหน้า product
- **Technical hygiene:** sitemap แยกตาม type อัปเดตอัตโนมัติ · meta/OG ต่อหน้า (ราคาเริ่มต้นจริงใน description) · 404/redirect policy · robots ปิดหน้า checkout/account · Core Web Vitals คือ ranking input — งบ §7.1 จึงเป็นงาน SEO ด้วย
- **ห้าม:** doorway pages, เนื้อหา AI ปั๊มลง index โดยไม่ผ่าน review (C-AI-05), keyword stuffing ใน microcopy

### 7.3 Mobile App Path (V3 — D-19, สรุป UX side · เทคนิคดู ADR-20)

| ขั้น | Phase | สิ่งที่ผู้ใช้ได้ | งานฝั่ง design |
|------|-------|------------------|----------------|
| 1. Responsive web | MVP | ทุกอย่างบนมือถือ 390px-first + offline voucher (PWA-lite) | design system §1.1 = มาตรฐานเดียว |
| 2. PWA เต็มรูป | V1 | ติดตั้งหน้า home screen, web push (แจ้ง voucher/points/refund), offline: voucher + Communication Card + Trip Plan ล่าสุด | App shell pattern: bottom nav 5 ช่อง (หน้าแรก/ทริปของฉัน/Voy/Community¹/บัญชี) — ¹V2 · install prompt แสดงหลังจองสำเร็จครั้งแรก (จุดที่ความผูกพันสูงสุด — ไม่ใช่ popup ตอนเข้าเว็บ) |
| 3. React Native app | V2+ | native app (iOS/Android): push เต็มรูป, แชร์ระบบ, ประสิทธิภาพ list ยาว | ใช้ design tokens ชุดเดียว (export JSON) + screen map เดียวกับ PWA — ไม่ออกแบบใหม่ ออกแบบครั้งเดียวใช้สองที่ |

**กฎที่คงเดิมทุกขั้น:** ราคา web = PWA = app (NFR-09) · ไม่มี nag บังคับโหลดแอป (P-09) — install prompt เสนอครั้งเดียวหลังจองสำเร็จ ปฏิเสธแล้วเงียบ

## 8. Accessibility Baseline (subset WCAG 2.1 AA — NFR-06)

Contrast ≥ 4.5:1 (เช็คกับฟอนต์ไทยจริง) · focus ring มองเห็นทุก interactive element · ฟอร์มทุกช่องมี `<label>` จริง + error ผูกกับช่อง (`aria-describedby`) · DatePicker/Map ใช้คีย์บอร์ดได้ + มีทางเลือก list view · ฟอนต์ไทยอ่านง่ายที่ 16px ขึ้นไป (IBM Plex Sans Thai — ล็อกใน §1.1) · ไม่ใช้สีเดียวสื่อความหมาย (badge มี icon+text เสมอ) · **(V3) แชท Voy: ประกาศข้อความใหม่ผ่าน `aria-live=polite`, ปิด animation เมื่อ `prefers-reduced-motion`, ทุก suggestion chip เป็นปุ่มจริง focus ได้ · การ์ดแชร์/แสตมป์มี alt text อัตโนมัติ**

## 9. Component Inventory (backlog ของ design system)

| กลุ่ม | Components |
|-------|------------|
| Search & Discovery | `SearchBox` (autocomplete TH/EN), `DateRangePicker` (พ.ศ./ค.ศ.), `OccupancyPicker`, `PaxTierPicker`, `FilterSheet`, `SortSelect`, `ResultCard` (hotel/tour), `MapView` + `PricePin`, `DestinationChip`, `ScarcityBadge` |
| Pricing & Trust | `PriceTag` (all-in — component เดียวทั้งระบบ), `PriceBreakdown` (+บรรทัด points), `RateBadge`, `RateMatrix`, `PolicyCard` (+countdown), `TrustStrip`, `SortExplainer`, `CurrencyApprox` |
| Checkout & Payment | `CheckoutSummary`, `GuestForm` (ชื่อโรมัน), `TaxInvoiceFields`, `CouponField`, `PaymentMethodSelector`, `PromptPayQR` (countdown+polling), `PriceChangeConsent`, `StickyCTA` |
| Post-booking | `VoucherCard` (+QR), `BookingTimeline`, `RefundTracker`, `CancelFlow`, `ClaimBookingForm` |
| System | `SkeletonLoader`, `EmptyState`, `ErrorState` (สูตร 3 ส่วน), `Toast`, `LanguageSwitcher`, `ConsentBanner`, `LineCTA` |
| Affiliate / Creator (V1) | `AffiliateSignupForm` (KYC), `EarningsCard` (pending/confirmed/paid), `LinkGenerator`, `ConversionTable`, `PayoutHistory` (+50 ทวิ), **(V3)** `CreatorActivateCard` (1-click), `CommissionTierCard` (tier + เกณฑ์ตัวเลขจริง) |
| Corridor (V2) | `CommunicationCard` (2 ภาษา, offline), `BilingualVoucher`, `TranslatedBadge`, `ReviewTranslateToggle`, `LocaleSuggestBanner` |
| **Voy AI (V3)** | `VoyLauncher` (FAB — ตำแหน่ง token), `VoyChatPanel` (streaming + history), `AIBadge`, `SuggestionChips`, `HandoffButton` (+สถานะ SLA), `HandoffContextCard` (ฝั่ง ops), `AIReviewSummary` (+ป้าย+trace), `AIKillSwitchBanner` ("Voy พักชั่วคราว") |
| **Honest Rewards (V3)** | `PointsBalance` (คู่มูลค่าบาท), `EarnPreview` (1 บรรทัดใน checkout), `PointsRedeemField` (slider/preset), `PointsLedgerTable`, `ExpiryNotice`, `StampCard`, `StampPassportGrid`, `TierBadge`, `TierProgressCard` (ตัวเลขจริง) |
| **Community (V3 — V2 ระบบ)** | `PostComposer` (จาก trip COMPLETED), `FeedCard` (+badge เดินทางจริง), `VerifiedTripBadge`, `LikeButton`, `CommentThread`, `FollowButton`, `ReportSheet`, `DisclosureTag` ("ลิงก์รับค่าแนะนำ"), `ShareCardGenerator`, `CreatorProfileHeader` |
| **Trip Builder (V3 — V1 ระบบ)** | `TripPlanBoard` (ลาก-วาง), `TripItemCard` (ต่อ vertical), `TripTotalBar` (ราคารวม + timestamp), `TripMapOverview`, `TripShareSheet`, `PartialSoldoutResolver` (BR-TRP-02) |
| **Admin เพิ่ม (V3)** | `ModerationQueueTable`, `AICostDashboard`, `HandoffQueuePanel`, `PointsLiabilityReport`, `KillSwitchToggle` |
| **Guarantee & Payment (V3.1)** | `GuaranteeBadge` (เงินปลอดภัยจนเช็คอิน — ห้ามคำว่า "ประกัน"), `CheckInScan` (QR ที่ property), `DisruptionReport` (ถ่ายรูป+พิกัด), `DisruptionTimeline`, `SOSButton` (ตรึงบน voucher), `CrisisBanner`, `LocalQRPay` (+ป้าย True Price), `PaymentMethodSelector` ขยาย corridor methods · **Admin:** `SettlementBoard` (funds_held/settled), `DisruptionQueuePanel` (+อำนาจ refund/rebook), `GuaranteeReconReport` |

> การ implement design system + visual design จริง = งาน Phase 1 (หลังเอกสารชุดนี้ approve) — แนะนำเริ่มจาก token file + clickable HTML mockup ของ 6 หน้า core (หน้าแรก, ผลค้นหา, hotel detail, checkout, voucher, Voy panel) ก่อน commit Figma/โค้ดจริง
