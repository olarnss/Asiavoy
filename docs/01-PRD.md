---
version: 2.0.0
status: Draft
last_updated: 2026-06-12
depends_on: [README.md, 05-THAI-MARKET-COMPLIANCE.md]
---

# 01 — Product Requirements Document (PRD) — Asiavoy

> WHAT ของแพลตฟอร์ม: ฟีเจอร์ทั้งหมดพร้อม ID และเกณฑ์ตรวจรับ — ศัพท์ทุกคำตาม [Glossary ใน README](../README.md#4-glossary-อภิธานศัพท์) · ข้อบังคับกฎหมายอ้างอิง [doc 05](05-THAI-MARKET-COMPLIANCE.md) · วิธี implement อยู่ใน [doc 03](03-ARCHITECTURE.md)

---

## 1. Vision & Goals

**Vision (V2):** **Asiavoy — OTA จากไทยที่นักเดินทางเอเชียไว้ใจได้ 100%** — ราคาที่เห็นคือราคาที่จ่าย ยกเลิกเองได้โดยไม่ต้องง้อใคร และสื่อสารกับลูกค้าใน**ภาษาของเขา** — เริ่มจากโรงแรมและทัวร์/กิจกรรมทั่วไทย แล้วขยายตาม corridor นักท่องเที่ยว (D-11)

**เป้า 3 ปี:** (1) เป็น OTA ทางเลือกแรกของนักเดินทางไทย + นักท่องเที่ยวเอเชียที่มาไทยซึ่ง "เข็ด" จาก OTA เจ้าตลาด (2) เป็นช่องทางขายที่โรงแรมอิสระ/tour operator ได้ส่วนแบ่งเป็นธรรมกว่า (3) เป็น booking rail ที่ platform พันธมิตร (ธนาคาร/สายการบิน/loyalty) เลือกใช้ขายท่องเที่ยว (D-13)

**ทำไมเราชนะได้ (4 เสาหลัก):**
1. **Trust by design** — แก้ pain ทั้ง 20 ข้อของ OTA เดิมอย่างเป็นระบบ (§3) + pain เฉพาะนักท่องเที่ยวเอเชียอีก 7 ข้อ (§3.1) และวัดผลด้วย anti-pain KPIs (§12)
2. **โมเดล Net Rate + Markup** — คุมราคาขายเองได้ ยืดหยุ่นกว่า commission และตั้ง markup ตามฤดูกาล/กลุ่มลูกค้า/channel (D-09)
3. **Local-first ทุก corridor** — ไทย: LINE/PromptPay/พ.ศ. · จีน: ภาษาจีน + Alipay+/UnionPay · ภาษา-การจ่ายเงิน-ซัพพอร์ตมาเป็นชุดต่อตลาด (D-14) — เจ้าตลาด localize แบบผิวเผินเพราะแต่ละประเทศคือ 1 ใน 50 ตลาดของเขา
4. **โตด้วยเครือข่าย ไม่ใช่เงินโฆษณา** — Channel Partner ที่มีฐานลูกค้าอยู่แล้ว (§16) + Affiliate (§15) + SEO — CAC เชิงโครงสร้างต่ำกว่าเจ้าตลาดที่ต้องซื้อ traffic ทุกคลิก

**Non-goals (Phase 1 — ห้ามหลุด scope):**
- ❌ เที่ยวบิน, รถไฟ, รถทัวร์, เช่ารถ (V3+ ถ้าไปถึง)
- ❌ Metasearch / เปรียบเทียบราคาข้าม OTA
- ❌ B2B bedbank (ขายต่อ inventory ให้ agent อื่น — Channel Partner ขายให้ "ลูกค้าปลายทาง" ของเขาเท่านั้น ไม่ใช่ขายต่อเป็นทอด)
- ❌ Loyalty points / เหรียญ / gamification ทุกชนิด (ขัด positioning "ไม่มีลูกเล่น")
- ❌ White-label เต็มรูปแบบให้ Channel Partner (V2+ — เริ่มที่ API/deep-link ก่อน)
- ❌ ปฏิบัติการนอกประเทศไทย (supply ไทยเท่านั้นใน Phase 1-2 — "Asia" คือฝั่ง demand/ภาษา ไม่ใช่เปิด supply ทุกประเทศ)

## 2. Personas

| | 🧑‍💻 คุณมายด์ (28) | 👨‍👩‍👧‍👦 คุณกอล์ฟ (38) | 🌏 Daniel (45) | 🛠️ คุณส้ม (Ops Admin) |
|---|---|---|---|---|
| โปรไฟล์ | มนุษย์เงินเดือน กทม. จองทริปสั้นเสาร์-อาทิตย์ | พ่อบ้านวางแผนทริปครอบครัว 4 คน ปีละ 3-4 ครั้ง | Expat ในไทย + เพื่อนมาเที่ยว ใช้ UI อังกฤษ | ทีมงานเราเอง ดูแลการจองหลังบ้าน |
| อุปกรณ์/ช่องทาง | มือถือ 100%, อยู่ใน LINE ทั้งวัน | มือถือ + desktop ตอนเทียบราคา | Desktop + มือถือ | Desktop |
| การจ่ายเงิน | PromptPay เป็นหลัก | บัตรเครดิต (สะสมไมล์) + ผ่อน 0% | บัตรต่างประเทศ → กลัวโดน DCC | — |
| สิ่งที่ต้องการ | จองจบใน 3 นาที ราคาไม่หลอก | ยกเลิกฟรีได้, ห้อง family, รีวิวจริง, ราคาเด็กชัด | ราคา THB ชัดเจน, กรอกชื่อ passport ได้ถูก, แปลไม่กาก | คิว CONFIRM_FAILED ชัด, refund กดได้เลย, ตั้ง markup ไม่ต้องเรียก dev |
| Pain กับ OTA เดิม | P-01, P-03, P-08, P-17 | P-05, P-06, P-19, P-20 | P-10, P-07, P-13 | (internal) ระบบหลังบ้าน OTA ที่เคยใช้ทำอะไรเองไม่ได้เลย |

**Persona เสริม — 📣 คุณเฟิร์น (26), Travel Content Creator:** ทำเพจ/TikTok สายเที่ยว follower 80k · อยากแปลงคอนเทนต์เป็นรายได้แบบไม่ต้องรับงานโฆษณาอย่างเดียว · ต้องการ: สร้างลิงก์/QR ของโรงแรมหรือทัวร์ที่รีวิวได้ใน 30 วินาที, เห็นยอดคลิก-ยอดจอง-รายได้แบบ real-time, เงินเข้า PromptPay ตรงเวลาพร้อมเอกสารภาษีครบ → รองรับโดย §15 (F-AFF)

**Persona V2 — 🇨🇳 Wei (31), นักท่องเที่ยว FIT จากเซี่ยงไฮ้:** มาไทยครั้งที่ 2 กับแฟน วางแผนเองไม่เอากรุ๊ปทัวร์ · ใช้มือถือ 100% อ่านอังกฤษได้งูๆ ปลาๆ · จ่ายด้วย Alipay เป็นหลัก UnionPay สำรอง · Pain: AP-1 (รีวิว/นโยบายอ่านไม่ออก), AP-2 (จ่ายแบบที่ใช้ที่บ้านไม่ได้), AP-3 (ถึง front desk สื่อสารไม่ได้), AP-5 (ไม่มีเน็ตตอน voucher โหลดไม่ขึ้น) · ต้องการ: UI จีน + นโยบายยกเลิกภาษาจีนที่แม่น, จ่าย Alipay, Communication Card ยื่นให้พนักงาน, voucher เปิด offline ได้ → รองรับโดย F-CORE-07/08/13 (V2) — **เข้าตลาดผ่าน corridor จีนใน V1** (D-14)

**Persona V2 — 🏦 คุณปรีชา (Channel Partner Manager, ธนาคาร):** ดูแล lifestyle section ในแอปธนาคารที่มีผู้ใช้ 12 ล้านคน · อยากมี travel offering โดยไม่สร้าง OTA เอง · ต้องการ: API ที่ docs ครบ integrate จบใน sprint เดียว, ราคา/โปรเฉพาะลูกค้าธนาคาร, รายงาน reconcile รายเดือนที่การเงินธนาคารยอมรับ, ไม่เอาความเสี่ยง booking ops (เราเป็นผู้รับผิดชอบ fulfillment ทั้งหมด) → รองรับโดย §16 (F-CHN)

## 3. Competitive Pain-Point Analysis

**ภาพรวมคู่แข่ง:**

| | จุดแข็ง | จุดอ่อนที่เราเจาะ |
|---|---|---|
| Trip.com | ครบทุก vertical, ราคาแรง, app แน่น | UI รกที่สุดในตลาด, add-on แอบติ๊ก, ซัพพอร์ตวน, ความเชื่อใจต่ำในไทย |
| Agoda | แข็งที่สุดในไทยเรื่องโรงแรม, ราคาดี | ราคาหลอกชั้นเชิงสูง (ก่อน/หลังภาษี), urgency ปลอมหนัก, รีวิวบวม |
| Booking.com | Inventory ใหญ่, ยกเลิกฟรีเยอะ | แพงกว่าในไทย, ไม่มี PromptPay จริงจัง, ซัพพอร์ตอังกฤษเป็นหลัก |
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
| P-08 | UI รก — เหรียญ, ภารกิจ, แบนเนอร์ถล่ม | กฎ "หนึ่งหน้าจอ หนึ่ง promo module" — บังคับใน UX doc | (UX-PR-03) |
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

### 3.1 Pain เพิ่มเติมของนักท่องเที่ยวเอเชีย (V2 — ที่มา: brainstorm 2026-06-12)

| Pain | ปัญหาที่นักท่องเที่ยวต่างชาติเจอ | Fix ของเรา | Feature |
|------|-----------------------------------|------------|---------|
| AP-1 | เนื้อหา/รีวิว/นโยบายเป็นภาษาที่อ่านไม่ออก หรือแปลเครื่องจนความหมายเพี้ยน | นโยบาย/สิ่งอำนวยความสะดวก render จากข้อมูลโครงสร้างเป็นภาษาผู้ใช้แบบ deterministic · prose ผ่าน MT + human review · รีวิวแปลอัตโนมัติ + ดูต้นฉบับได้ | F-CORE-13 (V2), F-ADM-06 |
| AP-2 | จ่ายด้วยวิธีที่ใช้ที่บ้านไม่ได้ (Alipay/UnionPay/JCB) | Payment method ตาม corridor: V1 เพิ่ม Alipay+/UnionPay ผ่าน PSP ไทย (OQ-12) | F-CORE-07 (V2) |
| AP-3 | ถึง front desk แล้วสื่อสารไม่ได้ — voucher ภาษาเดียว | **Voucher 2 ภาษา (ภาษาผู้ใช้ + ไทย) + Communication Card** ยื่นให้พนักงานดู | F-CORE-08 (V2) |
| AP-4 | โทรหาโรงแรม/operator ไม่ได้เพราะกำแพงภาษา | คำขอพิเศษส่งผ่านระบบเป็นข้อความ 2 ภาษา (เราแปลให้) แทนการให้ลูกค้าโทรเอง | F-HTL-06, F-CORE-11 |
| AP-5 | ไม่มีเน็ตระหว่างเดินทาง voucher เปิดไม่ขึ้น | Voucher + Communication Card cache แบบ offline (PWA) | F-CORE-08 (V2) |
| AP-6 | จุดนัดพบทัวร์อธิบายเป็นภาษาถิ่น | จุดนัดพบ structured แปลทุกภาษาที่รองรับ + พิกัด + ข้อความภาษาไทย "ช่วยชี้ทาง" ให้ยื่นถามคนแถวนั้น | F-TUR-01 (V2) |
| AP-7 | ตัวกรองเฉพาะวัฒนธรรม (halal, มังสวิรัติ, ครอบครัวใหญ่) หายาก | Facility/diet attributes เป็นข้อมูลโครงสร้างใน Canonical Model → filter ได้ทุกภาษา | F-CORE-02, F-HTL-04 |

## 4. Scope & Verticals

| | 🏨 โรงแรม | 🎫 ทัวร์/กิจกรรม |
|---|---|---|
| Supply (MVP) | **โรงแรม direct contract นำร่อง 20 แห่ง / 3 จังหวัด (OQ-11)** ทีมเรา key ผ่าน F-ADM-07 + **Mock Supplier** สำหรับ dev/test · supplier API ภายนอกต่อภายหลังผ่าน adapter (doc 04 Part A — ไม่ผูกรายใดรายหนึ่ง, D-12) | Direct contract กับ operator, ทีมเรา key inventory ผ่าน F-ADM-07 (จุดยืนใน doc 04 Part C) |
| หน่วยขาย | ห้อง × คืน × Rate Plan | Session (วันที่+รอบ) × Pax Tier |
| Confirm | Instant (ถ้า supplier รองรับ) | Instant หรือ On-request (มี SLA) |
| สิ่งที่ไม่ทำ Phase 1 | Pay-at-hotel, day-use, รายเดือน | Multi-day package พ่วงที่พัก, private charter |

## 5. Feature Specs — Core (F-CORE: ใช้ร่วมทุก vertical)

| ID | Feature | สเปกย่อ + เกณฑ์ตรวจรับ | Phase |
|----|---------|--------------------------|-------|
| F-CORE-01 | Smart Search + Autocomplete | ค้นจากชื่อโรงแรม/เมือง/แลนด์มาร์ค/ชื่อทัวร์ ภาษาไทย+อังกฤษ พิมพ์ผิดได้ (typo tolerance) · ✓ พิมพ์ "เชยีงใหม่" ต้องเจอเชียงใหม่ · ✓ ผลแรกโผล่ < 300ms | MVP |
| F-CORE-02 | Search Results + Filter/Sort | Filter: ราคา, ดาว, คะแนนรีวิว, สิ่งอำนวยความสะดวก / หมวดทัวร์, instant-confirm · Sort default "คุ้มค่า" (สูตรเปิดเผย: ราคา+คะแนน+ทำเล) · ✓ ไม่มี urgency badge ที่ไม่ได้มาจาก allotment จริง (P-03) | MVP |
| F-CORE-03 | Map View | Google Maps + หมุดราคา all-in, คลิกหมุด = การ์ดสรุป, ค้นตามการเลื่อนแผนที่ · ✓ ราคาบนหมุด = ราคาในการ์ด เสมอ | MVP |
| F-CORE-04 | All-in Price + Breakdown | ราคาแสดงทุกจุด = รวม VAT + ค่าธรรมเนียมทั้งหมด · Component breakdown มาตรฐาน: ราคาห้อง/ทัวร์ + ภาษี — ไม่มีบรรทัด "อื่นๆ" · ✓ ราคา search = ราคา checkout (เมื่อ quote ไม่เปลี่ยน) | MVP |
| F-CORE-05 | One-page Checkout + Guest Checkout | ฟอร์มเดียวจบ: ผู้เข้าพัก (ชื่อโรมันบังคับ C-LOC-05), ติดต่อ, ช่องทางจ่าย · ไม่บังคับสมัครสมาชิก ไม่มี add-on pre-tick · ✓ จองจบได้ภายใน 3 นาทีจริงบนมือถือ | MVP |
| F-CORE-06 | Live Re-quote ก่อนจ่าย | เรียก quote สดที่หน้า checkout ก่อนเปิด payment · ราคาเปลี่ยน → แสดง consent screen เทียบเก่า/ใหม่ ให้กดยืนยันหรือยกเลิกฟรี · ✓ ไม่มีทางถูกตัดเงินบนราคาที่ไม่เคยเห็น (P-01, P-18) | MVP |
| F-CORE-07 | Payment (corridor-based — V2) | บัตร (3DS, hosted fields ของ PSP), PromptPay QR (countdown 15 นาที + auto-detect จ่ายสำเร็จ) · **V1: ผ่อนชำระ + Alipay+/UnionPay (corridor จีน — OQ-12)** · V2: JCB (corridor ญี่ปุ่น) · method eligibility ตาม locale/ยอด · ✓ scope PCI = SAQ-A · ✓ ชาร์จ THB เสมอ (D-14) | MVP → ขยายต่อ corridor |
| F-CORE-08 | Instant Voucher — **Bilingual + Communication Card (V2)** | ออกทันทีเมื่อ CONFIRMED: PDF + หน้าเว็บ มีเลขยืนยัน Supplier, เบอร์โรงแรม/operator, แผนที่, นโยบายยกเลิก, เลขใบอนุญาตนำเที่ยว (C-LIC-03) · **Voucher 2 ภาษาเสมอ: ภาษาผู้ใช้ + ไทย (ฝั่งที่พนักงานอ่าน)** · **Communication Card**: การ์ดยื่นให้ staff — เลขจอง/ชื่อ/ห้อง/วันที่/คำขอพิเศษ 2 ภาษาเคียงกัน เปิดจาก voucher 1 แตะ · **ทั้งคู่ cache offline ได้ (PWA)** — AP-3/AP-5 · ส่ง email + SMS (V1: LINE Flex) · ✓ p95 ≤ 60 วินาทีหลังจ่ายสำเร็จ (instant-confirm) | MVP (TH/EN) → V1 (ภาษาที่ 3) |
| F-CORE-09 | Member Dashboard | ประวัติการจอง, voucher ย้อนหลัง, **ยกเลิกเองในสิทธิ์ได้ทันที** + refund tracker (สถานะ+SLA ต่อช่องทาง BR-CXL-03), claim guest booking ด้วย email/เบอร์ | MVP |
| F-CORE-10 | Auth | OTP (email/เบอร์), LINE Login, Google · Guest checkout ไม่ต้อง auth · Session ตาม ADR-09 | MVP |
| F-CORE-11 | Notification Service | Transactional: ยืนยันจอง, voucher, แจ้งเตือนก่อนเดินทาง 24 ชม., สถานะ refund · ช่องทาง: email + SMS (MVP) → LINE-first (V1) · การตลาดต้องมี consent แยก (C-PDPA-01) | MVP |
| F-CORE-12 | e-Tax Field Capture | Checkout มี option "ขอใบกำกับภาษี": ฟิลด์ตาม C-TAX-03 (เลข 13 หลัก, สาขา, ที่อยู่) · MVP เก็บข้อมูล+ออกใบเสร็จ PDF; V1 ต่อ e-Tax provider จริง | MVP |
| F-CORE-13 | Multi-language + Currency (V2) | **Phased ตาม D-14: MVP = ไทย/อังกฤษ → V1 = +จีนตัวย่อ → V2 = +ญี่ปุ่น/เกาหลี** — โครงสร้างรองรับ N ภาษาตั้งแต่วันแรก (ADR-06 V2): นโยบาย/facility/itinerary render จาก structured data แบบ deterministic ทุกภาษา, prose ผ่าน MT + คิว human review (F-ADM-06), รีวิวแปลอัตโนมัติ + toggle ต้นฉบับ · ราคา THB; สกุลอื่นแสดงประมาณการติดป้าย "อัตราโดยประมาณ" (CNY/JPY/KRW/USD ตาม locale) · พ.ศ./ค.ศ. ตาม locale (C-LOC-01) · ✓ เพิ่มภาษาใหม่ = เพิ่ม catalog + review ไม่แตะโค้ด | MVP (โครงสร้าง) → V1/V2 (ภาษา) |
| F-CORE-14 | Reviews (verified-only) | รีวิวได้เฉพาะ booking สถานะ completed · แสดงวันเข้าพัก/ร่วมทัวร์ · cold-start: คะแนน Google ติดป้าย "จาก Google" (P-07, C-CP-04) | V1 |
| F-CORE-15 | Consent & Privacy | Cookie banner 3 หมวด, consent log, privacy notice TH/EN, ฟอร์ม DSR (C-PDPA-01..04) | MVP |
| F-CORE-16 | SEO Destination Pages | หน้า landing ต่อจังหวัด/เมือง/ย่าน: "โรงแรมในเชียงใหม่", "ทัวร์ภูเก็ต" · SSR + structured data (NFR-05) — เสาหลักของ acquisition ที่ไม่พึ่งโฆษณา | MVP (top 20 จังหวัดท่องเที่ยว) |
| F-CORE-17 | Sold-out / Supplier-down Recovery | ห้องหมด/ระบบ supplier ล่มหลังจ่าย → หน้า recovery: ตัวเลือกใกล้เคียง 3 รายการ + ปุ่ม "คืนเงินเต็มทันที" (auto-refund saga ADR-03) · supplier ล่มตอนค้นหา → แสดงผล cache + ป้าย "ราคาอาจอัปเดต" ไม่ใช่หน้าขาว | MVP |
| F-CORE-18 | Coupon Redemption | ช่องโค้ดใน checkout · validate แบบ real-time: เงื่อนไข BR-CPN · ✓ โค้ดหมดงบ = แจ้งชัด ไม่เงียบ | MVP |

## 6. Feature Specs — Hotels (F-HTL)

| ID | Feature | สเปกย่อ + เกณฑ์ตรวจรับ | Phase |
|----|---------|--------------------------|-------|
| F-HTL-01 | Hotel Detail Page | แกลเลอรี, สิ่งอำนวยความสะดวก (icon มาตรฐาน), ทำเล+แผนที่, นโยบายเช็คอิน/เด็ก/สัตว์เลี้ยง, รีวิว · SSR + structured data schema.org/Hotel | MVP |
| F-HTL-02 | Room & Rate Comparison Matrix | ตารางเทียบ: ประเภทห้อง × Rate Plan — ทุกแถวมี badge: 🟢 ยกเลิกฟรีถึง {วันเวลา} / 🍳 รวมอาหารเช้า / 🛏️ เตียง · **แถว refundable แสดงคู่ราคาถูกสุดเสมอ** (P-19) · ✓ ผู้ใช้บอกความต่างของ 2 rate ได้ใน 5 วินาที (P-05) | MVP |
| F-HTL-03 | Date & Occupancy Picker | เลือกวันเข้า-ออก, ผู้ใหญ่/เด็ก (ระบุอายุเด็ก — กระทบราคา), หลายห้องได้ · ปฏิทินแสดง พ.ศ./ค.ศ. ตาม locale + ราคาต่อวันถ้ามี cache | MVP |
| F-HTL-04 | Hotel Filters เฉพาะ | ดาว, ประเภทที่พัก (โรงแรม/รีสอร์ท/วิลล่า/โฮสเทล), ย่าน, สระว่ายน้ำ, ติดทะเล, รับสัตว์เลี้ยง, ที่จอดรถ | MVP |
| F-HTL-05 | Cancellation Deadline ชัดเจน | ทุกจุดที่โชว์นโยบาย: "ยกเลิกฟรีถึง 14 ส.ค. 18:00 **(เวลาโรงแรม)**" + countdown ใน member dashboard (P-16) | MVP |
| F-HTL-06 | Guest Details + Special Requests | ชื่อโรมันบังคับ (ส่งให้โรงแรม), คำขอพิเศษ free-text + checkbox มาตรฐาน (เตียงเสริม, ชั้นสูง, เช็คอินดึก) — ส่งต่อ Supplier ใน confirm payload | MVP |

## 7. Feature Specs — Tours (F-TUR)

| ID | Feature | สเปกย่อ + เกณฑ์ตรวจรับ | Phase |
|----|---------|--------------------------|-------|
| F-TUR-01 | Tour Detail Page | Itinerary รายชั่วโมง, รวม/ไม่รวมอะไร (ตาราง 2 คอลัมน์), **จุดนัดพบ structured**: ชื่อ+พิกัด+ลิงก์ Google Maps+รูปจุดนัด, สิ่งที่ต้องเตรียม, เงื่อนไขยกเลิก (P-20) | MVP |
| F-TUR-02 | Availability Calendar + Sessions | ปฏิทินเดือน: วันมีรอบ/เต็ม/ปิด · เลือกวัน → รายการรอบเวลา + ที่ว่างคงเหลือ (จาก allotment จริง) + cutoff time ชัด ("ปิดรับจอง 20:00 วันก่อนเดินทาง") | MVP |
| F-TUR-03 | Pax Tier Pricing | ราคาแยก ผู้ใหญ่ / เด็ก (ระบุช่วงอายุ เช่น 4-10 ปี) / ทารก (ฟรี, ระบุเพดานอายุ) — นิยามอายุมาจาก operator และแสดงตรงตัวเลือกเสมอ (P-20) | MVP |
| F-TUR-04 | Instant-confirm vs On-request | ป้ายชัดบนการ์ด+หน้า detail · filter "ยืนยันทันที" · on-request flow: แจ้งสถานะ "รอ operator ยืนยันภายใน {SLA} ชม." → เกิน SLA = auto-refund เต็ม + แจ้งทันที (P-20) | MVP |
| F-TUR-05 | Voucher QR | Voucher ทัวร์มี QR ให้ operator สแกน redeem หน้างาน · สถานะ redeemed sync กลับระบบ | MVP |
| F-TUR-06 | Pickup Selection | เลือกจุดรับ: โซนโรงแรม (จาก operator กำหนด) หรือจุดนัดพบกลาง · ฟิลด์ชื่อโรงแรมที่พัก + เบอร์ติดต่อ | MVP |

## 8. Business Rules

### 8.1 Markup Engine (BR-MKP)

| ID | Rule |
|----|------|
| BR-MKP-01 | **Precedence (เจาะจงชนะกว้าง):** Rate Plan/SKU > Property/Tour > Supplier > Destination > Global · ในระดับเดียวกัน: Customer Group > Season > Base — ระบบเลือก rule เดียวที่เจาะจงสุด ไม่ stack markup ซ้อนกัน |
| BR-MKP-02 | Markup เป็น % หรือบาทคงที่ · กำหนด min/max กำไรต่อ booking ได้ |
| BR-MKP-03 | **Rounding:** Sell Price (รวม VAT) ปัดขึ้นเข้าหลักสิบบาท (config ได้) — ห้ามมีราคา 1,287.43 ให้ลูกค้าเห็น |
| BR-MKP-04 | **Price Floor:** Sell Price ≥ ราคา direct ของ Supplier เมื่อสัญญากำหนด rate parity (ดู doc 04 Part B2 — ต้องถามใน negotiation) |
| BR-MKP-05 | Season calendar (C-LOC-07) เป็น input ของ markup rule — แอดมินแก้ได้ไม่ต้อง deploy |
| BR-MKP-06 | **Snapshot ทุกครั้ง:** ทุก Quote/Booking เก็บ net rate + markup rule ID + ราคาคำนวณ + VAT ณ เวลานั้น — audit ย้อนหลังได้ 100% |
| BR-MKP-07 | การคิด VAT บน markup รอคำตอบ OQ-05 (agent vs principal) — pricing engine ต้องรองรับทั้งสองโหมดผ่าน config |

### 8.2 Allotment (BR-ALT)

| ID | Rule |
|----|------|
| BR-ALT-01 | สองโหมดต่อ product: **Free-sale** (default ของ API supplier — เช็ค availability สด) / **Allotment** (โควต้าที่เราถือ — MVP ใช้กับทัวร์ direct-contract, โรงแรมเป็น V1) |
| BR-ALT-02 | Allotment: ตัดเมื่อ CONFIRMED, คืนเมื่อ CANCELLED ตามเงื่อนไข, Stop-sell ทับได้ทั้งสองโหมด (จาก Supplier หรือแอดมิน) |
| BR-ALT-03 | **Hold ระหว่าง checkout:** ถ้า supplier supportsHold → hold 20 นาที · ถ้าไม่ → ไม่ hold และพึ่ง F-CORE-06/17 จัดการ sold-out · Allotment ภายใน → soft-hold 20 นาทีเสมอ |
| BR-ALT-04 | แสดง "เหลือ X ที่" บน UI ได้เฉพาะเมื่อ X มาจาก allotment/availability จริง และ X ≤ 5 (P-03) |

### 8.3 Cancellation & Refund (BR-CXL)

| ID | Rule |
|----|------|
| BR-CXL-01 | Cancellation policy เก็บเป็นโครงสร้าง tiers: `[{ก่อน X ชม./วัน, คืน Y%}]` + no-show rule → render เป็นภาษาคนอัตโนมัติทั้ง TH/EN — ห้ามเก็บเป็น free-text อย่างเดียว |
| BR-CXL-02 | จำนวนคืน = ตาม tier ณ เวลากด (เวลาท้องถิ่นโรงแรม/ทัวร์) · ค่าธรรมเนียม PSP ฝั่งเรา**เราซับเอง**ไม่ผลักให้ลูกค้า (จุดขาย — ทบทวนได้เมื่อเห็น cost จริง) |
| BR-CXL-03 | **Refund SLA ต่อช่องทาง** (แสดงให้ลูกค้าเห็นตอนกดยกเลิก): PromptPay 1-3 วันทำการ (ขึ้นกับ PSP — OQ-07) · บัตร 5-15 วันทำการ (ขึ้นกับธนาคารผู้ออกบัตร) |
| BR-CXL-04 | ยกเลิกในสิทธิ์ = self-service จบเอง ไม่มี approval ฝั่งเรา · นอกสิทธิ์ = ฟอร์มขอความช่วยเหลือ → คิวแอดมิน F-ADM-04 |
| BR-CXL-05 | การยกเลิกต้อง cancel ที่ Supplier สำเร็จก่อน จึง mark CANCELLED + เริ่ม refund — ถ้า supplier cancel ล้มเหลว → คิว ops (ห้ามลูกค้าถูกหักเงินขณะที่ห้องยังถูกจอง) |

### 8.4 Coupon (BR-CPN)

| ID | Rule |
|----|------|
| BR-CPN-01 | ประเภท: % (มี cap), บาทคงที่ · เงื่อนไข: ขั้นต่ำ, vertical, first-booking-only, ช่วงเวลา |
| BR-CPN-02 | ไม่ stack กับ coupon อื่น (MVP) · ใช้กับราคาหลัง markup (ไม่แตะ net) — ส่วนลดคือ margin เราเอง |
| BR-CPN-03 | Budget cap ต่อแคมเปญ + auto-pause เมื่อใกล้หมด (95%) + แจ้งทีมการตลาด |
| BR-CPN-04 | ทุกการ redeem เก็บ log: ใคร/booking ไหน/ลดเท่าไร — กันทุจริต + วัด ROI แคมเปญ |

## 9. Payments (สรุประดับ product — เทคนิคดู ADR-03/04)

- **MVP:** บัตรเครดิต/เดบิต (3DS) + PromptPay QR — ครอบคลุม >90% ผู้ใช้เป้าหมาย
- **V1:** ผ่อนชำระ 0% (แคมเปญร่วมธนาคาร), TrueMoney Wallet (ประเมินอีกครั้งจาก demand)
- PSP candidate แนะนำ: **Opn (Omise)** — ไทย, รองรับ PromptPay/บัตร/ผ่อน ครบ, docs ดี · ทางเลือก: 2C2P, K-Payment (GBPrimePay เป็น backup) — ตัดสินใจที่ OQ-07 พร้อมเช็ค PromptPay refund API
- เก็บเงินเข้า merchant account ของเรา → settle Supplier ตามรอบ (โมเดล merchant of record — ผูกกับ OQ-05)

## 10. Back-office (F-ADM)

| ID | Feature | สเปกย่อ | Phase |
|----|---------|----------|-------|
| F-ADM-01 | Markup Rules Manager | CRUD ตาม BR-MKP + **simulator**: ใส่ net rate ตัวอย่าง → เห็น sell price ทุก customer group/season ก่อน save | MVP |
| F-ADM-02 | Supplier Health Dashboard | ต่อ supplier: error rate, latency p95, circuit breaker state, จำนวน booking ค้าง CONFIRMING | MVP |
| F-ADM-03 | Booking Ops Console | ค้น/ดูทุก booking + timeline state transitions · **คิว CONFIRM_FAILED**: retry / confirm manual (โทรหาโรงแรมแล้ว key เลขยืนยัน) / สั่ง refund — ทุก action มี audit log | MVP |
| F-ADM-04 | Refund Queue | คิวคำขอนอกสิทธิ์ + สถานะ refund ทุกธุรกรรม + SLA timer · กดคืนผ่าน PSP API ได้จาก console | MVP |
| F-ADM-05 | Coupon Manager | สร้าง/หยุดแคมเปญตาม BR-CPN + ดู burn rate งบ real-time | MVP (lite) |
| F-ADM-06 | Content Override + Translation Queue | ทับคำบรรยาย/รูปจาก Supplier ได้ต่อ property · คิวแปล: MT ก่อน → คน review (สถานะ: machine/reviewed) | V1 |
| F-ADM-07 | Product Inventory Manager (V2: โรงแรม + ทัวร์) | สร้าง product แบบ direct-contract ทั้งสอง vertical — ทัวร์: ข้อมูล operator (รวมเลขใบอนุญาตนำเที่ยว C-LIC-05), itinerary, sessions+ความจุ+cutoff, pax tiers, นโยบายยกเลิก · **โรงแรม (V2 เพิ่ม): ข้อมูลที่พัก, room types, rate plans, ราคาต่อวัน+ห้องว่าง (allotment ภายใน), นโยบายยกเลิก** — **นี่คือ supply ทั้งหมดของ MVP ทั้งสอง vertical (D-12)** จนกว่า Extranet-lite (F-EXT) จะให้ supplier ทำเอง | MVP |
| F-ADM-08 | Reports | ยอดขาย/วัน, GMV, take rate, top products, funnel (search→detail→checkout→paid), coupon ROI · MVP: dashboard เดียว + export CSV | MVP (lite) |
| F-ADM-09 | Admin Auth + RBAC | Role: SuperAdmin / Ops / Finance / Marketing / Content · TOTP 2FA บังคับ · ทุก mutation ลง audit log (ADR-09) | MVP |
| F-ADM-10 | Allotment Manager | จัดการโควต้าโรงแรม contracted (เมื่อมีสัญญา direct) | V1 |
| F-ADM-11 | DSR Queue | คิวคำขอ PDPA (C-PDPA-04) + SLA 30 วัน | V1 |
| F-ADM-12 | Affiliate Console | อนุมัติผู้สมัคร (KYC), ตั้งอัตรา Affiliate Commission ต่อ tier/ราย, คิวตรวจ fraud, อนุมัติ payout รอบเดือน + ออกเอกสารหัก ณ ที่จ่าย — ทุก action ลง audit log | V1 |

## 11. Non-Functional Requirements

| ID | Requirement | เป้า |
|----|-------------|------|
| NFR-01 | Search results latency | p95 < 2s (cache), < 5s (cold ผ่าน supplier) — แสดง progressive loading |
| NFR-02 | Quote/availability latency | p95 < 8s พร้อม skeleton state — ห้ามหน้าค้าง |
| NFR-03 | Uptime | 99.5% (MVP) → 99.9% (V1) — วัดที่ booking funnel |
| NFR-04 | Security | PCI SAQ-A, PDPA ตาม doc 05, OWASP ASVS L2 บน funnel เงิน |
| NFR-05 | SEO | SSR ทุกหน้า public, Core Web Vitals ผ่าน (LCP < 2.5s มือถือ), structured data: Hotel/Product/BreadcrumbList/FAQ |
| NFR-06 | Accessibility | WCAG 2.1 AA subset: contrast, focus, touch target ≥ 44px, ฟอร์มมี label จริง |
| NFR-07 | Idempotency | ทุก endpoint ที่เปลี่ยน state เงิน/การจอง รับ Idempotency-Key (ADR-08) |
| NFR-08 | Auditability | ทุก state transition ของ booking/payment/refund + ทุก admin mutation เก็บถาวร ห้ามลบ |
| NFR-09 | Web-app price parity | ไม่มีกลไกตั้งราคาแยก channel ในระบบ — บังคับเชิงสถาปัตยกรรม (P-09) |

## 12. Success Metrics

| ID | Metric | เป้า MVP+6 เดือน | หมายเหตุ |
|----|--------|--------------------|----------|
| M-01 | Look-to-book | > 1.5% | benchmark OTA ~1-2% |
| M-02 | Checkout completion (เริ่มกรอก→จ่ายสำเร็จ) | > 60% | one-page checkout ต้องพิสูจน์ตัวเอง |
| M-03 | GMV | ตั้ง baseline เดือนแรก แล้วโต MoM > 20% | |
| M-04 | Take rate (markup เฉลี่ย) | 8–15% ต่อ booking | ต่ำกว่า commission OTA (15-25%) = ที่ว่างให้แข่งราคา |
| **M-05** | **อัตราราคาเปลี่ยนตอน checkout** | **< 2% ของ quote** | **anti-pain P-01 — ตัวเลขนี้คือคำสัญญาแบรนด์** |
| **M-06** | **Refund cycle time (median)** | **PromptPay ≤ 3 วัน / บัตร ≤ 10 วัน** | **anti-pain P-06 — โชว์ public ได้เลยถ้าทำได้** |
| **M-07** | **Confirm-failure rate** | **< 0.5% ของ booking ที่จ่ายแล้ว** | **anti-pain P-15/P-18** |
| M-08 | Support tickets / 100 bookings | < 5 | วัดความชัดของ UX+voucher |
| M-09 | NPS หลังเข้าพัก/ร่วมทัวร์ | > 50 | survey ใน follow-up message |
| M-10 | Voucher delivery p95 | ≤ 60 วินาที | instant-confirm path |
| M-11 | Repeat booking ภายใน 6 เดือน | > 15% | trust → retention |
| M-12 | สัดส่วน GMV จาก Affiliate | > 10% (V1+6 เดือน) | วัดว่า channel นี้คุ้มลงทุนต่อไหม |
| M-13 | ต้นทุน Affiliate ต่อ booking vs paid ads CAC | Affiliate ถูกกว่า ≥ 30% | ถ้าไม่จริง ปรับอัตราหรือเลิก — ตัวเลขตัดสิน ไม่ใช่กระแส |
| M-14 | สัดส่วน GMV ผ่าน Channel Partner | > 25% (V1+12 เดือน) | หัวใจของ D-13 — ถ้าต่ำกว่านี้มาก แปลว่า B2B2C ไม่ work ต้องทบทวน positioning |
| M-15 | โรงแรม direct contract ที่ active (มี booking ใน 30 วัน) | 20 (MVP) → 100 (V1+6 เดือน) | supply โตโดย headcount ไม่โต = Extranet-lite ทำงาน |
| M-16 | Conversion ของผู้ใช้ภาษาที่ไม่ใช่ไทย เทียบผู้ใช้ไทย | ≥ 80% ของ baseline ไทย | วัดว่า multi-language เป็นของจริง ไม่ใช่แปลแปะ |

## 13. Phased Roadmap

| | MVP (เดือน 1–4) | V1 (เดือน 5–8) | V2 (เดือน 9+) |
|---|---|---|---|
| Supply โรงแรม | **Direct contract 20 แห่ง / 3 จังหวัด (OQ-11) ผ่าน F-ADM-07** + Mock Supplier สำหรับ dev | **Extranet-lite (F-EXT)** ให้โรงแรมจัดการเอง + ขยาย ≥ 100 แห่ง + supplier API ภายนอกรายแรกผ่าน adapter (ถ้ามีดีล) | Extranet เต็มรูปแบบ + allotment ขยาย |
| Supply ทัวร์ | Direct contract ผ่าน F-ADM-07 | Operator รายที่ 4-10 + on-request automation เต็ม + Extranet-lite ฝั่งทัวร์ | Extranet ให้ operator key เอง |
| **ภาษา (D-14)** | ไทย + อังกฤษ (โครงสร้าง N ภาษาพร้อม) | **+จีนตัวย่อ — corridor จีนครบชุด: zh-CN + Alipay+/UnionPay + WeChat OA** | +ญี่ปุ่น/เกาหลี (+JCB) |
| **Channel Partner (D-13)** | Freeze สเปก Channel API + deep-link integration พร้อมใช้ (rails เดียวกับ affiliate) | **เปิด Channel API + partner นำร่อง 1–2 ราย (gate: OQ-10)** + per-channel pricing | ประเมิน white-label · partner self-service portal |
| Funnel | F-CORE-01..08, 10, 12, 13, 15, 16 (20 จังหวัด), 17, 18 + F-HTL-01..06 + F-TUR-01..06 (รวม Voucher 2 ภาษา + Communication Card TH/EN) | F-CORE-14 (reviews), LINE voucher (C-LINE-03), ผ่อนชำระ | Packages (ห้อง+ทัวร์), mobile app |
| Affiliate | **F-AFF-02 เฉพาะ attribution capture** (ref param + cookie + เก็บลง booking — D-10) | เปิดโปรแกรมเต็ม: F-AFF-01..05 + F-ADM-12 (gate: OQ-09) | Tier อัตโนมัติตามผลงาน, deep link API |
| Back-office | F-ADM-01..05, 07, 08(lite), 09 | F-ADM-06, 10, 11, 12 + recon auto (C-PAY-07) | Extranet module |
| Compliance gate | จดบริษัท+VAT, ทะเบียน DBD, **ใบอนุญาตนำเที่ยว (C-LIC-01 — เริ่มยื่นตั้งแต่เดือน 1)**, privacy/consent, ตอบ OQ-05 | e-Tax provider จริง, DSR queue | ทบทวน C-WATCH-04 |
| Exit criteria | จอง end-to-end ผ่าน mock ✓ + **โรงแรม direct ≥ 20 และทัวร์ ≥ 10 ขายจริง**, M-05/M-07 อยู่ในเป้า 4 สัปดาห์ติด | M-01..M-08 ครบเป้า + Channel Partner LOI ≥ 1 + corridor จีนเปิดแล้ว (M-16 ≥ 80%) | — |

> ⚠️ **Dependency วิกฤต:** ใบอนุญาตนำเที่ยว (กรมการท่องเที่ยว) ต้องเริ่มยื่นทันทีที่จดบริษัทเสร็จ — ถ้าช้า ฝั่งทัวร์เปิดขายไม่ได้ทั้ง vertical (ดู doc 05 §1)

## 14. Assumptions & Open Questions

**Assumptions (ถ้าผิด ให้ escalate เป็น decision ใหม่):**
- A-01 (V2): โรงแรม direct contract ยอมให้ **net rate + อัปเดตราคา/ห้องว่างสม่ำเสมอ** โดยมีทีมเรา key ให้ในช่วงแรก — ถ้าโรงแรมส่วนใหญ่ยอมแค่ commission model, BR-MKP ยังใช้ได้ (markup = ส่วนต่าง) แต่ accounting เปลี่ยน (ผูก OQ-05) · ความเสี่ยงใหม่: ความสดของราคา/ห้องว่างขึ้นกับวินัยโรงแรม → Extranet-lite (F-EXT) คือคำตอบเชิงระบบ
- A-02: ทัวร์ direct-contract หาได้ ≥ 10 โปรแกรมคุณภาพใน 3 จังหวัดนำร่อง (ภูเก็ต/เชียงใหม่/กทม.-พัทยา) ก่อน launch
- A-03: ทีม dev เริ่มต้น 2–4 คน + AI coding agents (ผูก ADR-10/OQ-08)
- A-04: งบ infra MVP ≤ 30,000 บาท/เดือน (ผูก ADR-12)
- A-05: มี creator สายเที่ยวไทยสนใจเข้าร่วม affiliate ≥ 30 รายใน 3 เดือนแรกของ V1 — ถ้า validate ไม่ผ่านตอนคุย waitlist ให้เลื่อน F-AFF ออกไป (M-12/M-13 เป็นตัวตัดสินต่ออายุ)
- A-06 (V2): มี Channel Partner อย่างน้อย 1 รายเซ็น LOI ภายในจบ V1 (OQ-10) — ถ้าคุย 5+ รายแล้วไม่มีใครเอา ให้ทบทวน D-13 ว่าโมเดลแบ่งรายได้/รูปแบบ integration ผิดตรงไหน ก่อนลงแรง engineering เพิ่ม
- A-07 (V2): คุณภาพ MT + human review สำหรับภาษาจีนอยู่ระดับใช้งานจริง (วัดด้วย M-16 ≥ 80%) — ถ้าไม่ผ่าน ลงทุน native content team ก่อนเปิด corridor ถัดไป

**Open Questions:** ดู [README §6](../README.md#6-open-questions-register) — OQ-02 (ทัวร์ supply ยืนยัน), OQ-05 (VAT), OQ-06 (ใบอนุญาต), OQ-07 (PSP), OQ-09 (Affiliate ภาษี/กฎหมาย), OQ-10 (Channel Partner นำร่อง), OQ-11 (โรงแรม direct นำร่อง — critical path ใหม่), OQ-12 (PSP รองรับ Alipay+/UnionPay)

---

## 15. Affiliate Program (F-AFF) — ขายผ่านผู้แนะนำ

> **โมเดล (D-10):** single-tier tracking link — creator/เจ้าของเพจ/เว็บไซต์แชร์ลิงก์ → ลูกค้าจองภายใน 30 วัน → Affiliate ได้ % ของ **Markup ที่เกิดจริง** · เหตุผลเชิงกลยุทธ์: CAC ถูกกว่า paid ads (M-13), content ของ creator คือ SEO/awareness ที่ตรงกับ positioning "คนจริงแนะนำของจริง" และจ่ายจาก margin ที่เกิดแล้วเท่านั้น — **ไม่มีทางขาดทุนจาก channel นี้โดยโครงสร้าง**
>
> **Phase:** MVP เก็บ attribution อย่างเดียว (ย้อนหลังสร้างไม่ได้) · V1 เปิดโปรแกรมเต็ม (gate: OQ-09 + A-05)

### 15.1 Feature Specs (F-AFF)

| ID | Feature | สเปกย่อ + เกณฑ์ตรวจรับ | Phase |
|----|---------|--------------------------|-------|
| F-AFF-01 | Affiliate Signup + KYC | สมัครออนไลน์: ชื่อ-เลขบัตร ปชช./เลขนิติบุคคล (จำเป็นต่อหัก ณ ที่จ่าย — C-TAX-06), ช่องทางรับเงิน (PromptPay/บัญชีธนาคาร), ช่องทางหลักที่จะโปรโมท · สถานะ: pending → approved (ผ่าน F-ADM-12) · ยอมรับ ToS ที่มีข้อบังคับ disclosure (C-CP-05) | V1 |
| F-AFF-02 | Tracking Link + Attribution | ลิงก์/QR ต่อ affiliate: หน้าใดก็ได้ (`?ref={code}`) + deep link ไป product เจาะจง · เก็บ click log + first-party cookie 30 วัน · **last-click ชนะ** · ตอนสร้าง booking: snapshot `affiliate_id` ลง booking · ✓ ลิงก์ใช้ได้แม้ลูกค้าเปิดใน LINE in-app browser (UX §7) | **MVP (capture)** / V1 (UI สร้างลิงก์) |
| F-AFF-03 | Affiliate Dashboard | ยอดคลิก, conversion, Affiliate Commission สะสม (pending/confirmed/paid), ประวัติ payout + เอกสารภาษี · กราฟรายวัน 30 วัน · ✓ ตัวเลขตรงกับ admin console เสมอ (single source) | V1 |
| F-AFF-04 | Link Generator | จากหน้า product ใดๆ ใน dashboard: สร้างลิงก์สั้น + QR + รูปการ์ดสำหรับแชร์ (มีรูป+ราคา) ภายใน 3 คลิก — ตอบ persona คุณเฟิร์น "30 วินาทีต้องได้ลิงก์" | V1 |
| F-AFF-05 | Payout | รอบเดือน (ทุกวันที่ 15 ของเดือนถัดไป), ขั้นต่ำ 500 บาท, โอน PromptPay/บัญชี · หักภาษี ณ ที่จ่ายอัตโนมัติ + ออกหนังสือรับรอง (50 ทวิ) ดาวน์โหลดได้ใน dashboard (OQ-09) | V1 |

### 15.2 Business Rules (BR-AFF)

| ID | Rule |
|----|------|
| BR-AFF-01 | **ฐานคำนวณ = Markup ที่เกิดจริงหลังหักส่วนลด coupon** — default 20% ของ markup (≈ 1.6–3% ของยอดจอง) ตั้งต่อ tier/รายได้ใน F-ADM-12 · ห้ามคิดจาก GMV (margin พังโดยไม่รู้ตัว) |
| BR-AFF-02 | **Attribution:** last-click ภายใน 30 วัน · ref ใหม่ทับ ref เก่า · จองหลัง cookie หมดอายุ = organic ไม่มีค่าตอบแทน · ลูกค้าที่มาจาก ref แต่ใช้ coupon ด้วย → ได้ทั้งคู่ (Affiliate Commission คิดจาก Markup หลังหัก coupon แล้ว — กันเบิ้ลโดยสูตร ไม่ใช่โดยกฎ) |
| BR-AFF-03 | **Accrual lifecycle:** booking CONFIRMED → สถานะ `pending` · booking COMPLETED (เช็คเอาท์/จบทัวร์) → `confirmed` (พร้อมจ่ายรอบถัดไป) · ยกเลิก/refund ก่อน complete → **Clawback อัตโนมัติ** (ลบ pending หรือหักจากยอดสะสม) |
| BR-AFF-04 | **Fraud rules:** self-booking (email/เบอร์/payment fingerprint ตรงกับ affiliate) = ไม่นับ + ติด flag · click ผิดปกติ (bot pattern) ไม่นับ · จับ pattern จองแล้วยกเลิกซ้ำๆ → ระงับ + คิวตรวจ F-ADM-12 |
| BR-AFF-05 | **Single-tier เท่านั้น** — ไม่มีค่าตอบแทนจากการชวน affiliate ต่อกันเป็นชั้นๆ (D-10, C-CP-06) — กฎนี้คือเส้นแบ่งระหว่าง affiliate marketing กับขายตรงหลายชั้นที่ต้องมีใบอนุญาต |
| BR-AFF-06 | ทุก transaction ของ Affiliate Commission (accrue/clawback/payout) เป็น **append-only ledger** — แก้ยอดตรงๆ ไม่ได้ ต้อง adjust ด้วย entry ใหม่ + เหตุผล (สอดคล้อง NFR-08) |

---

## 16. Channel Partner Program (F-CHN) — B2B2C [V2 ใหม่]

> **โมเดล (D-13):** Platform ที่มีฐานลูกค้าใช้งานอยู่แล้ว (แอปธนาคาร, สายการบิน, loyalty program, super-app) ขาย inventory ของ Asiavoy ให้ลูกค้าปลายทางของเขาผ่าน **Channel API** — เราเป็นผู้รับผิดชอบ fulfillment/voucher/ซัพพอร์ตทั้งหมด, partner ได้ travel offering โดยไม่ต้องสร้าง OTA เอง, เราได้ลูกค้าโดยไม่ต้องซื้อโฆษณา · ส่วนแบ่ง partner คิดจาก **Markup ที่เกิดจริง** บน ledger โครงสร้างเดียวกับ Affiliate (ADR-15/16)
>
> **ขอบเขตที่ไม่ใช่:** ไม่ใช่ B2B bedbank (partner ห้ามขายต่อให้ agent อีกทอด — ขายให้ end customer ของตัวเองเท่านั้น) · ไม่ใช่ white-label เต็มรูปแบบ (V2+ ค่อยประเมิน)

### 16.1 Feature Specs (F-CHN)

| ID | Feature | สเปกย่อ + เกณฑ์ตรวจรับ | Phase |
|----|---------|--------------------------|-------|
| F-CHN-01 | Channel API | REST contract ชุดเดียวกับ frontend เรา (ADR-08): search/quote/book/cancel/booking-status + partner API key, scoped rate limit, idempotency key ต่อ channel · ✓ partner integrate จบได้ใน 1 sprint ด้วย docs อย่างเดียว (วัดกับ partner นำร่อง) | สเปก freeze ใน MVP · เปิดใช้ V1 |
| F-CHN-02 | Deep-link Integration (ทางลัดเริ่มเร็ว) | Partner ฝังลิงก์/banner เข้า funnel ของเรา พร้อม channel attribution (rails เดียวกับ F-AFF-02) — ทางเลือกสำหรับ partner ที่ยังไม่พร้อมลงแรง API | MVP (โครงสร้าง) · ใช้จริงเมื่อมี partner |
| F-CHN-03 | Per-channel Pricing | Markup rule มิติ channel (BR-MKP-01 ระดับ customer group รองรับอยู่แล้ว): ราคา/โปรเฉพาะลูกค้า partner ได้ โดยเคารพ Price Floor เสมอ · ✓ ราคา channel ไม่หลุดไปโชว์ช่องทางอื่น | V1 |
| F-CHN-04 | Channel Webhook + Recon Report | Webhook แจ้งสถานะ booking เข้า ระบบ partner (signature + retry) · รายงาน reconcile รายเดือนต่อ channel: bookings, GMV, ส่วนแบ่ง — รูปแบบที่ฝ่ายการเงินองค์กรยอมรับ (persona คุณปรีชา) | V1 |
| F-CHN-05 | Channel Console (ฝั่งเรา) | ใน F-ADM: สร้าง/ระงับ channel, ตั้งส่วนแบ่ง+pricing rules, ดู health (error rate, latency ต่อ partner), อนุมัติ settlement — audit log ทุก action | V1 |

### 16.2 Business Rules (BR-CHN)

| ID | Rule |
|----|------|
| BR-CHN-01 | ส่วนแบ่ง channel = % ของ Markup ที่เกิดจริง (โครงสร้างเดียวกับ BR-AFF-01) — ห้ามตกลงแบ่งจาก GMV หรือ fee คงที่ต่อ booking โดยไม่ผ่าน decision ใหม่ |
| BR-CHN-02 | Attribution: booking ที่เกิดผ่าน Channel API ผูก channel โดยตรง (ไม่ใช้ cookie) · deep-link ใช้กลไก BR-AFF-02 แต่ channel ชนะ affiliate ถ้าซ้อนกัน (partner คือผู้พาลูกค้ามาในเชิงสัญญา) |
| BR-CHN-03 | Settlement รายเดือนพร้อมเอกสารภาษีครบ (นิติบุคคล — หัก ณ ที่จ่ายตามประเภท, ดู C-TAX-06 ปรับใช้) · clawback เมื่อ refund เหมือน BR-AFF-03 |
| BR-CHN-04 | ทุก channel มี SLA ฝั่งเรา (uptime API, เวลา confirm) เขียนในสัญญา — และ rate limit ฝั่งเขา กัน partner เดียวกิน capacity ระบบ |

---

## 17. Supplier Self-Service — Extranet-lite (F-EXT) [V2 ใหม่ — เลื่อนขึ้นจาก V2 เดิมมาเป็น V1]

> **ทำไมเลื่อนขึ้น:** เมื่อ supply หลัก = direct contract (D-12) ความสดของราคา/ห้องว่างคือความเสี่ยงอันดับหนึ่ง (A-01) — Extranet-lite ย้ายภาระจากทีมเรา (key แทน) ไปให้ supplier ทำเองแบบจำกัดขอบเขต = supply โตได้โดย headcount ไม่โต (M-15)

| ID | Feature | สเปกย่อ + เกณฑ์ตรวจรับ | Phase |
|----|---------|--------------------------|-------|
| F-EXT-01 | Supplier Login + Workspace | บัญชีต่อ property/operator (เชิญโดยทีมเรา — ไม่มี self-signup ใน V1), 2FA, ภาษาไทย/อังกฤษ · เห็นเฉพาะ product ของตัวเอง | V1 |
| F-EXT-02 | Rate & Availability Editor | แก้ราคาต่อวัน, เปิด/ปิดห้องว่าง (allotment ภายใน), stop-sell, ปิดรอบทัวร์ — มีผลทันทีหลัง save + log ทุกการแก้ · ✓ โรงแรมที่ไม่เก่งคอมทำได้บนมือถือ | V1 |
| F-EXT-03 | Booking List + Voucher Verify | รายการ booking ของ property ตัวเอง (เลขยืนยัน, ชื่อ guest, สถานะ) + สแกน/ค้น voucher — ตอบ P-15 ("โรงแรมหาการจองไม่เจอ") จากฝั่ง supplier | V1 |
| F-EXT-04 | Full Extranet | content จัดการเอง, rate plans ซับซ้อน, สัญญา/รายงาน settlement, API push availability | V2 |
