---
version: 3.1.0
status: Draft
last_updated: 2026-06-13
depends_on: [README.md, 05-THAI-MARKET-COMPLIANCE.md]
---

# 01 — Product Requirements Document (PRD) — Asiavoy

> WHAT ของแพลตฟอร์ม: ฟีเจอร์ทั้งหมดพร้อม ID และเกณฑ์ตรวจรับ — ศัพท์ทุกคำตาม [Glossary ใน README](../README.md#4-glossary-อภิธานศัพท์) · ข้อบังคับกฎหมายอ้างอิง [doc 05](05-THAI-MARKET-COMPLIANCE.md) · วิธี implement อยู่ใน [doc 03](03-ARCHITECTURE.md)
>
> **V3 (2026-06-12):** เพิ่ม 4 หมวดฟีเจอร์ใหม่ — §18 Voy AI (D-16), §19 Honest Rewards (D-15), §20 Community (D-17), §21 Trip Builder (D-18) · ขยาย §15 เป็น Creator Program (D-20) · Non-goals ปรับตาม D-15/D-18 · Pain เพิ่ม P-21..P-24 · NFR เพิ่ม 3 ข้อ · Metrics เพิ่ม M-17..M-22 · Roadmap จัดใหม่
>
> **V3.1 (2026-06-13 — จากงานวิจัยคู่แข่ง):** เพิ่ม §22 Asiavoy Guarantee (F-GRT — D-21), F-AI-08 Travel SOS (D-23), F-AI-09 Price Confidence · ขยาย F-CORE-07 (Local QR/True Price — D-22) + F-TRP-05 (Travel Essentials) · เพิ่ม vertical Wellness (scope §4) · Pain เพิ่ม RP-1..RP-5 (§3.2) · Metrics M-23..M-25 · Roadmap corridor จัดใหม่ (มาเลย์/อินเดีย ขึ้นคู่จีน — D-22)

---

## 1. Vision & Goals

**Vision (V3):** **Asiavoy — OTA จากไทยที่นักเดินทางเอเชียไว้ใจได้ 100% และอยากกลับมาใช้ซ้ำ** — ราคาที่เห็นคือราคาที่จ่าย ยกเลิกเองได้โดยไม่ต้องง้อใคร สื่อสารกับลูกค้าใน**ภาษาของเขา** มี **AI ที่ช่วยได้จริงตลอด 24 ชม.** และ**ตอบแทนทุกการเดินทางเป็นมูลค่าจริง** — เริ่มจากโรงแรมและทัวร์/กิจกรรมทั่วไทย แล้วขยายตาม corridor นักท่องเที่ยว (D-11)

**เป้า 3 ปี:** (1) เป็น OTA ทางเลือกแรกของนักเดินทางไทย + นักท่องเที่ยวเอเชียที่มาไทยซึ่ง "เข็ด" จาก OTA เจ้าตลาด (2) เป็นช่องทางขายที่โรงแรมอิสระ/tour operator ได้ส่วนแบ่งเป็นธรรมกว่า — พร้อมเครื่องมือ AI ที่ทำให้ขายเก่งขึ้น (3) เป็น booking rail ที่ platform พันธมิตร (ธนาคาร/สายการบิน/loyalty) เลือกใช้ขายท่องเที่ยว (D-13) (4) เป็นชุมชนนักเดินทางตัวจริงที่ใหญ่ที่สุดของไทย — ทุกรีวิว/โพสต์มาจากการเดินทางที่เกิดขึ้นจริง

**ทำไมเราชนะได้ (6 เสาหลัก — V3):**
1. **Trust by design** — แก้ pain ทั้ง 24 ข้อของ OTA เดิมอย่างเป็นระบบ (§3) + pain เฉพาะนักท่องเที่ยวเอเชียอีก 7 ข้อ (§3.1) + **pain เชิงโครงสร้าง 5 ข้อจากงานวิจัยคู่แข่ง (§3.2 — RP-1..RP-5)** และวัดผลด้วย anti-pain KPIs (§12) · **(V3.1) Asiavoy Guarantee (§22):** เงินลูกค้าปลอดภัยจนได้ใช้บริการจริง — เป็นคำสัญญาที่คู่แข่ง (reseller/VCC/offshore) ทำตามไม่ได้เพราะติดโมเดลตัวเอง
2. **โมเดล Net Rate + Markup** — คุมราคาขายเองได้ ยืดหยุ่นกว่า commission และตั้ง markup ตามฤดูกาล/กลุ่มลูกค้า/channel (D-09)
3. **Local-first ทุก corridor** — ไทย: LINE/PromptPay/พ.ศ. · จีน: ภาษาจีน + Alipay+/UnionPay · ภาษา-การจ่ายเงิน-ซัพพอร์ตมาเป็นชุดต่อตลาด (D-14)
4. **โตด้วยเครือข่าย ไม่ใช่เงินโฆษณา** — Channel Partner (§16) + Creator Program (§15) + Community (§20) + SEO — CAC เชิงโครงสร้างต่ำกว่าเจ้าตลาด
5. **AI-native (V3 — D-16)** — Voy: AI ที่ **ตอบจากข้อมูลจริง (Grounding) จองได้จริง และส่งต่อคนได้เสมอ** — ได้เปรียบเชิงโครงสร้างเพราะเนื้อหา/นโยบายเราเป็น structured data (ADR-06) และ API เป็น contract-first (ADR-08) — เจ้าตลาดที่คอนเทนต์เป็น free-text สร้าง AI ที่ "ไม่มโน" แบบนี้ได้ยากกว่ามาก
6. **Honest Rewards & Community (V3 — D-15/D-17)** — แต้มที่มูลค่าเป็นบาทจริง (1 Point = 1 บาท) กติกาอ่านจบใน 1 นาที + ชุมชนที่ทุกโพสต์มาจากการเดินทางจริง — retention ที่ไม่ใช่ลูกเล่น

**Non-goals (Phase 1 — ห้ามหลุด scope):**
- ❌ เที่ยวบิน, รถไฟ, รถทัวร์, **เช่ารถแบบ standalone** (V3+ ถ้าไปถึง) — *transfer พร้อมคนขับในบริบท Trip Plan เข้ามาใน V2 ตาม D-18*
- ❌ Metasearch / เปรียบเทียบราคาข้าม OTA
- ❌ B2B bedbank (ขายต่อ inventory ให้ agent อื่น — Channel Partner ขายให้ "ลูกค้าปลายทาง" ของเขาเท่านั้น)
- ❌ **Dark-pattern gamification ทุกชนิด**: fake urgency, เหรียญ/แต้มหลายสกุล, ภารกิจรายวัน, ล้อหมุนชิงโชค, แต้มหมดอายุเงียบ — *Honest Rewards (D-15) ไม่ใช่ข้อยกเว้นของข้อนี้ แต่เป็นสิ่งตรงข้าม: มูลค่าบาทจริง กติกาสั้น แจ้งทุกอย่างล่วงหน้า*
- ❌ White-label เต็มรูปแบบให้ Channel Partner (V2+ — เริ่มที่ API/deep-link ก่อน)
- ❌ ปฏิบัติการนอกประเทศไทย (supply ไทยเท่านั้นใน Phase 1-2 — "Asia" คือฝั่ง demand/ภาษา)
- ❌ AI ที่ตัดสินใจเรื่องเงินเอง (จ่าย/คืนเงิน/confirm) — Voy เตรียม action ให้คนกดยืนยันเสมอ (BR-AI-04)
- ❌ Engagement-bait algorithm ใน Travel Feed (จัดอันดับบีบ engagement, infinite-scroll optimization) — feed เรียง recency + คุณภาพ โปร่งใส
- ❌ **(V3.1) การเป็นธุรกิจ escrow/payment/ประกันที่ต้องขอ license** — Asiavoy Guarantee (§22) เป็นนโยบายชดเชยบริการของเราเอง ดำเนินผ่าน PSP ที่มี license (เราควบคุมแค่จังหวะ capture/settle) **ไม่ใช่ผลิตภัณฑ์ประกัน และเราไม่ถือเงินในฐานะ escrow agent อิสระ** (C-PAY-10) — ห้ามใช้คำว่า "ประกัน/insurance" กับ Guarantee
- ❌ **(V3.1) เที่ยวบิน/ตั๋วขาแยก** ยังเป็น non-goal (RP-2 เป็นปัญหาของ OTA ที่ทำ flight) — หลักการ "ชิ้นเดียวพังไม่ทำลายทั้งทริป" map เป็น Trip Protection (F-GRT-04) บน Trip Plan แทน

## 2. Personas

| | 🧑‍💻 คุณมายด์ (28) | 👨‍👩‍👧‍👦 คุณกอล์ฟ (38) | 🌏 Daniel (45) | 🛠️ คุณส้ม (Ops Admin) |
|---|---|---|---|---|
| โปรไฟล์ | มนุษย์เงินเดือน กทม. จองทริปสั้นเสาร์-อาทิตย์ | พ่อบ้านวางแผนทริปครอบครัว 4 คน ปีละ 3-4 ครั้ง | Expat ในไทย + เพื่อนมาเที่ยว ใช้ UI อังกฤษ | ทีมงานเราเอง ดูแลการจองหลังบ้าน |
| อุปกรณ์/ช่องทาง | มือถือ 100%, อยู่ใน LINE ทั้งวัน | มือถือ + desktop ตอนเทียบราคา | Desktop + มือถือ | Desktop |
| การจ่ายเงิน | PromptPay เป็นหลัก | บัตรเครดิต (สะสมไมล์) + ผ่อน 0% | บัตรต่างประเทศ → กลัวโดน DCC | — |
| สิ่งที่ต้องการ | จองจบใน 3 นาที ราคาไม่หลอก ได้แต้มกลับมาใช้จริง | ยกเลิกฟรีได้, ห้อง family, รีวิวจริง, ราคาเด็กชัด, ถาม AI เรื่องนโยบายได้ตรงๆ | ราคา THB ชัดเจน, กรอกชื่อ passport ได้ถูก, แปลไม่กาก | คิว CONFIRM_FAILED ชัด, refund กดได้เลย, ตั้ง markup ไม่ต้องเรียก dev, Ops Copilot ช่วยสรุปเคส |
| Pain กับ OTA เดิม | P-01, P-03, P-08, P-17, P-23 | P-05, P-06, P-19, P-20, P-22 | P-10, P-07, P-13 | (internal) ระบบหลังบ้าน OTA ที่เคยใช้ทำอะไรเองไม่ได้เลย |

**Persona เสริม — 📣 คุณเฟิร์น (26), Travel Content Creator:** ทำเพจ/TikTok สายเที่ยว follower 80k · อยากแปลงคอนเทนต์เป็นรายได้แบบไม่ต้องรับงานโฆษณาอย่างเดียว · ต้องการ: สร้างลิงก์/QR ของโรงแรมหรือทัวร์ที่รีวิวได้ใน 30 วินาที, เห็นยอดคลิก-ยอดจอง-รายได้แบบ real-time, **% ผลตอบแทนที่โตตามผลงาน (Commission Tier)**, เงินเข้า PromptPay ตรงเวลาพร้อมเอกสารภาษีครบ → รองรับโดย §15 (F-AFF + BR-TIER)

**Persona V2 — 🇨🇳 Wei (31), นักท่องเที่ยว FIT จากเซี่ยงไฮ้:** มาไทยครั้งที่ 2 กับแฟน วางแผนเองไม่เอากรุ๊ปทัวร์ · ใช้มือถือ 100% อ่านอังกฤษได้งูๆ ปลาๆ · จ่ายด้วย Alipay เป็นหลัก · Pain: AP-1, AP-2, AP-3, AP-5 · ต้องการ: UI จีน + นโยบายยกเลิกภาษาจีนที่แม่น, จ่าย Alipay, Communication Card, voucher offline, **ถาม Voy เป็นภาษาจีนได้** → รองรับโดย F-CORE-07/08/13 + F-AI-01/02 — เข้าตลาดผ่าน corridor จีนใน V1 (D-14)

**Persona V2 — 🏦 คุณปรีชา (Channel Partner Manager, ธนาคาร):** ดูแล lifestyle section ในแอปธนาคารที่มีผู้ใช้ 12 ล้านคน · ต้องการ: API ที่ docs ครบ integrate จบใน sprint เดียว, ราคา/โปรเฉพาะลูกค้าธนาคาร, รายงาน reconcile รายเดือน, ไม่เอาความเสี่ยง booking ops → รองรับโดย §16 (F-CHN)

**Persona V3 — 🎒 น้องพลอย (22), นักศึกษาจบใหม่ Gen Z:** หาแรงบันดาลใจทริปจาก TikTok/IG ไม่เคยเปิดเว็บ OTA ตรงๆ · เที่ยวกับเพื่อน 3-4 คน งบจำกัด · เชื่อรีวิวจากคนจริงมากกว่าโฆษณา · อยากแชร์ทริปสวยๆ และได้อะไรกลับ · Pain: P-21 (เปิดสิบแท็บ), P-24 (แชร์ฟรีไม่ได้อะไร), P-23 · ต้องการ: Travel Feed ดูทริปจริงของคนอื่นแล้วกดจองตามได้เลย, Stamp Passport ไว้อวด, เปิดเป็น creator ง่ายๆ ได้ส่วนแบ่งจริง → รองรับโดย §20 (F-COM) + §19 (F-LOY) + §15 (Creator Program)

**Persona V3 — 🏨 คุณนิด (52), เจ้าของโรงแรมเล็ก 24 ห้องที่เชียงใหม่:** ไม่มีทีม IT ใช้มือถือเป็นหลัก · เคยโดน OTA ใหญ่กดส่วนแบ่ง 20%+ และบังคับ rate parity · อยากขายนักท่องเที่ยวจีน/เกาหลีแต่เขียนภาษาอื่นไม่ได้ · Pain: extranet ของ OTA เดิมซับซ้อน ภาษาอังกฤษล้วน, เขียนคำบรรยายไม่เก่ง · ต้องการ: แก้ราคา/ปิดห้องจากมือถือใน 1 นาที (F-EXT-02), **Listing Assistant เขียนคำบรรยายหลายภาษาให้จากข้อมูลจริง** (F-AI-04), เห็น booking ชัด, เงินเข้าตรงเวลา → รองรับโดย §17 (F-EXT) + F-AI-04

## 3. Competitive Pain-Point Analysis

**ภาพรวมคู่แข่ง:**

| | จุดแข็ง | จุดอ่อนที่เราเจาะ |
|---|---|---|
| Trip.com | ครบทุก vertical, ราคาแรง, app แน่น, มี AI (TripGenie) | UI รกที่สุดในตลาด, add-on แอบติ๊ก, ซัพพอร์ตวน, ความเชื่อใจต่ำในไทย, AI ผูกกับ inventory มหาศาลจน generic + ยังพา user เข้า funnel รกเหมือนเดิม |
| Agoda | แข็งที่สุดในไทยเรื่องโรงแรม, ราคาดี | ราคาหลอกชั้นเชิงสูง (ก่อน/หลังภาษี), urgency ปลอมหนัก, รีวิวบวม, แต้ม AgodaCash เงื่อนไขซับซ้อน |
| Booking.com | Inventory ใหญ่, ยกเลิกฟรีเยอะ, Genius tier | แพงกว่าในไทย, ไม่มี PromptPay จริงจัง, ซัพพอร์ตอังกฤษเป็นหลัก, Genius บีบโรงแรมลดราคา (โรงแรมเกลียด) |
| Traveloka | UX ดี, ตลาด SEA, จ่ายสะดวก | โฟกัสแตก (เที่ยวบิน/สินเชื่อ), ทัวร์อ่อน, แบรนด์เริ่มเงียบในไทย |
| Klook | ทัวร์/กิจกรรมแข็งสุด, voucher QR ดี | โรงแรมอ่อน, ราคาทัวร์ไทยแพงกว่าหน้างาน, ซัพพอร์ตช้า |

**ตาราง Pain → Fix (สัญญาของ product — ทุกแถวต้องมีเจ้าของเป็น feature):**

| Pain | ปัญหาของ OTA เดิม | Fix ของเรา | Feature |
|------|---------------------|------------|---------|
| P-01 | ราคาตอน checkout ≠ ราคาหน้าค้นหา | ราคา all-in (รวม VAT/ค่าธรรมเนียม) ตั้งแต่ผลค้นหา; ถ้าราคาเปลี่ยนตอน revalidate ต้องให้ลูกค้ากดยอมรับก่อนเสมอ | F-CORE-04, F-CORE-06 |
| P-02 | ค่าธรรมเนียมแอบแฝง | Price breakdown มาตรฐานทุกจุด ไม่มีรายการ "อื่นๆ" | F-CORE-04 |
| P-03 | Fake urgency ("เหลือ 1 ห้อง!", "12 คนกำลังดู") | แสดง scarcity เฉพาะจากข้อมูล allotment จริงต่ำกว่า threshold — ไม่มี urgency สังเคราะห์ทุกชนิด | F-CORE-02, BR-ALT |
| P-04 | Add-on แอบติ๊กไว้ (ประกัน) | ไม่มีอะไรถูกเลือกล่วงหน้า — opt-in เท่านั้น | F-CORE-05 |
| P-05 | ห้องเดียวกัน 6 ราคา อ่านไม่ออกต่างกันตรงไหน | Rate comparison matrix พร้อม badge: ยกเลิกฟรีถึงเมื่อไร / อาหารเช้า / เตียง | F-HTL-02 |
| P-06 | Refund hell — นโยบายคลุมเครือ เงินคืนช้าเป็นเดือน | นโยบายภาษาคนก่อนเลือกห้อง, ยกเลิกในสิทธิ์ = กดเองจบทันที, refund tracker บอกสถานะ+SLA ต่อช่องทางจ่าย | F-CORE-09, BR-CXL |
| P-07 | รีวิวปลอม/จ้างเขียน/แปลเครื่อง | รีวิวจาก booking ที่เข้าพักจริงเท่านั้น; ช่วง cold-start ใช้คะแนน Google แบบติดป้ายชัดเจน | F-CORE-14 |
| P-08 | UI รก — เหรียญ, ภารกิจ, แบนเนอร์ถล่ม | กฎ "หนึ่งหน้าจอ หนึ่ง promo module" — บังคับใน UX doc · Honest Rewards อยู่ในพื้นที่ member ไม่ขวาง funnel | (UX-PR-03/10) |
| P-09 | ราคาถูกกว่าใน app + nag บังคับโหลด | ราคา web = app เสมอ (สัญญาแบรนด์) | NFR-09 |
| P-10 | เล่นกลสกุลเงิน / DCC | ชาร์จ THB เท่านั้น สกุลอื่นเป็นราคาประมาณติดป้ายชัด | F-CORE-13, C-PAY-05 |
| P-11 | Map view ช้า/ราคาบนหมุดไม่ตรง | Google Maps พร้อมหมุดราคา cache สดใน TTL + เปิดเร็ว | F-CORE-03 |
| P-12 | จัดอันดับแบบรับเงินโดยไม่บอก | Default sort = "คุ้มค่า" อธิบายสูตรได้; ตำแหน่งโฆษณา (ถ้ามีในอนาคต) ติดป้าย "Sponsored" เสมอ | F-CORE-02 |
| P-13 | Chatbot วนลูป ไม่มีคนไทยจริงช่วย | LINE OA + ทีมซัพพอร์ตเห็น context การจองทันที ไม่ต้องถามเลขซ้ำ | F-CORE-11, C-LINE-01 |
| P-14 | บังคับสมัครสมาชิกก่อนจอง | Guest checkout เต็มรูปแบบ — claim เข้าบัญชีทีหลังได้ | F-CORE-05, F-CORE-09 |
| P-15 | Voucher ช้า / ไปถึงโรงแรมแล้ว "หาการจองไม่เจอ" | Voucher ออกทันทีพร้อมเลขยืนยันของ Supplier + เบอร์โรงแรม; alert ภายในถ้า confirm ช้าผิดปกติ | F-CORE-08, F-ADM-03 |
| P-16 | เส้นตายยกเลิกกำกวม (timezone ไหน?) | Deadline แสดงเป็นเวลาท้องถิ่นของโรงแรม + countdown | F-HTL-05 |
| P-17 | ส่งทุกอย่างทาง email (คนไทยไม่เช็ค) | LINE-first delivery (V1), MVP มี SMS + email | F-CORE-08, C-LINE-03 |
| P-18 | จ่ายแล้วถึงรู้ว่าห้องหมด | Live re-quote ก่อนจ่ายเสมอ; ถ้าหมดหลังจ่าย → เสนอตัวเลือกใกล้เคียง + คืนเงินอัตโนมัติทันที | F-CORE-06, F-CORE-17 |
| P-19 | Default โชว์ non-refundable ถูกสุด ซ่อนตัวยกเลิกได้ | ทุก listing แสดงราคา refundable คู่กับราคาถูกสุดเสมอ | F-HTL-02 |
| P-20 | ทัวร์: จุดนัดพบคลุมเครือ, on-request ค้างเติ่ง, ราคาเด็กงง | จุดนัดพบ structured + ลิงก์แผนที่, ป้าย instant-confirm + ฟิลเตอร์, on-request มี SLA + auto-refund, pax tier ระบุช่วงอายุชัด | F-TUR-01..04 |
| **P-21 (V3)** | วางแผนทริปต้องเปิดสิบแท็บ (OTA+บล็อก+แผนที่+ร้านอาหาร) ไม่มีที่ไหนประกอบทริปจบ | **Trip Builder**: กระดานเดียว เห็นราคารวม all-in จองทั้งชุด + Voy Concierge ช่วยร่าง | F-TRP-01/02, F-AI-02 |
| **P-22 (V3)** | Chatbot ของ OTA ตอบสคริปต์วน ไม่รู้ context การจอง หาทางถึงคนจริงไม่เจอ | **Voy**: ตอบจากข้อมูล booking/นโยบายจริง (Grounding) + Human Handoff ≤ 1 แตะ พร้อม transcript — บอทห้ามวนเกิน 2 คำตอบโดยไม่เสนอ handoff | F-AI-01, BR-AI-03 |
| **P-23 (V3)** | โปรแกรมแต้ม OTA: หลายสกุล อัตราแลกงง เงื่อนไขยาว หมดอายุเงียบ | **Voy Points**: 1 Point = 1 บาท สกุลเดียว กติกา ≤ 5 bullet แจ้งหมดอายุล่วงหน้า 30 วัน | F-LOY-01/04, BR-PTS |
| **P-24 (V3)** | คนรีวิว/แชร์ทริปสร้างยอดให้ OTA ฟรี ไม่ได้อะไรกลับ | **Creator Program**: ลูกค้าเปิดเป็น Affiliate ได้ 1 คลิก + แชร์โพสต์/การ์ดที่เป็นลิงก์รายได้ของตัวเอง + Commission Tier ตามผลงาน | F-AFF-06, F-COM-01..03 |

### 3.1 Pain เพิ่มเติมของนักท่องเที่ยวเอเชีย (V2 — ที่มา: brainstorm 2026-06-12)

| Pain | ปัญหาที่นักท่องเที่ยวต่างชาติเจอ | Fix ของเรา | Feature |
|------|-----------------------------------|------------|---------|
| AP-1 | เนื้อหา/รีวิว/นโยบายเป็นภาษาที่อ่านไม่ออก หรือแปลเครื่องจนความหมายเพี้ยน | นโยบาย/สิ่งอำนวยความสะดวก render จากข้อมูลโครงสร้างเป็นภาษาผู้ใช้แบบ deterministic · prose ผ่าน MT + human review · รีวิวแปลอัตโนมัติ + ดูต้นฉบับได้ | F-CORE-13 (V2), F-ADM-06 |
| AP-2 | จ่ายด้วยวิธีที่ใช้ที่บ้านไม่ได้ (Alipay/UnionPay/JCB) | Payment method ตาม corridor: V1 เพิ่ม Alipay+/UnionPay ผ่าน PSP ไทย (OQ-12) | F-CORE-07 (V2) |
| AP-3 | ถึง front desk แล้วสื่อสารไม่ได้ — voucher ภาษาเดียว | **Voucher 2 ภาษา (ภาษาผู้ใช้ + ไทย) + Communication Card** ยื่นให้พนักงานดู | F-CORE-08 (V2) |
| AP-4 | โทรหาโรงแรม/operator ไม่ได้เพราะกำแพงภาษา | คำขอพิเศษส่งผ่านระบบเป็นข้อความ 2 ภาษา (เราแปลให้) + ถาม Voy ได้ในภาษาตัวเอง | F-HTL-06, F-CORE-11, F-AI-01 |
| AP-5 | ไม่มีเน็ตระหว่างเดินทาง voucher เปิดไม่ขึ้น | Voucher + Communication Card cache แบบ offline (PWA) | F-CORE-08 (V2) |
| AP-6 | จุดนัดพบทัวร์อธิบายเป็นภาษาถิ่น | จุดนัดพบ structured แปลทุกภาษาที่รองรับ + พิกัด + ข้อความภาษาไทย "ช่วยชี้ทาง" | F-TUR-01 (V2) |
| AP-7 | ตัวกรองเฉพาะวัฒนธรรม (halal, มังสวิรัติ, ครอบครัวใหญ่) หายาก | Facility/diet attributes เป็นข้อมูลโครงสร้างใน Canonical Model → filter ได้ทุกภาษา · **(V3.1) ขยายเชิงลึกสำหรับ corridor อินเดีย: มังสวิรัติ/Jain/family-room (D-22)** | F-CORE-02, F-HTL-04 |

### 3.2 Pain เชิงโครงสร้างจากงานวิจัยคู่แข่ง (V3.1 — ที่มา: `Asian_OTA_Competitive_Analysis.docx`)

> Pain 5 ข้อนี้สืบรากจาก 3 ทางเลือกที่ Asiavoy ปฏิเสธไปแล้ว (reseller / VCC / offshore charging) — เราจึงแก้ได้ "โดยธรรมชาติ" ในขณะที่เจ้าตลาดติดโมเดลตัวเอง

| Pain | ปัญหาของ OTA เดิม (จากวิจัย) | Fix ของเรา | Feature |
|------|-------------------------------|------------|---------|
| RP-1 | **วังวนคืนเงินสามเส้า** — OTA เป็นคนกลาง จ่าย supplier ไปแล้ว · ลูกค้าถูกจับเป็นตัวประกันระหว่าง OTA↔supplier นานเป็นสัปดาห์ | **Settle-on-check-in:** เงินยังอยู่กับเราจนเช็คอินจริง → คืนเงิน/จองใหม่ฝ่ายเดียวได้ทันที ไม่ต้องรอ supplier อนุมัติ | F-GRT-01/03, ADR-22 |
| RP-2 | **ตั๋วขาแยกไม่คุ้มครอง** — flight bundling คนละสัญญา ขาแรก delay = ตกเครื่อง ไม่มีใครรับผิด | ไม่ทำ flight (non-goal) · หลักการ map เป็น **Trip Protection**: ชิ้นใน Trip Plan พังไม่ทำลายทั้งทริป + ชดเชยชิ้นที่กระทบ | F-GRT-04, BR-TRP-03 |
| RP-3 | **VCC ล้มเหลว** — ถึงโรงแรมถูกบอกยังไม่ได้รับเงิน ต้องจ่ายซ้ำกลางดึก | เราไม่ใช้ VCC (direct settlement) → pain หายโดยโครงสร้าง · ทำเป็น **Check-in Guarantee ที่มองเห็น** + Extranet ให้โรงแรมเห็น booking จริง | F-GRT-02, F-EXT-03 |
| RP-4 | **FX แฝง 2-4% + ค่าธรรมเนียมโผล่หน้าสุดท้าย** — แสดง THB แต่ชาร์จผ่านนิติบุคคลนอกประเทศ | **Pay Like a Local:** Local QR (PromptPay/DuitNow/QRIS/PayNow/UPI) ผ่าน acquirer ไทย + **True Price** (ชำระ=แสดง) + ชาร์จ THB | F-CORE-07 (V3.1), ADR-23 |
| RP-5 | **ไม่มีหลักค้ำประกันผู้บริโภค** — supplier เจ๊ง/แพลตฟอร์มล้ม = เงินหาย (ไม่มี ATOL แบบยุโรป) | **Asiavoy Guarantee:** เงินไม่ถูกปล่อยจนบริการเกิดจริง → ความเสี่ยง supplier ล้มถูกจำกัดโดยโครงสร้าง + ป้าย Guarantee สื่อสารชัด | F-GRT-04 |

## 4. Scope & Verticals

| | 🏨 โรงแรม | 🎫 ทัวร์/กิจกรรม | 🚐 Transfer (V2 — D-18) | 🍽️ ร้านอาหาร (V2 — D-18) |
|---|---|---|---|---|
| Supply | **Direct contract นำร่อง 20 แห่ง / 3 จังหวัด (OQ-11)** ทีมเรา key ผ่าน F-ADM-07 + Mock Supplier · supplier ภายนอกผ่าน adapter (doc 04 Part A) | Direct contract กับ operator ผ่าน F-ADM-07 (doc 04 Part C) | Operator มีใบอนุญาตขนส่ง (C-TRN-01) — doc 04 Part D | ร้านพันธมิตรในจังหวัดนำร่อง — doc 04 Part D |
| หน่วยขาย | ห้อง × คืน × Rate Plan | Session × Pax Tier | เที่ยว (route + vehicle class) | Session (รอบโต๊ะ) × จำนวนคน / dining voucher |
| Confirm | Instant (ถ้า supplier รองรับ) | Instant หรือ On-request (มี SLA) | On-request (SLA สั้น) → instant เมื่อ operator ใช้ Extranet | Instant (allotment ภายใน) |
| ขายที่ไหน | ทุก funnel | ทุก funnel | **เฉพาะใน Trip Plan** (ไม่มีหน้าค้นหาเดี่ยว) | Trip Plan + หน้า destination |
| สิ่งที่ไม่ทำ Phase นี้ | Pay-at-hotel, day-use, รายเดือน | Multi-day package พ่วงที่พัก, private charter | เช่ารถขับเอง, เที่ยวบิน | delivery, จองคิวหน้าร้าน real-time |

**(V3.1) Vertical สำรวจเพิ่ม — 🧘 Wellness & Medical (KF-5, backlog V2/V3):** งานวิจัยชี้ตลาดท่องเที่ยวเชิงการแพทย์/เวลเนสมาร์จิ้นสูง (CAGR 19% แตะ $3.3B ปี 2033) ตรงกับนโยบาย "Value over Volume" + วีซ่า DTV long-stay · เข้าระบบในฐานะ product type ใหม่ผ่าน F-ADM-07 + canonical model (ADR-21) — **partner ต้องได้รับการรับรอง** · gate ก่อนเปิด: OQ-20 (กฎหมายตัวกลางบริการการแพทย์/โฆษณา — C-MED-01) · **ห้ามให้คำแนะนำทางการแพทย์ — เราเป็นช่องทางจอง partner ที่รับรองเท่านั้น**

## 5. Feature Specs — Core (F-CORE: ใช้ร่วมทุก vertical)

| ID | Feature | สเปกย่อ + เกณฑ์ตรวจรับ | Phase |
|----|---------|--------------------------|-------|
| F-CORE-01 | Smart Search + Autocomplete | ค้นจากชื่อโรงแรม/เมือง/แลนด์มาร์ค/ชื่อทัวร์ ภาษาไทย+อังกฤษ พิมพ์ผิดได้ (typo tolerance) · ✓ พิมพ์ "เชยีงใหม่" ต้องเจอเชียงใหม่ · ✓ ผลแรกโผล่ < 300ms | MVP |
| F-CORE-02 | Search Results + Filter/Sort | Filter: ราคา, ดาว, คะแนนรีวิว, สิ่งอำนวยความสะดวก / หมวดทัวร์, instant-confirm · Sort default "คุ้มค่า" (สูตรเปิดเผย: ราคา+คะแนน+ทำเล) · ✓ ไม่มี urgency badge ที่ไม่ได้มาจาก allotment จริง (P-03) | MVP |
| F-CORE-03 | Map View | Google Maps + หมุดราคา all-in, คลิกหมุด = การ์ดสรุป, ค้นตามการเลื่อนแผนที่ · ✓ ราคาบนหมุด = ราคาในการ์ด เสมอ | MVP |
| F-CORE-04 | All-in Price + Breakdown | ราคาแสดงทุกจุด = รวม VAT + ค่าธรรมเนียมทั้งหมด · Component breakdown มาตรฐาน — ไม่มีบรรทัด "อื่นๆ" · ✓ ราคา search = ราคา checkout (เมื่อ quote ไม่เปลี่ยน) | MVP |
| F-CORE-05 | One-page Checkout + Guest Checkout | ฟอร์มเดียวจบ: ผู้เข้าพัก (ชื่อโรมันบังคับ C-LOC-05), ติดต่อ, ช่องทางจ่าย · ไม่บังคับสมัครสมาชิก ไม่มี add-on pre-tick · **V3: ช่องใช้ Voy Points (member — BR-PTS-03)** · ✓ จองจบได้ภายใน 3 นาทีจริงบนมือถือ | MVP |
| F-CORE-06 | Live Re-quote ก่อนจ่าย | เรียก quote สดที่หน้า checkout ก่อนเปิด payment · ราคาเปลี่ยน → แสดง consent screen เทียบเก่า/ใหม่ · ✓ ไม่มีทางถูกตัดเงินบนราคาที่ไม่เคยเห็น (P-01, P-18) | MVP |
| F-CORE-07 | Payment (corridor-based — V2/V3.1) | บัตร (3DS, hosted fields ของ PSP), PromptPay QR (countdown 15 นาที + auto-detect) · **V1 (D-22): Local Cross-border QR — DuitNow (มาเลย์) + Alipay+/UnionPay (จีน)** · ผ่อนชำระ · **V2: UPI (อินเดีย) + QRIS/PayNow + JCB (ญี่ปุ่น)** · **True Price: ราคาที่ชำระ = ราคาที่แสดง ไม่มี FX แฝง — ชาร์จ THB ที่อัตราเครือข่าย QR จริง ผ่าน acquirer ไทยที่มี license (OQ-19, C-PAY-11)** · ✓ scope PCI = SAQ-A · ✓ ชาร์จ/settle THB เสมอ (D-14) · ✓ ไม่มีค่าธรรมเนียม/อัตราโผล่หน้าสุดท้าย (RP-4) | MVP → ขยายต่อ corridor |
| F-CORE-08 | Instant Voucher — Bilingual + Communication Card (V2) | ออกทันทีเมื่อ CONFIRMED: PDF + หน้าเว็บ มีเลขยืนยัน Supplier, เบอร์โรงแรม/operator, แผนที่, นโยบายยกเลิก, เลขใบอนุญาตนำเที่ยว (C-LIC-03) · Voucher 2 ภาษาเสมอ + Communication Card · ทั้งคู่ cache offline ได้ (PWA) · ส่ง email + SMS (V1: LINE Flex) · ✓ p95 ≤ 60 วินาทีหลังจ่ายสำเร็จ | MVP (TH/EN) → V1 (ภาษาที่ 3) |
| F-CORE-09 | Member Dashboard | ประวัติการจอง, voucher ย้อนหลัง, **ยกเลิกเองในสิทธิ์ได้ทันที** + refund tracker, claim guest booking · **V3: Voy Points balance + ประวัติ (F-LOY-01), Stamp Passport (F-LOY-02), Tier + benefit (F-LOY-03), ปุ่มเปิด Creator Program 1 คลิก (F-AFF-06), Trip Plans ของฉัน (F-TRP-01)** | MVP (+ส่วน V3 ตาม phase ของ feature นั้น) |
| F-CORE-10 | Auth | OTP (email/เบอร์), LINE Login, Google · Guest checkout ไม่ต้อง auth · Session ตาม ADR-09 | MVP |
| F-CORE-11 | Notification Service | Transactional: ยืนยันจอง, voucher, แจ้งเตือนก่อนเดินทาง 24 ชม., สถานะ refund · **V3: แจ้ง Points เข้า/ใกล้หมดอายุ (BR-PTS-04), แจ้ง Affiliate Commission/Tier เปลี่ยน** · ช่องทาง: email + SMS (MVP) → LINE-first (V1) · การตลาดต้องมี consent แยก (C-PDPA-01) | MVP |
| F-CORE-12 | e-Tax Field Capture | Checkout มี option "ขอใบกำกับภาษี": ฟิลด์ตาม C-TAX-03 · MVP เก็บข้อมูล+ออกใบเสร็จ PDF; V1 ต่อ e-Tax provider จริง | MVP |
| F-CORE-13 | Multi-language + Currency (V2) | Phased ตาม D-14: MVP = ไทย/อังกฤษ → V1 = +จีนตัวย่อ → V2 = +ญี่ปุ่น/เกาหลี — โครงสร้างรองรับ N ภาษาตั้งแต่วันแรก (ADR-06 V2) · ราคา THB; สกุลอื่นแสดงประมาณการติดป้าย · พ.ศ./ค.ศ. ตาม locale · ✓ เพิ่มภาษาใหม่ = เพิ่ม catalog + review ไม่แตะโค้ด | MVP (โครงสร้าง) → V1/V2 (ภาษา) |
| F-CORE-14 | Reviews (verified-only) | รีวิวได้เฉพาะ booking สถานะ completed · แสดงวันเข้าพัก/ร่วมทัวร์ · cold-start: คะแนน Google ติดป้าย "จาก Google" (P-07, C-CP-04) · **V3: AI Review Summary ต่อ property (F-AI-03)** | V1 |
| F-CORE-15 | Consent & Privacy | Cookie banner 3 หมวด, consent log, privacy notice TH/EN, ฟอร์ม DSR · **V3: consent ครอบ AI chat log (C-AI-02)** | MVP |
| F-CORE-16 | SEO Destination Pages | หน้า landing ต่อจังหวัด/เมือง/ย่าน: "โรงแรมในเชียงใหม่", "ทัวร์ภูเก็ต" · SSR + structured data (NFR-05) · **V3 (V2 ระบบ): Community Post + Creator Profile เป็น SEO surface เพิ่ม (F-COM-05)** | MVP (top 20 จังหวัด) |
| F-CORE-17 | Sold-out / Supplier-down Recovery | ห้องหมด/ระบบ supplier ล่มหลังจ่าย → หน้า recovery: ตัวเลือกใกล้เคียง 3 รายการ + ปุ่ม "คืนเงินเต็มทันที" (auto-refund saga ADR-03) · supplier ล่มตอนค้นหา → แสดงผล cache + ป้าย ไม่ใช่หน้าขาว | MVP |
| F-CORE-18 | Coupon Redemption | ช่องโค้ดใน checkout · validate แบบ real-time: เงื่อนไข BR-CPN · **V3: ใช้ร่วมกับ Voy Points ได้ (ลำดับ: coupon ก่อน แล้ว points — BR-PTS-07)** · ✓ โค้ดหมดงบ = แจ้งชัด ไม่เงียบ | MVP |

## 6. Feature Specs — Hotels (F-HTL)

| ID | Feature | สเปกย่อ + เกณฑ์ตรวจรับ | Phase |
|----|---------|--------------------------|-------|
| F-HTL-01 | Hotel Detail Page | แกลเลอรี, สิ่งอำนวยความสะดวก (icon มาตรฐาน), ทำเล+แผนที่, นโยบายเช็คอิน/เด็ก/สัตว์เลี้ยง, รีวิว · SSR + structured data schema.org/Hotel | MVP |
| F-HTL-02 | Room & Rate Comparison Matrix | ตารางเทียบ: ประเภทห้อง × Rate Plan — ทุกแถวมี badge: 🟢 ยกเลิกฟรีถึง {วันเวลา} / 🍳 รวมอาหารเช้า / 🛏️ เตียง · แถว refundable แสดงคู่ราคาถูกสุดเสมอ (P-19) · ✓ ผู้ใช้บอกความต่างของ 2 rate ได้ใน 5 วินาที (P-05) | MVP |
| F-HTL-03 | Date & Occupancy Picker | เลือกวันเข้า-ออก, ผู้ใหญ่/เด็ก (ระบุอายุเด็ก), หลายห้องได้ · ปฏิทินแสดง พ.ศ./ค.ศ. ตาม locale + ราคาต่อวันถ้ามี cache | MVP |
| F-HTL-04 | Hotel Filters เฉพาะ | ดาว, ประเภทที่พัก, ย่าน, สระว่ายน้ำ, ติดทะเล, รับสัตว์เลี้ยง, ที่จอดรถ | MVP |
| F-HTL-05 | Cancellation Deadline ชัดเจน | ทุกจุดที่โชว์นโยบาย: "ยกเลิกฟรีถึง 14 ส.ค. 18:00 **(เวลาโรงแรม)**" + countdown ใน member dashboard (P-16) | MVP |
| F-HTL-06 | Guest Details + Special Requests | ชื่อโรมันบังคับ, คำขอพิเศษ free-text + checkbox มาตรฐาน — ส่งต่อ Supplier ใน confirm payload | MVP |

## 7. Feature Specs — Tours (F-TUR)

| ID | Feature | สเปกย่อ + เกณฑ์ตรวจรับ | Phase |
|----|---------|--------------------------|-------|
| F-TUR-01 | Tour Detail Page | Itinerary รายชั่วโมง, รวม/ไม่รวมอะไร, จุดนัดพบ structured: ชื่อ+พิกัด+ลิงก์ Google Maps+รูปจุดนัด, สิ่งที่ต้องเตรียม, เงื่อนไขยกเลิก (P-20) | MVP |
| F-TUR-02 | Availability Calendar + Sessions | ปฏิทินเดือน: วันมีรอบ/เต็ม/ปิด · เลือกวัน → รายการรอบเวลา + ที่ว่างคงเหลือ (จาก allotment จริง) + cutoff time ชัด | MVP |
| F-TUR-03 | Pax Tier Pricing | ราคาแยก ผู้ใหญ่ / เด็ก (ระบุช่วงอายุ) / ทารก — นิยามอายุมาจาก operator และแสดงตรงตัวเลือกเสมอ (P-20) | MVP |
| F-TUR-04 | Instant-confirm vs On-request | ป้ายชัดบนการ์ด+หน้า detail · filter "ยืนยันทันที" · on-request flow: "รอ operator ยืนยันภายใน {SLA} ชม." → เกิน SLA = auto-refund เต็ม + แจ้งทันที (P-20) | MVP |
| F-TUR-05 | Voucher QR | Voucher ทัวร์มี QR ให้ operator สแกน redeem หน้างาน · สถานะ redeemed sync กลับระบบ | MVP |
| F-TUR-06 | Pickup Selection | เลือกจุดรับ: โซนโรงแรม หรือจุดนัดพบกลาง · ฟิลด์ชื่อโรงแรมที่พัก + เบอร์ติดต่อ | MVP |

## 8. Business Rules

### 8.1 Markup Engine (BR-MKP)

| ID | Rule |
|----|------|
| BR-MKP-01 | **Precedence (เจาะจงชนะกว้าง):** Rate Plan/SKU > Property/Tour > Supplier > Destination > Global · ในระดับเดียวกัน: Customer Group > Season > Base — ระบบเลือก rule เดียวที่เจาะจงสุด ไม่ stack markup ซ้อนกัน |
| BR-MKP-02 | Markup เป็น % หรือบาทคงที่ · กำหนด min/max กำไรต่อ booking ได้ |
| BR-MKP-03 | **Rounding:** Sell Price (รวม VAT) ปัดขึ้นเข้าหลักสิบบาท (config ได้) |
| BR-MKP-04 | **Price Floor:** Sell Price ≥ ราคา direct ของ Supplier เมื่อสัญญากำหนด rate parity |
| BR-MKP-05 | Season calendar (C-LOC-07) เป็น input ของ markup rule — แอดมินแก้ได้ไม่ต้อง deploy |
| BR-MKP-06 | **Snapshot ทุกครั้ง:** ทุก Quote/Booking เก็บ net rate + markup rule ID + ราคาคำนวณ + VAT ณ เวลานั้น — audit ย้อนหลังได้ 100% |
| BR-MKP-07 | การคิด VAT บน markup รอคำตอบ OQ-05 — pricing engine ต้องรองรับทั้งสองโหมดผ่าน config |

### 8.2 Allotment (BR-ALT)

| ID | Rule |
|----|------|
| BR-ALT-01 | สองโหมดต่อ product: **Free-sale** / **Allotment** (MVP ใช้กับทัวร์ direct-contract, โรงแรมเป็น V1, ร้านอาหาร V2 ใช้ allotment ภายใน) |
| BR-ALT-02 | Allotment: ตัดเมื่อ CONFIRMED, คืนเมื่อ CANCELLED ตามเงื่อนไข, Stop-sell ทับได้ทั้งสองโหมด |
| BR-ALT-03 | **Hold ระหว่าง checkout:** ถ้า supplier supportsHold → hold 20 นาที · ถ้าไม่ → ไม่ hold และพึ่ง F-CORE-06/17 · Allotment ภายใน → soft-hold 20 นาทีเสมอ |
| BR-ALT-04 | แสดง "เหลือ X ที่" บน UI ได้เฉพาะเมื่อ X มาจาก allotment/availability จริง และ X ≤ 5 (P-03) |

### 8.3 Cancellation & Refund (BR-CXL)

| ID | Rule |
|----|------|
| BR-CXL-01 | Cancellation policy เก็บเป็นโครงสร้าง tiers + no-show rule → render เป็นภาษาคนอัตโนมัติทุก locale — ห้ามเก็บเป็น free-text อย่างเดียว |
| BR-CXL-02 | จำนวนคืน = ตาม tier ณ เวลากด (เวลาท้องถิ่นโรงแรม/ทัวร์) · ค่าธรรมเนียม PSP ฝั่งเรา**เราซับเอง** |
| BR-CXL-03 | **Refund SLA ต่อช่องทาง** (แสดงตอนกดยกเลิก): PromptPay 1-3 วันทำการ · บัตร 5-15 วันทำการ |
| BR-CXL-04 | ยกเลิกในสิทธิ์ = self-service จบเอง · นอกสิทธิ์ = ฟอร์มขอความช่วยเหลือ → คิวแอดมิน F-ADM-04 |
| BR-CXL-05 | การยกเลิกต้อง cancel ที่ Supplier สำเร็จก่อน จึง mark CANCELLED + เริ่ม refund |
| BR-CXL-06 | **(V3) Booking ที่ redeem Voy Points:** ยกเลิก/refund → คืนส่วนที่จ่ายเป็นเงินตามช่องทางเดิม + คืน points เข้าบัญชี (ไม่แปลง points เป็นเงินสด — BR-PTS-06) |

### 8.4 Coupon (BR-CPN)

| ID | Rule |
|----|------|
| BR-CPN-01 | ประเภท: % (มี cap), บาทคงที่ · เงื่อนไข: ขั้นต่ำ, vertical, first-booking-only, ช่วงเวลา |
| BR-CPN-02 | ไม่ stack กับ coupon อื่น (MVP) · ใช้กับราคาหลัง markup (ไม่แตะ net) — ส่วนลดคือ margin เราเอง |
| BR-CPN-03 | Budget cap ต่อแคมเปญ + auto-pause เมื่อใกล้หมด (95%) + แจ้งทีมการตลาด |
| BR-CPN-04 | ทุกการ redeem เก็บ log: ใคร/booking ไหน/ลดเท่าไร |

## 9. Payments (สรุประดับ product — เทคนิคดู ADR-03/04/22/23)

- **MVP:** บัตรเครดิต/เดบิต (3DS) + PromptPay QR — ครอบคลุม >90% ผู้ใช้เป้าหมาย
- **V1:** ผ่อนชำระ 0%, TrueMoney Wallet (ประเมินจาก demand), **DuitNow (มาเลย์) + Alipay+/UnionPay (จีน)** ตาม corridor D-22
- **V2:** **UPI (อินเดีย) + QRIS/PayNow** + JCB (ญี่ปุ่น)
- PSP candidate แนะนำ: **Opn (Omise)** · ทางเลือก: 2C2P, K-Payment — ตัดสินใจที่ OQ-07 (เพิ่มเกณฑ์: delayed capture + partial refund + Local QR acceptance)
- เก็บเงินเข้า merchant account ของเรา → **(V3.1) settle Supplier เมื่อ Check-in Verification สำเร็จ (Asiavoy Guarantee — §22, ADR-22)** แทน "ตามรอบ" เดิม (ผูกกับ OQ-05/OQ-18)
- **(V3) Voy Points = ส่วนลด ไม่ใช่วิธีจ่ายเงิน** — ยอดที่ PSP เห็นคือยอดหลังหักส่วนลดแล้ว (BR-PTS) — ตัดประเด็น e-money ตั้งแต่การออกแบบ
- **(V3.1) True Price + Local QR (RP-4):** Local cross-border QR ผ่าน acquirer ไทยที่มี license — settle THB เสมอ ไม่มี FX แฝง/ค่าธรรมเนียมหน้าสุดท้าย (C-PAY-11)
- **(V3.1) Asiavoy Guarantee = นโยบายชดเชยของเราเอง ไม่ใช่ประกัน** — เราไม่ถือเงินในฐานะ escrow agent อิสระ ดำเนินผ่าน PSP ที่มี license (C-PAY-10, OQ-18)

## 10. Back-office (F-ADM)

| ID | Feature | สเปกย่อ | Phase |
|----|---------|----------|-------|
| F-ADM-01 | Markup Rules Manager | CRUD ตาม BR-MKP + **simulator**: ใส่ net rate ตัวอย่าง → เห็น sell price ทุก customer group/season ก่อน save | MVP |
| F-ADM-02 | Supplier Health Dashboard | ต่อ supplier: error rate, latency p95, circuit breaker state, booking ค้าง CONFIRMING | MVP |
| F-ADM-03 | Booking Ops Console | ค้น/ดูทุก booking + timeline · คิว CONFIRM_FAILED: retry / confirm manual / สั่ง refund — ทุก action มี audit log | MVP |
| F-ADM-04 | Refund Queue | คิวคำขอนอกสิทธิ์ + สถานะ refund + SLA timer · กดคืนผ่าน PSP API ได้จาก console | MVP |
| F-ADM-05 | Coupon Manager | สร้าง/หยุดแคมเปญตาม BR-CPN + ดู burn rate งบ real-time | MVP (lite) |
| F-ADM-06 | Content Override + Translation Queue | ทับคำบรรยาย/รูปจาก Supplier ได้ต่อ property · คิวแปล: MT ก่อน → คน review · **V3: รับงานจาก Listing Assistant (F-AI-04) เข้าคิวเดียวกัน — AI-generated ต้องผ่าน review ก่อนเสมอ (C-AI-05)** | V1 |
| F-ADM-07 | Product Inventory Manager | สร้าง product แบบ direct-contract: โรงแรม + ทัวร์ (MVP) · **V3 (V2 ระบบ): + transfer + ร้านอาหาร (D-18)** — supply ทั้งหมดของ direct contract จนกว่า Extranet-lite จะให้ supplier ทำเอง | MVP → V2 (vertical ใหม่) |
| F-ADM-08 | Reports | ยอดขาย/วัน, GMV, take rate, top products, funnel, coupon ROI · **V3: + AI cost/deflection, points liability, creator performance** · MVP: dashboard เดียว + export CSV | MVP (lite) |
| F-ADM-09 | Admin Auth + RBAC | Role: SuperAdmin / Ops / Finance / Marketing / Content · **V3: + Moderator** · TOTP 2FA บังคับ · ทุก mutation ลง audit log | MVP |
| F-ADM-10 | Allotment Manager | จัดการโควต้าโรงแรม contracted | V1 |
| F-ADM-11 | DSR Queue | คิวคำขอ PDPA (C-PDPA-04) + SLA 30 วัน · **V3: ครอบ AI chat log + community content ของ user (C-AI-02, C-UGC-02)** | V1 |
| F-ADM-12 | Affiliate Console | อนุมัติผู้สมัคร (KYC), ตั้งอัตรา/เกณฑ์ Commission Tier (BR-TIER), คิวตรวจ fraud, อนุมัติ payout รอบเดือน + ออกเอกสารหัก ณ ที่จ่าย — ทุก action ลง audit log | V1 |
| F-ADM-13 | **(V3) Loyalty Manager** | ตั้ง earn rate ต่อ Member Tier, เกณฑ์ tier, ดู **points liability report** (แต้มคงค้าง = ภาระทางบัญชี — C-LOY-03), แคมเปญ bonus points (มี budget cap แบบ BR-CPN-03), ปรับแต้มรายกรณี (adjust entry + เหตุผล — ledger append-only) | MVP (lite: earn rate) → V1 (เต็ม) |
| F-ADM-14 | **(V3) Moderation Queue** | คิวตรวจ Community Post/comment: AI risk score + report จาก user · action: approve / ซ่อน / ลบ + แจ้งเหตุผล / แบน user · บันทึก takedown ตาม C-UGC-01 · ทุก action ลง audit log | V2 (พร้อม Travel Feed) |
| F-ADM-15 | **(V3) AI Console** | dashboard บทสนทนา Voy (อ่าน transcript ตามสิทธิ์ + privacy filter), คิว Human Handoff + SLA timer, token cost รายวัน/ต่อ feature, **kill switch ต่อ AI feature** (ปิด Concierge แต่ Support Bot อยู่ ฯลฯ), จัดการ FAQ/knowledge ที่ Support Bot ใช้ | MVP (lite: handoff queue + kill switch) → V1 (เต็ม) |

## 11. Non-Functional Requirements

| ID | Requirement | เป้า |
|----|-------------|------|
| NFR-01 | Search results latency | p95 < 2s (cache), < 5s (cold ผ่าน supplier) — progressive loading |
| NFR-02 | Quote/availability latency | p95 < 8s พร้อม skeleton state — ห้ามหน้าค้าง |
| NFR-03 | Uptime | 99.5% (MVP) → 99.9% (V1) — วัดที่ booking funnel |
| NFR-04 | Security | PCI SAQ-A, PDPA ตาม doc 05, OWASP ASVS L2 บน funnel เงิน · **V3: + prompt injection defense (ADR-17, adversarial #14)** |
| NFR-05 | SEO | SSR/ISR ทุกหน้า public, Core Web Vitals ผ่านบนมือถือจริง, structured data: Hotel/Product/BreadcrumbList/FAQ (+ Review/Person สำหรับ community V2), hreflang ทุก locale, sitemap อัตโนมัติ — รายละเอียด UX §7.2 |
| NFR-06 | Accessibility | WCAG 2.1 AA subset: contrast, focus, touch target ≥ 44px, ฟอร์มมี label จริง |
| NFR-07 | Idempotency | ทุก endpoint ที่เปลี่ยน state เงิน/การจอง/แต้ม รับ Idempotency-Key (ADR-08) |
| NFR-08 | Auditability | ทุก state transition ของ booking/payment/refund/**points/commission** + ทุก admin mutation เก็บถาวร ห้ามลบ |
| NFR-09 | Web-app price parity | ไม่มีกลไกตั้งราคาแยก channel ในระบบ — บังคับเชิงสถาปัตยกรรม (P-09) — ครอบ PWA และ mobile app ในอนาคต (D-19) |
| NFR-10 | **(V3) AI latency + availability** | Voy first-token p95 < 2s (streaming), คำตอบสมบูรณ์ p95 < 10s · AI ล่ม → funnel ปกติไม่กระทบ 100% (AI เป็น additive layer) + Support Bot degrade เป็น FAQ ลิงก์ + ช่องทางคน |
| NFR-11 | **(V3) Performance budgets** | ต่อ route บนมือถือ 4G: LCP < 2.5s · INP < 200ms · CLS < 0.1 · JS เริ่มต้น (gz) < 200KB บนหน้า funnel · รูป hero < 120KB — งบเป็น CI gate ตั้งแต่ Phase 1 (UX §7.1) |
| NFR-12 | **(V3) PWA** | Installable (manifest + service worker), voucher/Communication Card/Trip Plan ทำงาน offline, web push (V1) — Lighthouse PWA ผ่านทุกข้อบังคับ |

## 12. Success Metrics

| ID | Metric | เป้า MVP+6 เดือน | หมายเหตุ |
|----|--------|--------------------|----------|
| M-01 | Look-to-book | > 1.5% | benchmark OTA ~1-2% |
| M-02 | Checkout completion | > 60% | one-page checkout ต้องพิสูจน์ตัวเอง |
| M-03 | GMV | baseline เดือนแรก แล้วโต MoM > 20% | |
| M-04 | Take rate (markup เฉลี่ย) | 8–15% ต่อ booking | ที่ว่างให้แข่งราคา |
| **M-05** | **อัตราราคาเปลี่ยนตอน checkout** | **< 2% ของ quote** | **anti-pain P-01 — คำสัญญาแบรนด์** |
| **M-06** | **Refund cycle time (median)** | **PromptPay ≤ 3 วัน / บัตร ≤ 10 วัน** | **anti-pain P-06** |
| **M-07** | **Confirm-failure rate** | **< 0.5% ของ booking ที่จ่ายแล้ว** | **anti-pain P-15/P-18** |
| M-08 | Support tickets / 100 bookings | < 5 | วัดความชัดของ UX+voucher — Support Bot ช่วยกด |
| M-09 | NPS หลังเข้าพัก/ร่วมทัวร์ | > 50 | survey ใน follow-up |
| M-10 | Voucher delivery p95 | ≤ 60 วินาที | instant-confirm path |
| M-11 | Repeat booking ภายใน 6 เดือน | > 15% (V3 เป้าใหม่หลัง loyalty เต็ม: > 25%) | trust + Honest Rewards → retention |
| M-12 | สัดส่วน GMV จาก Affiliate | > 10% (V1+6 เดือน) | |
| M-13 | ต้นทุน Affiliate ต่อ booking vs paid ads CAC | Affiliate ถูกกว่า ≥ 30% | ตัวเลขตัดสิน ไม่ใช่กระแส |
| M-14 | สัดส่วน GMV ผ่าน Channel Partner | > 25% (V1+12 เดือน) | หัวใจของ D-13 |
| M-15 | โรงแรม direct contract ที่ active | 20 (MVP) → 100 (V1+6 เดือน) | supply โตโดย headcount ไม่โต |
| M-16 | Conversion ผู้ใช้ภาษาที่ไม่ใช่ไทย เทียบผู้ใช้ไทย | ≥ 80% ของ baseline ไทย | multi-language เป็นของจริง |
| **M-17 (V3)** | **Support Bot deflection rate** | **> 60% ของบทสนทนาจบโดยไม่ต้องถึงคน โดย CSAT หลังแชท ≥ 4/5** | deflection สูงแต่ CSAT ต่ำ = บอทไล่ลูกค้า — สองตัวต้องผ่านคู่กัน (P-22) |
| **M-18 (V3)** | **Human Handoff quality** | **เวลาถึงคนหลังกดขอ < 5 นาที (เวลาทำการ) · bot ไม่ตอบวนเกิน 2 ครั้งก่อนเสนอ handoff** | anti-pain P-13/P-22 |
| **M-19 (V3)** | **Concierge conversion** | **session ที่ใช้ Voy Concierge มี look-to-book ≥ 2× ของ search ปกติ** | วัด V1 — ถ้าไม่ถึง แปลว่า Concierge เป็นของเล่น ไม่ใช่ conversion engine |
| **M-20 (V3)** | **Points health** | **redemption rate 40–70% · repeat booking ของ member ที่มี points > baseline +25%** | redemption ต่ำ = ลูกค้าไม่เห็นค่า, สูงเกิน = ต้นทุนกัดกำไร — liability ดูใน F-ADM-13 |
| **M-21 (V3)** | **Member → Creator activation** | **≥ 3% ของ active member เปิด Creator Program ใน 6 เดือนแรก (V1) และ ≥ 30% ของกลุ่มนั้นมี booking ผ่านลิงก์อย่างน้อย 1 ครั้ง** | วัด D-20 |
| **M-22 (V3)** | **Community health (V2)** | **feed→product conversion วัดได้ · UGC ผ่าน moderation ใน SLA ≥ 95% · report rate < 1% ของโพสต์** | คุณภาพก่อนปริมาณ |
| **M-23 (V3.1)** | **Guarantee / Disruption resolution** | **disruption ที่หน้างานแก้สำเร็จโดยลูกค้าไม่ต้องตามเอง > 90% · median เวลาแก้ disruption หน้างาน < 30 นาที · settle-on-check-in coverage = % ของ booking ที่ใช้กลไกนี้** | anti-pain RP-1 — ตัวเลขที่กล้าโชว์ public แทน "วังวนคืนเงิน" ของคู่แข่ง |
| **M-24 (V3.1)** | **Corridor health (มาเลย์/อินเดีย)** | **conversion + GMV share ต่อ corridor ใหม่ ≥ baseline ที่ตั้ง · % ธุรกรรมผ่าน Local QR · FX-related complaints ≈ 0** | วัด D-22 — ถ้า corridor ใหม่ไม่โต แปลว่าอ่านตลาดผิด ต้องทบทวน |
| **M-25 (V3.1)** | **Travel SOS** | **เวลาถึงคนจริงในเคส crisis < 60 วินาที (เวลาทำการ corridor) · ความพอใจหลังเคส crisis ≥ 4.5/5** | anti-pain Human-in-the-Loop — ชน Trip.com Global SOS |

## 13. Phased Roadmap

| | MVP (เดือน 1–4) | V1 (เดือน 5–8) | V2 (เดือน 9+) |
|---|---|---|---|
| Supply โรงแรม | Direct contract 20 แห่ง / 3 จังหวัด (OQ-11) ผ่าน F-ADM-07 + Mock Supplier | **Extranet-lite (F-EXT)** + ขยาย ≥ 100 แห่ง + supplier API ภายนอกรายแรก (ถ้ามีดีล) | Extranet เต็ม + allotment ขยาย |
| Supply ทัวร์ | Direct contract ผ่าน F-ADM-07 | Operator รายที่ 4-10 + on-request automation + Extranet-lite ฝั่งทัวร์ | Extranet ให้ operator key เอง |
| **Supply ใหม่ (D-18)** | — | เตรียมสัญญา/checklist (doc 04 Part D) | **Transfer + ร้านอาหาร นำร่องใน 3 จังหวัดเดิม** |
| **Corridor + ภาษา (D-22 — แก้ลำดับจาก D-14)** | ไทย + อังกฤษ (อังกฤษครอบ inbound มาเลย์/อินเดีย/สิงคโปร์ที่ใช้อังกฤษได้ + โครงสร้าง N ภาษาพร้อม) | **+มาเลเซีย (ms-MY + DuitNow, #1 4.5M) + จีน (zh-CN + Alipay/UnionPay)** ครบชุด | **+อินเดีย (hi/en-IN + UPI + diet/family filters) + ญี่ปุ่น/เกาหลี (+JCB)** |
| **Payment (D-22)** | บัตร + PromptPay (True Price, ชาร์จ THB) | **+ DuitNow + Alipay+/UnionPay + ผ่อนชำระ (Local QR ผ่าน acquirer ไทย — OQ-19)** | **+ UPI + QRIS/PayNow + JCB** |
| **Asiavoy Guarantee (D-21)** | เขียนโครง state/ledger + Check-in Verification (settle ตามรอบเดิมไปก่อน) | **เปิด F-GRT-01..04 เต็ม (gate: OQ-18) + Travel SOS F-AI-08** | Trip Protection เต็ม (F-GRT-04 multi-item) |
| Channel Partner (D-13) | Freeze สเปก Channel API + deep-link พร้อมใช้ | เปิด Channel API + partner นำร่อง 1–2 ราย (gate: OQ-10) | ประเมิน white-label · partner self-service |
| Funnel | F-CORE-01..08, 10, 12, 13, 15, 16, 17, 18 + F-HTL-01..06 + F-TUR-01..06 | F-CORE-14 (reviews + AI summary), LINE voucher, ผ่อนชำระ | Packages, **mobile app (React Native — D-19)** |
| **Voy AI (D-16/D-23)** | **F-AI-01 Support Bot (web widget, TH/EN) + F-ADM-15 lite** | **F-AI-02 Concierge เต็ม + F-AI-03 Review Summary + F-AI-04 Listing Assistant + F-AI-05 Ops Copilot เริ่ม + F-AI-08 Travel SOS + Support Bot ใน LINE OA + zh-CN/ms-MY** | F-AI-06 Content Kit + F-AI-07 AI Moderation + F-AI-09 Price Confidence |
| **Honest Rewards (D-15)** | **F-LOY-01 Points earn/burn + ledger + F-ADM-13 lite** | **F-LOY-02 Stamps + F-LOY-03 Tiers + F-LOY-04 expiry + notification** | Loyalty ผูก community (stamp ในโปรไฟล์/feed) |
| Affiliate / Creator (D-10/D-20) | F-AFF-02 attribution capture (เหมือนเดิม) | **เปิดเต็ม: F-AFF-01..05 + F-AFF-06 (1-click member→creator) + BR-TIER + F-ADM-12** | Deep link API + Content Kit |
| **Community (D-17)** | — | **F-COM-01 Share Card** | **F-COM-02..05 Travel Feed เต็ม + F-ADM-14 Moderation** |
| **Trip Builder (D-18)** | — | **F-TRP-01 Trip Plan (โรงแรม+ทัวร์) + F-TRP-02 Concierge ช่วยร่าง** | **F-TRP-03 Transfer + F-TRP-04 Restaurant + F-TRP-05 Travel Essentials (eSIM/transit)** |
| Mobile (D-19) | Responsive 390px-first + PWA-lite (offline voucher) | **PWA เต็ม: installable + web push** | **React Native app** |
| Back-office | F-ADM-01..05, 07, 08(lite), 09, 13(lite), 15(lite) | F-ADM-06, 10, 11, 12, 13, 15 เต็ม + recon auto | F-ADM-14 + Extranet module |
| Compliance gate | จดบริษัท+VAT, DBD, ใบอนุญาตนำเที่ยว (เริ่มยื่นเดือน 1), privacy/consent (รวม AI chat), ตอบ OQ-05 | e-Tax จริง, DSR queue, ตอบ OQ-14 (points) ก่อนเปิด F-LOY เต็ม, OQ-09 ก่อนเปิด Creator, **ตอบ OQ-18 (escrow/Guarantee) ก่อนเปิด F-GRT + OQ-19 (Local QR) ก่อนเปิด corridor มาเลย์** | ตอบ OQ-15 (transport) + OQ-16 (UGC) + OQ-20 (wellness) ก่อนเปิด feature นั้น |
| Exit criteria | จอง end-to-end ผ่าน mock ✓ + โรงแรม direct ≥ 20 และทัวร์ ≥ 10 ขายจริง, M-05/M-07 อยู่ในเป้า 4 สัปดาห์ติด, **Support Bot deflection ≥ 40% โดย CSAT ≥ 4/5 (ช่วง soft launch)** | M-01..M-08 ครบเป้า + Channel Partner LOI ≥ 1 + **corridor มาเลย์+จีนเปิดแล้ว (M-16 ≥ 80%, M-24 ในเป้า)** + **F-GRT เปิด + M-23 ในเป้า + M-25 (SOS < 60s)** + M-17/M-19/M-20 อยู่ในเป้า | — |

> ⚠️ **Dependency วิกฤต:** ใบอนุญาตนำเที่ยว (กรมการท่องเที่ยว) ต้องเริ่มยื่นทันทีที่จดบริษัทเสร็จ — ถ้าช้า ฝั่งทัวร์เปิดขายไม่ได้ทั้ง vertical (ดู doc 05 §1) — และ Trip Plan ที่รวมห้อง+กิจกรรม/รถถือเป็นแพ็กเกจนำเที่ยวชัดเจน (C-TRN-02) จึงต้องมีใบอนุญาตก่อนเปิด F-TRP เช่นกัน

## 14. Assumptions & Open Questions

**Assumptions (ถ้าผิด ให้ escalate เป็น decision ใหม่):**
- A-01 (V2): โรงแรม direct contract ยอมให้ net rate + อัปเดตราคา/ห้องว่างสม่ำเสมอ — Extranet-lite คือคำตอบเชิงระบบ
- A-02: ทัวร์ direct-contract หาได้ ≥ 10 โปรแกรมคุณภาพใน 3 จังหวัดนำร่องก่อน launch
- A-03: ทีม dev เริ่มต้น 2–4 คน + AI coding agents (ผูก ADR-10/OQ-08)
- A-04: งบ infra MVP ≤ 35,000 บาท/เดือน (ผูก ADR-12 — V3 ขยับจาก 30k เพราะ AI infra)
- A-05: มี creator สายเที่ยวไทยสนใจเข้าร่วม ≥ 30 รายใน 3 เดือนแรกของ V1 (Creator Program 1-click ทำให้เป้านี้ง่ายขึ้น — M-21 เป็นตัววัดแทน)
- A-06 (V2): มี Channel Partner อย่างน้อย 1 รายเซ็น LOI ภายในจบ V1 (OQ-10)
- A-07 (V2): คุณภาพ MT + human review ภาษาจีนอยู่ระดับใช้งานจริง (M-16 ≥ 80%)
- **A-08 (V3):** ต้นทุน AI ต่อ booking (token + infra) ≤ 5% ของ markup เฉลี่ยต่อ booking เมื่อระบบนิ่ง — ถ้าเกิน ให้ปรับ model routing/cache ก่อนพิจารณาลด scope (OQ-13, BR-AI-06)
- **A-09 (V3):** Voy Points แบบ closed-loop (ไม่ cash-out/โอน) อยู่นอกขอบเขต e-money — ถ้าที่ปรึกษาเห็นต่าง (OQ-14) ให้ปรับเป็นคูปองส่วนลดอัตโนมัติแทน (mechanic เดิม UX เดิม โครงกฎหมายต่าง)
- **A-10 (V3):** มี content จาก creator พอ (≥ 200 โพสต์คุณภาพ) ก่อนเปิด Travel Feed สาธารณะ — ถ้าไม่ถึง เลื่อน F-COM-02 ออกไปจน liquidity พอ (D-17)
- **A-11 (V3.1):** โรงแรม direct contract ยอมรับเงื่อนไข **settle-on-check-in** (หรือมัดจำบางส่วน) แลกกับการที่เราการันตีจ่ายเมื่อแขกมาถึงจริง (ลดความเสี่ยง no-show ฝั่งโรงแรม) — ถ้าโรงแรมส่วนใหญ่ยืนยันต้องรับเงินล่วงหน้า ให้คง settle ตามรอบสำหรับรายนั้น และจำกัด Guarantee เป็น "คืนเงินจาก balance เราเอง" (ยังทำได้ แต่ความเสี่ยงเงินทุนหมุนเวียนสูงขึ้น — ผูก OQ-18)
- **A-12 (V3.1):** acquirer ไทยให้รับ DuitNow ได้ใน V1 และ UPI ได้ใน V2 ในเงื่อนไขค่าธรรมเนียมที่รับได้ (OQ-19) — ถ้าไม่ได้ corridor นั้นยังเปิดได้ด้วยบัตร/ภาษา/คอนเทนต์ก่อน แล้วเติม Local QR ภายหลัง (payment ไม่ block การเปิด corridor)

**Open Questions:** ดู [README §6](../README.md#6-open-questions-register) — V3: OQ-13 (AI cost), OQ-14 (points/e-money), OQ-15 (transport), OQ-16 (UGC), OQ-17 (LINE bot) · **V3.1: OQ-18 (escrow/Guarantee กฎหมาย+PSP+supplier), OQ-19 (Local QR rails), OQ-20 (wellness vertical)**

---

## 15. Affiliate / Creator Program (F-AFF) — ขายผ่านผู้แนะนำ

> **โมเดล (D-10 + D-20):** single-tier tracking link — creator/เจ้าของเพจ/สมาชิกทั่วไป แชร์ลิงก์ → ลูกค้าจองภายใน 30 วัน → Affiliate ได้ % ของ **Markup ที่เกิดจริง** ตาม **Commission Tier ของตัวเอง** (ผลงานยิ่งดี % ยิ่งสูง — BR-TIER) · **V3 เพิ่ม Creator Program**: สมาชิกทุกคนเปิดเป็น Affiliate ได้ 1 คลิกจาก member dashboard — เปลี่ยนลูกค้าที่ชอบแชร์อยู่แล้วให้เป็นแขนขาการตลาดที่จ่ายตามผลจริงเท่านั้น (P-24)
>
> **Phase:** MVP เก็บ attribution อย่างเดียว · V1 เปิดโปรแกรมเต็ม (gate: OQ-09 + A-05)

### 15.1 Feature Specs (F-AFF)

| ID | Feature | สเปกย่อ + เกณฑ์ตรวจรับ | Phase |
|----|---------|--------------------------|-------|
| F-AFF-01 | Affiliate Signup + KYC | สมัครออนไลน์: ชื่อ-เลขบัตร ปชช./เลขนิติบุคคล (จำเป็นต่อหัก ณ ที่จ่าย — C-TAX-06), ช่องทางรับเงิน, ช่องทางหลักที่จะโปรโมท · สถานะ: pending → approved (ผ่าน F-ADM-12) · ยอมรับ ToS ที่มีข้อบังคับ disclosure (C-CP-05) | V1 |
| F-AFF-02 | Tracking Link + Attribution | ลิงก์/QR ต่อ affiliate (`?ref={code}`) + deep link · click log + first-party cookie 30 วัน · last-click ชนะ · snapshot `affiliate_id` ลง booking · ✓ ลิงก์ใช้ได้ใน LINE in-app browser | **MVP (capture)** / V1 (UI สร้างลิงก์) |
| F-AFF-03 | Affiliate Dashboard | ยอดคลิก, conversion, Affiliate Commission สะสม (pending/confirmed/paid), ประวัติ payout + เอกสารภาษี · **V3: Commission Tier ปัจจุบัน + progress สู่ tier ถัดไป (ตัวเลขจริง ไม่มี gauge ปลอม)** · ✓ ตัวเลขตรงกับ admin console เสมอ | V1 |
| F-AFF-04 | Link Generator | จากหน้า product ใดๆ: ลิงก์สั้น + QR + รูปการ์ดแชร์ ภายใน 3 คลิก | V1 |
| F-AFF-05 | Payout | รอบเดือน (ทุกวันที่ 15), ขั้นต่ำ 500 บาท, โอน PromptPay/บัญชี · หักภาษี ณ ที่จ่าย + ออก 50 ทวิ ดาวน์โหลดได้ (OQ-09) | V1 |
| F-AFF-06 | **(V3) Creator Program 1-click** | สมาชิก login แล้วกด "เปิดโหมด Creator" ใน dashboard → ได้ ref code + Link Generator ทันที (สถานะ active-unverified) · **KYC บังคับเมื่อยอดสะสมถึงเกณฑ์ payout ครั้งแรก** (500 บาท) — ลด friction แต่เงินออกต้องผ่าน KYC เสมอ · แชร์จาก voucher/Stamp/Trip Plan = ลิงก์ติด ref ของตัวเองอัตโนมัติ · ✓ จากกดเปิดถึงได้ลิงก์แรก < 60 วินาที | V1 |

### 15.2 Business Rules (BR-AFF + BR-TIER)

| ID | Rule |
|----|------|
| BR-AFF-01 | **ฐานคำนวณ = Markup ที่เกิดจริงหลังหักส่วนลด coupon/points** — อัตราตาม Commission Tier (BR-TIER-01) · ห้ามคิดจาก GMV (margin พังโดยไม่รู้ตัว) |
| BR-AFF-02 | **Attribution:** last-click ภายใน 30 วัน · ref ใหม่ทับ ref เก่า · จองหลัง cookie หมดอายุ = organic · ลูกค้าใช้ coupon ด้วย → ได้ทั้งคู่ (Affiliate Commission คิดจาก Markup หลังหักส่วนลดแล้ว — กันเบิ้ลโดยสูตร) |
| BR-AFF-03 | **Accrual lifecycle:** CONFIRMED → `pending` · COMPLETED → `confirmed` (พร้อมจ่ายรอบถัดไป) · ยกเลิก/refund ก่อน complete → **Clawback อัตโนมัติ** |
| BR-AFF-04 | **Fraud rules:** self-booking (email/เบอร์/payment fingerprint ตรงกับ affiliate) = ไม่นับ + flag · click ผิดปกติไม่นับ · จองแล้วยกเลิกซ้ำๆ → ระงับ + คิวตรวจ F-ADM-12 — **V3: ใช้กับ Creator Program เข้มเป็นพิเศษ (การจองของตัวเองได้ Voy Points ตามปกติอยู่แล้ว — ไม่มีเหตุให้นับเป็น commission)** |
| BR-AFF-05 | **Single-tier เท่านั้น** — ไม่มีค่าตอบแทนจากการชวน affiliate ต่อกันเป็นชั้นๆ (D-10, C-CP-06) — Commission Tier (BR-TIER) คือขั้นอัตราจากผลงาน*ตัวเอง* ไม่เกี่ยวกับการชวนใคร |
| BR-AFF-06 | ทุก transaction ของ Affiliate Commission (accrue/clawback/payout) เป็น **append-only ledger** — แก้ยอดตรงๆ ไม่ได้ ต้อง adjust ด้วย entry ใหม่ + เหตุผล (สอดคล้อง NFR-08) |
| **BR-TIER-01 (V3)** | **Commission Tier จากผลงานตัวเอง rolling 90 วัน** (ค่าเริ่มต้น — config ใน F-ADM-12): Starter = 20% ของ Markup · Rising = 25% (booking ≥ 30 หรือ markup สะสม ≥ 50,000 บาท) · Pro = 30% (booking ≥ 100 หรือ markup สะสม ≥ 200,000 บาท) |
| **BR-TIER-02 (V3)** | คำนวณ tier อัตโนมัติรายวัน · อัตราใหม่มีผลกับ booking ที่เกิด*หลัง*เปลี่ยน tier (rate snapshot ตอน accrue — ไม่คิดย้อนหลัง) · เลื่อนลงได้เมื่อผลงานหลุดเกณฑ์ (แจ้งล่วงหน้า 7 วัน) |
| **BR-TIER-03 (V3)** | ห้ามมีกลไกใดให้ % จากยอดของ affiliate รายอื่น — ยืนยัน BR-AFF-05 เชิงสถาปัตยกรรม (ไม่มีตาราง/ฟิลด์ referral ระหว่าง affiliate) |

---

## 16. Channel Partner Program (F-CHN) — B2B2C [V2]

> **โมเดล (D-13):** Platform ที่มีฐานลูกค้าใช้งานอยู่แล้ว (แอปธนาคาร, สายการบิน, loyalty program, super-app) ขาย inventory ของ Asiavoy ให้ลูกค้าปลายทางของเขาผ่าน **Channel API** — เราเป็นผู้รับผิดชอบ fulfillment/voucher/ซัพพอร์ตทั้งหมด · ส่วนแบ่ง partner คิดจาก **Markup ที่เกิดจริง** บน ledger โครงสร้างเดียวกับ Affiliate (ADR-15/16)
>
> **ขอบเขตที่ไม่ใช่:** ไม่ใช่ B2B bedbank (partner ห้ามขายต่อให้ agent อีกทอด) · ไม่ใช่ white-label เต็มรูปแบบ (V2+ ค่อยประเมิน)

### 16.1 Feature Specs (F-CHN)

| ID | Feature | สเปกย่อ + เกณฑ์ตรวจรับ | Phase |
|----|---------|--------------------------|-------|
| F-CHN-01 | Channel API | REST contract ชุดเดียวกับ frontend เรา (ADR-08): search/quote/book/cancel/booking-status + partner API key, scoped rate limit, idempotency key ต่อ channel · ✓ partner integrate จบได้ใน 1 sprint ด้วย docs อย่างเดียว | สเปก freeze ใน MVP · เปิดใช้ V1 |
| F-CHN-02 | Deep-link Integration | Partner ฝังลิงก์/banner เข้า funnel ของเรา พร้อม channel attribution (rails เดียวกับ F-AFF-02) | MVP (โครงสร้าง) · ใช้จริงเมื่อมี partner |
| F-CHN-03 | Per-channel Pricing | Markup rule มิติ channel: ราคา/โปรเฉพาะลูกค้า partner ได้ โดยเคารพ Price Floor เสมอ · ✓ ราคา channel ไม่หลุดไปโชว์ช่องทางอื่น | V1 |
| F-CHN-04 | Channel Webhook + Recon Report | Webhook แจ้งสถานะ booking เข้าระบบ partner (signature + retry) · รายงาน reconcile รายเดือนต่อ channel | V1 |
| F-CHN-05 | Channel Console (ฝั่งเรา) | สร้าง/ระงับ channel, ตั้งส่วนแบ่ง+pricing rules, ดู health, อนุมัติ settlement — audit log ทุก action | V1 |

### 16.2 Business Rules (BR-CHN)

| ID | Rule |
|----|------|
| BR-CHN-01 | ส่วนแบ่ง channel = % ของ Markup ที่เกิดจริง — ห้ามตกลงแบ่งจาก GMV หรือ fee คงที่ต่อ booking โดยไม่ผ่าน decision ใหม่ |
| BR-CHN-02 | Attribution: booking ผ่าน Channel API ผูก channel โดยตรง (ไม่ใช้ cookie) · deep-link ใช้กลไก BR-AFF-02 แต่ channel ชนะ affiliate ถ้าซ้อนกัน |
| BR-CHN-03 | Settlement รายเดือนพร้อมเอกสารภาษีครบ · clawback เมื่อ refund เหมือน BR-AFF-03 |
| BR-CHN-04 | ทุก channel มี SLA ฝั่งเรา (uptime API, เวลา confirm) เขียนในสัญญา — และ rate limit ฝั่งเขา |

---

## 17. Supplier Self-Service — Extranet-lite (F-EXT) [V1]

> **ทำไมสำคัญ:** supply หลัก = direct contract (D-12) ความสดของราคา/ห้องว่างคือความเสี่ยงอันดับหนึ่ง (A-01) — Extranet-lite ย้ายภาระจากทีมเราไปให้ supplier ทำเอง = supply โตได้โดย headcount ไม่โต (M-15) · **V3: Listing Assistant (F-AI-04) ลดงานเขียน content ของ supplier ลงอีกชั้น — persona คุณนิด**

| ID | Feature | สเปกย่อ + เกณฑ์ตรวจรับ | Phase |
|----|---------|--------------------------|-------|
| F-EXT-01 | Supplier Login + Workspace | บัญชีต่อ property/operator (เชิญโดยทีมเรา — ไม่มี self-signup ใน V1), 2FA, ภาษาไทย/อังกฤษ · เห็นเฉพาะ product ของตัวเอง | V1 |
| F-EXT-02 | Rate & Availability Editor | แก้ราคาต่อวัน, เปิด/ปิดห้องว่าง (allotment ภายใน), stop-sell, ปิดรอบทัวร์ — มีผลทันทีหลัง save + log ทุกการแก้ · ✓ โรงแรมที่ไม่เก่งคอมทำได้บนมือถือ | V1 |
| F-EXT-03 | Booking List + Voucher Verify | รายการ booking ของ property ตัวเอง (เลขยืนยัน, ชื่อ guest, สถานะ) + สแกน/ค้น voucher — ตอบ P-15 จากฝั่ง supplier | V1 |
| F-EXT-04 | Full Extranet | content จัดการเอง, rate plans ซับซ้อน, สัญญา/รายงาน settlement, API push availability | V2 |
| F-EXT-05 | **(V3) Listing Assistant ใน Extranet** | ปุ่ม "ช่วยเขียนคำบรรยาย" ใน workspace → เรียก F-AI-04: สร้าง draft จาก structured facts + รูปของ property เป็นภาษาที่เปิดขาย → supplier ตรวจ/แก้ → **เข้าคิว review F-ADM-06 ก่อนขึ้นจริงเสมอ** (C-AI-05) · ✓ โรงแรมได้ draft 3 ภาษาใน < 2 นาที | V1 (TH/EN) → V2 (ทุก locale) |

---

## 18. Voy AI (F-AI) — AI ที่ตอบจากข้อมูลจริง จองได้จริง ส่งต่อคนได้เสมอ [V3 ใหม่ — D-16]

> **ทำไมเป็น killing feature ที่เจ้าตลาดตามยาก:** (1) นโยบาย/เงื่อนไข/facility ของเราเป็น **structured data** (ADR-06) → Voy ตอบเรื่องพวกนี้ด้วยการ*ส่ง component ที่ render แล้ว* ไม่ใช่ให้โมเดล generate — **ผิดความหมายไม่ได้โดยโครงสร้าง** (2) API เราเป็น **contract-first** (ADR-08) → Voy ใช้ tool-use ผ่าน `/v1` ชุดเดียวกับ frontend — ค้นหา/quote/ประกอบ Trip Plan ได้จริงด้วย authorization scope ของ user คนนั้น (3) ทุก surface มี **Human Handoff** — เราแก้ pain P-13/P-22 ไม่ใช่ผลิตซ้ำ
>
> **ขอบเขตที่ไม่ใช่:** Voy ไม่ใช่ระบบอัตโนมัติทางการเงิน — ไม่จ่ายเงิน ไม่ confirm ไม่ cancel ไม่ refund ด้วยตัวเอง (BR-AI-04) · ไม่ใช่ general chatbot — ตอบเฉพาะโดเมนการเดินทาง/การจองบนแพลตฟอร์ม

### 18.1 Feature Specs (F-AI)

| ID | Feature | สเปกย่อ + เกณฑ์ตรวจรับ | Phase |
|----|---------|--------------------------|-------|
| F-AI-01 | **Voy Support Bot** | Web widget (ทุกหน้า + /help): ตอบ FAQ, นโยบายยกเลิก/เงื่อนไขของ booking ตัวเอง (render จาก structured data), สถานะ booking/refund (ลูกค้า auth หรือยืนยันตัวด้วย booking ref + email/เบอร์), วิธีใช้งานแพลตฟอร์ม · ภาษา TH/EN (MVP) → zh-CN (V1) · **Human Handoff ≤ 1 แตะทุกจังหวะ** → คิว F-ADM-15 + LINE OA พร้อม transcript · ✓ ถามนโยบายยกเลิกของ booking ตัวเอง ได้คำตอบตรงกับหน้า policy 100% (เพราะเป็น component เดียวกัน) · ✓ ไม่ตอบวนเกิน 2 ครั้ง — ครั้งที่ 3 เสนอ handoff อัตโนมัติ (M-18) | **MVP** (web) → V1 (LINE OA — OQ-17) |
| F-AI-02 | **Voy Concierge** | ค้นหา/วางแผนด้วยภาษาธรรมชาติ: "ทะเลใกล้กรุงเทพ งบหมื่นนึง ศุกร์-อาทิตย์ 2 คน" → tool-use เรียก search/quote API จริง → เสนอตัวเลือกเป็นการ์ด (ResultCard เดิม — ราคา all-in จริง) → เทียบตัวเลือก ("สองที่นี่ต่างกันยังไง") → **ประกอบ Trip Plan (F-TRP-01) → ส่งเข้า checkout ปกติ** · multi-turn จำ context ใน session · ✓ ราคาที่ Voy แสดงทุกตัวเลขมาจาก API response — ไม่มีตัวเลขจากโมเดล · ✓ M-19: conversion ≥ 2× search ปกติ | V1 |
| F-AI-03 | **Review Summary** | สรุปรีวิว verified ต่อ property/tour: จุดที่คนชม/บ่นบ่อย แยกตามกลุ่ม (ครอบครัว/คู่รัก) · ติดป้าย "สรุปโดย AI จากรีวิว {N} รายการ" · regenerate เมื่อรีวิวใหม่ ≥ threshold · ✓ ทุกประเด็นในสรุป trace กลับรีวิวต้นทางได้ | V1 |
| F-AI-04 | **Listing Assistant** | (ใช้ผ่าน F-EXT-05 และ F-ADM-07) สร้าง draft คำบรรยาย property/tour จาก structured facts + รูป (vision) เป็นทุกภาษาที่เปิดขาย · เข้าคิว F-ADM-06 เสมอ — ไม่มีทาง publish ตรง (C-AI-05) · ✓ draft ไม่มี claim ที่ไม่อยู่ใน facts (เช่น ไม่เขียน "ติดทะเล" ถ้า attribute ไม่มี) | V1 |
| F-AI-05 | **Ops Copilot** | ใน F-ADM: สรุปเคส CONFIRM_FAILED/refund queue เป็นภาษาคน + เสนอ next action ตาม SOP, ร่างข้อความตอบลูกค้า (**คนกดส่งเสมอ**), แปล/สรุป special requests ส่งโรงแรม · ✓ ทุก action ที่ AI เสนอ ต้องเป็น action ที่มีปุ่มอยู่แล้วใน console (ไม่มี privileged path ใหม่) | V1 (สรุป+ร่าง) → V2 (ครบ) |
| F-AI-06 | **Creator Content Kit** | จาก trip ที่ COMPLETED ของ creator: ร่างแคปชัน + เลือกรูป + การ์ดแชร์พร้อมลิงก์ ref ของตัวเอง · ผู้ใช้แก้ได้ก่อนโพสต์/แชร์ · ติดป้ายตาม C-UGC-04 อัตโนมัติ | V2 |
| F-AI-07 | **AI Moderation Assist** | pre-screen Community Post/comment/รูป → risk score + เหตุผล → คิว F-ADM-14 (สูง = ซ่อนไว้ก่อน, ต่ำ = ผ่าน + สุ่มตรวจ) · ✓ ไม่มี auto-ban โดยไม่มีคนยืนยัน | V2 |
| **F-AI-08 (V3.1)** | **Travel SOS (crisis tier)** | Voy ตรวจจับเหตุฉุกเฉินสูง (เช็คอินไม่ได้, ตกค้าง, ห้องไม่ตรงปก, ความปลอดภัย) → จัด session เป็น **crisis** → routing ด่วนไปคนจริงในภาษา corridor (ข้าม bot loop ทันที — ไม่ใช่ handoff ปกติ) + เปิด **Disruption case (F-GRT-03)** ให้ ops กดคืนเงิน/จองใหม่ได้เลย · ปุ่ม SOS ตรงในหน้า booking/voucher ระหว่างเดินทาง · ✓ เวลาถึงคนจริง < 60 วินาที (เวลาทำการ corridor) · ✓ คนที่รับมี pre-authorized authority คืนเงิน/จองใหม่ในวงเงินนโยบาย (RBAC — ADR-09) ไม่ต้องรอ supplier (D-23, M-25) | **V1** (พร้อม corridor + Guarantee) |
| **F-AI-09 (V3.1)** | **Price Confidence (Voy)** | Voy แนะนำวัน off-peak ที่ถูกกว่าจากปฏิทินราคา (รับพฤติกรรมจองล่วงหน้า 83 วัน + หา off-peak) · **Price-drop watch:** ถ้าราคา product เดิมตกหลังจอง (refundable) ภายในกรอบเวลา → คืนส่วนต่างเป็น **Voy Points อัตโนมัติ** (reuse F-LOY ledger — BR-PTS) · ✓ ทุกตัวเลขมาจาก price cache จริง (BR-AI-02) ไม่ใช่โมเดลเดา | V2 |

### 18.2 Business Rules (BR-AI)

| ID | Rule |
|----|------|
| BR-AI-01 | **ระบุตัวเสมอ:** ทุก surface ของ Voy แสดงชัดว่าเป็น AI (ชื่อ + ป้าย) + ลิงก์คำอธิบายการใช้ข้อมูล (C-AI-01) |
| BR-AI-02 | **Grounding บังคับ:** ข้อมูลที่กระทบการตัดสินใจซื้อ (ราคา, นโยบาย, เงื่อนไข, availability) ต้องมาจาก structured data / live API เท่านั้น — render เป็น component ฝั่งระบบ ไม่ใช่ข้อความที่โมเดลแต่ง · ไม่มีข้อมูล = ตอบว่าไม่ทราบ + เสนอ handoff — **ห้ามเดา** |
| BR-AI-03 | **Human Handoff:** ปุ่ม "คุยกับคน" ≤ 1 แตะ ทุกจังหวะของบทสนทนา · ส่ง transcript + booking context ครบ (ลูกค้าไม่ต้องเล่าซ้ำ — แก้ P-13) · SLA แสดงชัด: เวลาทำการ < 5 นาที / นอกเวลา แจ้งเวลาคาด · bot ตอบไม่ตรงคำถาม 2 ครั้งติด → เสนอ handoff เองโดยไม่ต้องขอ · **(V3.1) Crisis tier (F-AI-08): เหตุฉุกเฉินสูง → routing ด่วน < 60 วินาที + คนมี pre-authorized refund/rebook authority — ข้าม bot loop ทันที ไม่นับ 2 ครั้ง** |
| BR-AI-04 | **AI ไม่แตะเงิน/state สำคัญ:** tool ที่ Voy เรียกได้ = read + สร้าง draft (search, quote, สร้าง Trip Plan, เตรียมตะกร้า) เท่านั้น · จ่ายเงิน/confirm/cancel/refund ต้องเป็นผู้ใช้กดใน UI ปกติ หรือ ops กดใน console — **ไม่มี tool พวกนี้ให้ AI เรียกแม้แต่ใน prompt** |
| BR-AI-05 | **ข้อมูลแชท:** chat log = ข้อมูลส่วนบุคคล — retention/consent/DSR ตาม C-AI-02 · ส่งให้ LLM provider เท่าที่จำเป็น + มี DPA + opt-out จาก training (ADR-17) |
| BR-AI-06 | **Cost guard:** เพดาน token ต่อ session + ต่อวัน (config) · แตะเพดาน → จำกัดเหลือ Support Bot โหมดสั้น/FAQ + แจ้งทีม (kill switch ใน F-ADM-15) · ต้นทุน AI รายวันขึ้น dashboard F-ADM-08 (A-08, OQ-13) |

---

## 19. Honest Rewards (F-LOY) — แต้มที่มูลค่าเป็นบาทจริง [V3 ใหม่ — D-15]

> **หลักการ (จาก guardrails D-15):** มูลค่าเป็นบาทจริง (1 Point = 1 บาท) · กติกาทั้งโปรแกรมอ่านจบใน 1 นาที · ไม่มี dark pattern (แจ้งหมดอายุล่วงหน้า 30 วัน — ตรงข้าม P-23) · ไม่รก funnel (UX-PR-03/10) — สิ่งนี้คือคำตอบของเราต่อแต้มหลายสกุลของ Trip.com/Agoda ที่ลูกค้าคำนวณมูลค่าไม่ได้
>
> **เงินมาจากไหน:** earn rate คิดเป็นต้นทุนจาก markup (เหมือน coupon — BR-CPN-02) · points ที่ redeem = ส่วนลด ไม่ใช่การจ่ายเงิน (ตัดประเด็น e-money — A-09/OQ-14)

### 19.1 Feature Specs (F-LOY)

| ID | Feature | สเปกย่อ + เกณฑ์ตรวจรับ | Phase |
|----|---------|--------------------------|-------|
| F-LOY-01 | **Voy Points earn/burn + ledger** | Earn: {rate ตาม Member Tier}% ของยอดจ่ายจริง เมื่อ booking **COMPLETED** (สถานะ pending ระหว่างรอ — แสดงแยกชัด) · Burn: ช่องใช้แต้มใน checkout (BR-PTS-03) แสดงเป็นบาทตรงตัว · Balance + ประวัติทุกรายการใน member dashboard · **Earn preview ใน checkout: "จองนี้ได้ {N} Points = ฿{N}"** · ✓ ทุกการเปลี่ยนแปลงแต้มมี ledger entry — SUM(ledger) = balance เสมอ | **MVP** |
| F-LOY-02 | **Stamp Passport** | Travel Stamp อัตโนมัติเมื่อ COMPLETED: ต่อจังหวัด (77) + ประเภทประสบการณ์ (ทะเล/ภูเขา/เมือง/วัฒนธรรม/อาหาร...) · หน้า passport ใน dashboard: แสตมป์ที่ได้ + ที่ยังไม่ได้ (ไม่มี "ภารกิจ" บังคับ — แค่สะสมตามจริง) · แชร์เป็นการ์ดสวยได้ (F-COM-01) · ✓ stamp ออกเฉพาะจาก booking จริง — ไม่มีทางได้จากกิจกรรมอื่น | V1 |
| F-LOY-03 | **Member Tiers** | 3 ระดับจาก booking COMPLETED ใน 12 เดือนย้อนหลัง (ค่าเริ่มต้น — config ใน F-ADM-13): **Member** (เริ่มต้น, earn 1%) → **Explorer** (≥ 3 bookings หรือยอด ≥ 30,000 บาท, earn 1.5%) → **Voyager** (≥ 8 bookings หรือยอด ≥ 100,000 บาท, earn 2% + priority support + early access ดีล) · benefit ทุกข้อเป็นของจริง วัดได้ — ไม่มี benefit ประดับ · แจ้งเลื่อนขึ้น/เตือนก่อนเลื่อนลง (30 วัน) · ✓ เกณฑ์ tier แสดงเป็นตัวเลขชัดบนหน้าเดียว | V1 |
| F-LOY-04 | **Points Expiry + Notification** | อายุ 12 เดือนจากวันที่ได้ (FIFO) · แจ้งเตือน 30 วันก่อนหมดอายุ (LINE/email — F-CORE-11) พร้อมยอดที่จะหมดและลิงก์ใช้งาน · ✓ ไม่มีแต้มหมดอายุโดยไม่เคยถูกแจ้ง (anti-P-23) | V1 |
| F-LOY-05 | **Loyalty Admin** | ดู F-ADM-13 (Loyalty Manager) — earn rate/tier rules/liability report/bonus campaign | MVP (lite) → V1 |

### 19.2 Business Rules (BR-PTS)

| ID | Rule |
|----|------|
| BR-PTS-01 | **Earn:** {tier rate}% ของยอดที่จ่ายจริง (หลังหักส่วนลดทุกชนิด ไม่รวมส่วนที่จ่ายด้วย points) ปัดลงเป็นจำนวนเต็ม Point · default: Member 1% / Explorer 1.5% / Voyager 2% — config ได้ใน F-ADM-13 |
| BR-PTS-02 | **Lifecycle:** booking CONFIRMED → entry สถานะ `pending` · COMPLETED → `available` (ใช้ได้) · ยกเลิก/refund ก่อน complete → ลบ pending (clawback) — โครงสร้างเดียวกับ BR-AFF-03 |
| BR-PTS-03 | **Burn:** ใช้เป็นส่วนลดใน checkout — ขั้นต่ำ 100 Points/ครั้ง, สูงสุด 50% ของยอด booking (config) · 1 Point = 1 บาท เสมอ ไม่มีอัตราอื่น · ใช้ร่วม coupon ได้ (BR-PTS-07) |
| BR-PTS-04 | **Expiry:** 12 เดือน FIFO + แจ้งเตือนล่วงหน้า 30 วัน (C-LOY-02) · การเปลี่ยนกติกาโปรแกรมมีผลล่วงหน้า ≥ 30 วันและไม่ลดมูลค่าแต้มที่มีอยู่ |
| BR-PTS-05 | **Closed-loop เด็ดขาด:** ไม่ cash-out, ไม่โอนระหว่างบัญชี, ไม่ซื้อขาย — บังคับเชิงสถาปัตยกรรม: ไม่มี endpoint/ตารางรองรับ (A-09, OQ-14, C-LOY-01) |
| BR-PTS-06 | **Refund interaction:** booking ที่ redeem points แล้วถูกยกเลิก/refund → คืน points เข้าบัญชี (อายุเดิม) + คืนเงินส่วนที่จ่ายจริงตามช่องทางเดิม (BR-CXL-06) · booking ที่ earn แล้วถูก refund หลังแต้มถูกใช้ไป → clawback เป็นยอดติดลบ หักจาก earn ถัดไป (pattern adversarial #11) |
| BR-PTS-07 | **Stacking:** ลำดับส่วนลด: coupon → points · Affiliate Commission คิดจาก Markup หลังหักทุกส่วนลด (BR-AFF-01) — กันเบิ้ลโดยสูตร ไม่ใช่โดยกฎ |
| BR-PTS-08 | **Audit + liability:** points ledger เป็น append-only (NFR-08) · ยอดแต้มคงค้างทั้งระบบ (liability) ขึ้นรายงาน F-ADM-13 ทุกวัน + ตั้ง alert เมื่อโตผิดปกติ |

---

## 20. Community (F-COM) — ชุมชนนักเดินทางตัวจริง [V3 ใหม่ — D-17]

> **หลักการ:** ทุกโพสต์ผูกกับ booking ที่ COMPLETED (verified — สอดคล้อง C-CP-04) · เรียง recency + คุณภาพ ไม่มี engagement-bait algorithm · ลิงก์ในโพสต์ = product ภายในแพลตฟอร์ม + disclosure อัตโนมัติเมื่อเป็นลิงก์รายได้ (C-UGC-04) — community ที่เป็นทั้ง retention loop, supply คอนเทนต์ให้ creator, และ SEO surface
>
> **Phasing (D-17):** V1 = Share Card (ของแชร์ออกนอก) · V2 = Travel Feed เต็ม (เมื่อ content liquidity พอ — A-10)

### 20.1 Feature Specs (F-COM)

| ID | Feature | สเปกย่อ + เกณฑ์ตรวจรับ | Phase |
|----|---------|--------------------------|-------|
| F-COM-01 | **Share Card** | จาก voucher / Stamp Passport / Trip Plan: สร้างการ์ดรูปสวยพร้อมแชร์ (LINE/IG/TikTok) + ลิงก์กลับ product/trip · creator = ลิงก์ติด ref ตัวเองอัตโนมัติ (F-AFF-06) · ✓ สร้างการ์ดได้ใน ≤ 2 แตะจาก voucher | V1 |
| F-COM-02 | **Travel Feed** | โพสต์: รูป (≤ 10) + ข้อความ + tag สถานที่/product จาก trip ที่ COMPLETED ของตัวเอง · badge "เดินทางจริง {เดือน ปี}" ทุกโพสต์ · feed หน้า /community: เรียง recency + quality score (เปิดเผยเกณฑ์: ความครบของโพสต์ + report ต่ำ — ไม่มี engagement weight) · แท็บ "ตามจังหวัด" ผูกกับ destination pages (SEO — F-CORE-16) | V2 |
| F-COM-03 | **Like / Comment / Follow** | Like + comment (member เท่านั้น) + follow creator · แจ้งเตือนรวมเป็น digest (ไม่ spam — F-CORE-11) · ✓ ไม่มี counter ปลอม/บอท seed | V2 |
| F-COM-04 | **Report + Moderation flow** | ปุ่ม report ทุกโพสต์/comment (หมวด: spam/หลอกลวง/ไม่เหมาะสม/ละเมิดสิทธิ์) → F-ADM-14 · โพสต์แรกของ user = pre-moderation, ถัดไป post-moderation + AI screen (F-AI-07) · takedown ตาม C-UGC-01 | V2 |
| F-COM-05 | **Creator Profile** | หน้าโปรไฟล์สาธารณะ: โพสต์, Stamp ที่เลือกโชว์, จำนวนทริปจริง · SEO-indexable · ลิงก์ product ใน profile = ref ของ creator | V2 |

### 20.2 Business Rules (BR-COM)

| ID | Rule |
|----|------|
| BR-COM-01 | โพสต์ได้เฉพาะผู้ที่มี booking COMPLETED ของสถานที่/ทริปนั้น — verified by design (C-CP-04) |
| BR-COM-02 | โพสต์แรก = pre-moderation (ตรวจก่อนเผยแพร่) · ถัดไป = เผยแพร่ทันที + AI screen (F-AI-07) + สุ่มตรวจ |
| BR-COM-03 | ลิงก์ในโพสต์/comment = internal product link เท่านั้น (ไม่มี external URL — กัน phishing/spam โดยโครงสร้าง) · ลิงก์ของ creator ติดป้าย "ลิงก์รับค่าแนะนำ" อัตโนมัติ (C-UGC-04) |
| BR-COM-04 | report ≥ 3 ราย หรือ AI risk สูง → ซ่อนชั่วคราวอัตโนมัติ + เข้าคิวตรวจภายใน SLA (M-22) — การลบถาวร/แบน ต้องเป็นคนตัดสิน |
| BR-COM-05 | เนื้อหาที่ลบ: soft-delete + เก็บหลักฐานตามภาระกฎหมาย (C-UGC-01) — ไม่ hard delete จนพ้นกำหนด |

---

## 21. Trip Builder (F-TRP) — ประกอบทริปจบในที่เดียว [V3 ใหม่ — D-18]

> **โจทย์:** แก้ P-21 (เปิดสิบแท็บ) — กระดานเดียวประกอบ โรงแรม + ทัวร์ (+ transfer + ร้านอาหารใน V2) เห็นราคารวม all-in แชร์ได้ จองทั้งชุด · Voy Concierge ช่วยร่างแผนจากโจทย์ภาษาคน (F-AI-02)
>
> **โครงสร้างที่ทำให้ง่าย:** Booking รองรับหลาย Booking Item อยู่แล้ว — จอง Trip Plan = 1 Booking ที่มีหลาย item · vertical ใหม่เข้า canonical model + DirectInventoryAdapter เดิม (D-07 จ่ายผลตอบแทนอีกครั้ง)

### 21.1 Feature Specs (F-TRP)

| ID | Feature | สเปกย่อ + เกณฑ์ตรวจรับ | Phase |
|----|---------|--------------------------|-------|
| F-TRP-01 | **Trip Plan** | กระดานทริปต่อวัน: เพิ่มโรงแรม (คืนที่พัก) + ทัวร์ (รอบ) จากปุ่ม "เพิ่มลงทริป" บนหน้า product · เห็นราคารวม all-in ทุกชิ้น + ตำแหน่งบนแผนที่รวม · แชร์เป็นลิงก์ (read-only + ปุ่ม copy แผนไปแก้เอง) · **จองทั้งชุด:** quote ทุกชิ้นพร้อมกัน → 1 Booking หลาย Booking Item → ชิ้นไหน sold-out ระหว่าง quote = แจ้งชัด เลือกตัด/แทนได้ก่อนจ่าย (ขยาย F-CORE-17) · ✓ ราคารวมบนกระดาน = ผลรวม quote จริง ณ เวลาจอง | V1 |
| F-TRP-02 | **Concierge-assisted Builder** | ใน Trip Builder มี Voy: "จัด 3 วัน 2 คืนเชียงใหม่ งบ 8,000 สายธรรมชาติ" → draft Trip Plan จาก inventory จริง (tool-use — BR-AI-04: แค่ draft ไม่จอง) → ผู้ใช้แก้/สลับ/ลบได้ทุกชิ้น · ✓ ทุกรายการใน draft กดดูหน้า product จริงได้ | V1 |
| F-TRP-03 | **Transfer vertical** | Private transfer/รถตู้พร้อมคนขับ ผูกกับ Trip Plan: route (สนามบิน↔โรงแรม, ระหว่างเมือง), vehicle class, จำนวนคน+กระเป๋า · supply = operator สัญญาตรงมีใบอนุญาตขนส่ง (C-TRN-01, doc 04 Part D) · on-request + SLA สั้น → instant เมื่อ operator ใช้ Extranet · **ขายเฉพาะใน Trip Plan — ไม่มีหน้าค้นหาเดี่ยว** (คุม scope ตาม D-18) | V2 |
| F-TRP-04 | **Restaurant vertical** | จองโต๊ะ (Session ภายใน — allotment) หรือ dining voucher ของร้านพันธมิตร · โผล่ใน Trip Plan + หน้า destination · voucher QR redeem แบบ F-TUR-05 | V2 |
| **F-TRP-05 (V3.1)** | **Travel Essentials bundling** | add-on **opt-in** ใน Trip Plan/หลังจอง: **eSIM** (สแกนเปิดใช้ทันที) + **บัตรคมนาคม** (BTS Rabbit/MRT — รับที่สนามบินหรือ voucher) — hook product มาร์จิ้นสูง แก้ last-mile (จากวิจัย) · เข้าระบบเป็น product type ผ่าน F-ADM-07 + adapter เดิม (ADR-21) · ✓ ไม่ pre-tick (UX-PR-04) · ✓ ไม่มี FX แฝง (ราคา THB) | V2 |

### 21.2 Business Rules (BR-TRP)

| ID | Rule |
|----|------|
| BR-TRP-01 | Trip Plan เป็น draft เสมอจนกว่าจะ checkout — ไม่ hold inventory (ยกเว้นช่วง checkout ตาม BR-ALT-03) · ราคาบนกระดานติด timestamp "อัปเดตล่าสุด" |
| BR-TRP-02 | จองทั้งชุด: ทุก item ต้อง quote ผ่านพร้อมกันก่อนเปิด payment — item ที่ fail = ผู้ใช้เลือก ตัดออก/หาตัวแทน/ยกเลิกทั้งหมด ก่อนจ่ายเสมอ (ไม่มี partial-pay) |
| BR-TRP-03 | หลังจ่าย: confirm ราย item (saga ต่อ item) — item ใด CONFIRM_FAILED ถาวร = refund เฉพาะ item นั้น + item อื่นคงอยู่ + แจ้งตัวเลือก (ขยาย adversarial #3) |
| BR-TRP-04 | นโยบายยกเลิกแสดงราย item (ไม่มี "นโยบายรวม" ที่คลุมเครือ) — ยกเลิกบางชิ้นได้ตามสิทธิ์ของชิ้นนั้น |
| BR-TRP-05 | Trip Plan ที่มีห้องพัก + กิจกรรม/transfer = แพ็กเกจนำเที่ยวตามกฎหมาย (C-TRN-02/C-LIC-04) — แสดงเลขใบอนุญาตนำเที่ยวบนหน้า Trip Plan และ voucher เสมอ |

---

## 22. Asiavoy Guarantee (F-GRT) — เงินปลอดภัยจนได้ใช้บริการจริง [V3.1 ใหม่ — D-21]

> **โจทย์ (จากงานวิจัยคู่แข่ง RP-1/RP-3/RP-5):** Pain ที่เจ็บที่สุดของ OTA เดิมคือ "วังวนคืนเงินสามเส้า" — ลูกค้าถูกจับเป็นตัวประกันระหว่าง OTA (ที่จ่าย supplier ไปแล้ว) กับ supplier นานเป็นสัปดาห์ · **Asiavoy แก้ที่ราก:** ไม่ปล่อยเงินให้ supplier จนกว่าลูกค้าจะเช็คอินจริง → เมื่อเกิดปัญหา เราคืนเงิน/จองใหม่ฝ่ายเดียวได้ทันทีเพราะเงินยังอยู่กับเรา
>
> **ทำไมคู่แข่งลอกไม่ได้:** เขาเป็น reseller/merchant-VCC ที่จ่าย supplier ล่วงหน้าไปแล้ว — โครงสร้างเงินของเขาทำ settle-on-check-in ไม่ได้ · เราทำได้เพราะเป็น **direct contract + merchant of record** (D-09/D-12) อยู่แล้ว — แค่เปลี่ยน*จังหวะ* settle
>
> **ขอบเขตที่ไม่ใช่ (สำคัญเชิงกฎหมาย):** ไม่ใช่ผลิตภัณฑ์ประกัน (ห้ามเรียก "insurance") · เราไม่เป็น escrow agent อิสระ — เงินไหลผ่าน PSP ที่มี license เราควบคุมแค่จังหวะ capture/settle (C-PAY-10, OQ-18)

### 22.1 Feature Specs (F-GRT)

| ID | Feature | สเปกย่อ + เกณฑ์ตรวจรับ | Phase |
|----|---------|--------------------------|-------|
| F-GRT-01 | **Settle-on-Check-in (escrow timing)** | จังหวะปลดเงินให้ Supplier = เมื่อ Check-in Verification สำเร็จ (F-GRT-02) · **บัตร: authorize ตอนจอง → capture ตอนเช็คอิน** (refundable rate — ลูกค้ายังไม่ถูกตัดเงินจนได้บริการ; non-refundable capture ตอนจองแต่ Guarantee ยังครอบ disruption) · **PromptPay: เงินเข้า merchant account ตอนจอง (เพิกถอนไม่ได้) → settle Supplier ตอนเช็คอิน** · method-dependent ตาม saga ADR-03 · ✓ ไม่มีกรณี supplier ได้เงินก่อนแขกเช็คอิน (ยกเว้นเงื่อนไขสัญญาเฉพาะที่ตกลง) · ✓ ทุกการเปลี่ยนสถานะ settlement มี ledger (NFR-08) | **V1** (MVP: settle ตามรอบเดิมไปก่อน — เปิด F-GRT เมื่อ OQ-18 ตอบ) |
| F-GRT-02 | **Check-in Verification** | ยืนยันเช็คอินสำเร็จเป็น trigger ปลดเงิน — ช่องทาง: (ก) supplier สแกน/ยืนยัน voucher ผ่าน Extranet (F-EXT-03) (ข) ลูกค้าสแกน QR ที่ property (ค) auto-confirm เมื่อเลยเวลาเช็คเอาท์โดยไม่มี disruption report · ✓ ไม่มี false-release: ถ้าไม่มีการยืนยัน → ค้างที่เราจน auto-confirm window | V1 |
| F-GRT-03 | **Disruption Compensation Engine** | ลูกค้า/ops เปิด Disruption case (โรงแรมหาการจองไม่เจอ/ห้องไม่ตรงปก/overbook/รอบยกเลิก) + แนบหลักฐาน (รูป/พิกัด) → Voy + ops ประเมิน → **คืนเงินเต็ม หรือ จองที่ใหม่ระดับเดียวกันให้ทันที โดยไม่ต้องรอ Supplier อนุมัติ** (เพราะเงินยังไม่ถูก settle — F-GRT-01) · ผูกกับ Travel SOS (F-AI-08) สำหรับเคสวิกฤตหน้างาน · ทุก action มี audit log + เข้าคิว F-ADM-04/03 · ✓ median เวลาแก้ disruption ที่หน้างาน < เวลาที่กำหนด (M-23) | V1 |
| F-GRT-04 | **Asiavoy Guarantee (consumer-facing) + Trip Protection** | หน้า/ป้าย "Asiavoy Guarantee" อธิบายคำสัญญาเป็นภาษาคน (เงินปลอดภัยจนเช็คอิน + คืนเงิน/จองใหม่เมื่อมีปัญหา) บน product/checkout/voucher · **Trip Protection (map RP-2):** ใน Trip Plan หลายชิ้น — ชิ้นที่ disrupt ถูกชดเชย + ระบบเตือน/เสนอปรับชิ้นที่ผูกพัน (เช่น transfer ที่ผูกกับรอบทัวร์ที่ยกเลิก) · ✓ ถ้อยคำผ่าน legal — ไม่ใช้คำว่า "ประกัน" (C-PAY-10) | V1 (badge) → V2 (Trip Protection เต็ม) |

### 22.2 Business Rules (BR-GRT)

| ID | Rule |
|----|------|
| BR-GRT-01 | **เงินไม่ปล่อยจนเช็คอิน:** settle Supplier เกิดหลัง Check-in Verification เท่านั้น (ยกเว้นเงื่อนไขสัญญาเฉพาะรายที่ตกลงเป็นลายลักษณ์อักษร — เช่น มัดจำบางส่วน) · ทุก exception บันทึกในสัญญา supplier + ledger |
| BR-GRT-02 | **Disruption resolution ฝ่ายเดียวได้:** เมื่อเงินยังไม่ settle เรามีสิทธิ์คืนเงิน/จองใหม่โดยไม่ต้องรอ supplier — แต่ยังต้อง cancel ที่ supplier ตามจริงเพื่อปิด inventory (เหมือน BR-CXL-05 แต่ refund ไม่ถูก block โดยสถานะ supplier) |
| BR-GRT-03 | **กัน false claim:** disruption ต้องมีหลักฐาน (รูป/พิกัด/เวลา) · pattern จองแล้วเคลม disrupt ซ้ำๆ → flag + คิวตรวจ (เหมือน BR-AFF-04) · supplier ที่ถูก disrupt บ่อยผิดปกติ → review (กระทบ direct contract) |
| BR-GRT-04 | **ไม่ใช่ประกัน/ไม่ใช่ escrow business:** Guarantee = นโยบายชดเชยบริการของเราเอง ทุนจาก margin/operating · ดำเนินผ่าน PSP ที่มี license — เราไม่ถือเงินในฐานะ escrow agent (C-PAY-10) · การสื่อสารห้ามใช้คำว่า "ประกัน/insurance/ATOL" |
| BR-GRT-05 | **Points/Coupon ใน booking ที่ disrupt:** คืนตามหลัก BR-CXL-06/BR-PTS-06 (คืน points เข้าบัญชี + คืนเงินส่วนที่จ่ายจริง) |

### 22.3 Phase note

MVP เดินด้วย settle ตามรอบเดิม (ADR-04) + refund saga ที่มีอยู่ (F-CORE-17) ไปก่อน — **เปิด F-GRT เต็มใน V1 หลัง OQ-18 ตอบ** (กฎหมาย + PSP delayed-capture + supplier ยอมรับ settle-on-check-in) · โครงสร้าง state/ledger/Check-in Verification เขียนเตรียมได้ตั้งแต่ MVP เพื่อไม่ต้อง retrofit
