---
version: 3.1.0
status: Draft
last_updated: 2026-06-13
depends_on: [README.md]
---

# 05 — Thai Market Compliance & Localization — Asiavoy

> **V3.1 (2026-06-13 — จากงานวิจัยคู่แข่ง):** เพิ่ม C-PAY-10 (Asiavoy Guarantee/settle-on-check-in — ไม่ใช่ escrow/ประกัน), C-PAY-11 (Local cross-border QR), C-MED-01 (Wellness/Medical vertical) · ขยาย C-LOC-08 ภาษา (มาเลย์/ฮินดี — D-22) · Traceability เพิ่มแถวใหม่
>
> **V3 (2026-06-12):** เพิ่ม 4 หมวดใหม่ — §9 AI (C-AI), §10 Loyalty/Points (C-LOY), §11 UGC/Community (C-UGC), §12 Transport (C-TRN) — รองรับ D-15..D-18 · Watch Items เลื่อนเป็น §13, Traceability เป็น §14 (อัปเดตครบทุกแถวใหม่)
>
> **V2 (2026-06-12):** เพิ่ม C-PDPA-09 (ข้อมูลผ่าน Channel Partner), C-PAY-08 (วิธีจ่ายเงินต่างชาติผ่าน PSP ไทย), C-LOC-09 (ข้อมูลเท่าเทียมทุกภาษา)

> ข้อบังคับทางกฎหมาย ภาษี และธรรมเนียมท้องถิ่นของตลาดไทย ที่เป็น **requirement โดยตรงของระบบ** — ทุกข้อมี ID (`C-xxx-nn`) และถูก map ไปยัง feature ID ใน [ตาราง Traceability](#14-compliance-traceability) ท้ายเอกสาร
>
> ⚠️ เอกสารนี้จัดทำเพื่อการวางแผนระบบ ไม่ใช่คำปรึกษาทางกฎหมาย — ข้อที่ tag `[ที่ปรึกษา]` ต้องยืนยันกับนักกฎหมาย/นักบัญชีก่อน launch

---

## 1. ใบอนุญาตธุรกิจนำเที่ยว (C-LIC)

ออกตาม **พ.ร.บ. ธุรกิจนำเที่ยวและมัคคุเทศก์ พ.ศ. 2551** โดย **กรมการท่องเที่ยว (DOT)**

| ประเภท | รหัสนำหน้า | ขอบเขต | เงินหลักประกัน* |
|--------|------------|--------|------------------|
| ทั่วไป (รวม Outbound) | 11/xxxxx | นำเที่ยวทุกแบบ ทั้งในและต่างประเทศ ลูกค้าไทย+ต่างชาติ | 200,000 บาท |
| นำเที่ยวจากต่างประเทศ (Inbound) | 14/xxxxx | รับนักท่องเที่ยวต่างชาติเที่ยวในไทย | 100,000 บาท |
| ในประเทศ (Domestic) | 12/xxxxx | คนไทยเที่ยวในไทยทั่วประเทศ | 50,000 บาท |
| เฉพาะพื้นที่ | 13/xxxxx | เฉพาะจังหวัดที่จดทะเบียน + ข้างเคียง | 10,000 บาท |

\* อัตรามาตรฐาน — เช็คอัตรา ณ วันยื่นกับกรมการท่องเที่ยวอีกครั้ง ([อ้างอิง](https://www.dot.go.th/news/inform/detail/7219))

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-LIC-01 | การ**ขายทัวร์/แพ็กเกจนำเที่ยว**ต้องมีใบอนุญาตก่อนเปิดขายจริง — มีโทษอาญา | **Launch blocker ฝั่งทัวร์** — อยู่บน critical path | ก่อน MVP launch |
| C-LIC-02 | รับทั้งลูกค้าไทยและต่างชาติ + ทัวร์ทั่วประเทศ → แนะนำ**ประเภททั่วไป (11/)** เงินประกัน 200,000 บาท `[ที่ปรึกษา]` | งบตั้งต้น + เวลาดำเนินการอยู่ในแผนธุรกิจ | ก่อน MVP launch |
| C-LIC-03 | ต้อง**แสดงเลขที่ใบอนุญาต**บนเว็บไซต์ ทุกหน้าที่ขายทัวร์ และใน Voucher · **V3: รวมหน้า Trip Plan (BR-TRP-05)** | Footer + voucher + Trip Plan template | MVP |
| C-LIC-04 | การขาย**ห้องพักอย่างเดียว**โดยทั่วไปไม่เข้าข่ายธุรกิจนำเที่ยว แต่การ**จัดแพ็กเกจห้อง+กิจกรรม/รถรับส่ง**เข้าข่าย `[ที่ปรึกษา]` — **V3: Trip Plan ที่รวมห้อง+กิจกรรม/transfer ทำให้ข้อนี้ active จริง (ดู C-TRN-02)** | เส้นแบ่ง product type ใน data model + ใบอนุญาต 11/ ครอบคลุม | ก่อนเปิด F-TRP (V1) |
| C-LIC-05 | โมเดล "ตัวแทนขายให้ tour operator ที่มีใบอนุญาต" — ความรับผิดของแพลตฟอร์ม `[ที่ปรึกษา]` | สัญญากับ operator เก็บเลขใบอนุญาตไว้แสดง | MVP |

## 2. ทะเบียนธุรกิจอื่นๆ (C-REG)

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-REG-01 | จดทะเบียนนิติบุคคล (บจก.) + วัตถุประสงค์ครอบคลุมธุรกิจนำเที่ยว/ตัวแทนจำหน่าย | ชื่อบริษัทต้องล็อกก่อน (OQ-04) | ก่อนทุกอย่าง |
| C-REG-02 | **ทะเบียนพาณิชย์อิเล็กทรอนิกส์ (DBD)** + ติดเครื่องหมาย DBD Registered | Footer แสดง DBD badge + เลขทะเบียน | ก่อน launch |
| C-REG-03 | **ตลาดแบบตรง (สคบ./OCPB)** — การขายออนไลน์ B2C อาจต้องจดทะเบียน `[ที่ปรึกษา]` | ถ้าต้องจด: หน้าที่เรื่องสิทธิเลิกสัญญา/คืนเงิน (C-CP-02) | ก่อน launch |
| C-REG-04 | จด **VAT (ภ.พ.20)** — OTA ควรจดตั้งแต่แรก | เปิดทาง e-Tax Invoice (C-TAX-03) | ก่อน launch |

## 3. PDPA — พ.ร.บ. คุ้มครองข้อมูลส่วนบุคคล พ.ศ. 2562 (C-PDPA)

โทษปกครองสูงสุด 5,000,000 บาท + โทษอาญาสำหรับข้อมูลอ่อนไหว

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-PDPA-01 | **Lawful basis ต่อ purpose**: การจอง = สัญญา, การตลาด = consent (แยก checkbox ไม่ pre-tick), กันโกง = legitimate interest | Consent management + consent log | MVP |
| C-PDPA-02 | **Privacy Notice ไทย+อังกฤษ** ครบถ้วน · **V3: ระบุการประมวลผลโดย AI + การส่งข้อมูลให้ LLM provider (C-AI-02)** | หน้า static + ลิงก์จาก checkout | MVP |
| C-PDPA-03 | **Cookie consent banner** ตามแนวทาง สคส. | Cookie consent component + tag gating | MVP |
| C-PDPA-04 | **DSR flows**: เข้าถึง/แก้/ลบ/ระงับ/ถอน consent — ตอบใน 30 วัน · **V3: ครอบ chat log + community content** | request form + admin queue (F-ADM-11) | V1 (MVP: email) |
| C-PDPA-05 | **การส่งข้อมูลให้ Supplier**: ต้องมี DPA `[ที่ปรึกษา]` | Checklist ใน supplier onboarding (doc 04 B2) | ก่อนต่อ supplier จริง |
| C-PDPA-06 | **Cross-border transfer**: เลือก region Bangkok ตัดประเด็น — **V3: แต่ LLM API ประมวลผลนอกไทย → ต้องมีมาตรการมาตรา 28-29 (DPA/SCC กับ provider — ดู C-AI-02)** `[ที่ปรึกษา]` | ADR-12 + ADR-17 | ตอน setup AI |
| C-PDPA-07 | **Retention schedule** ต่อ entity · V3: + chat log (C-AI-02), UGC, points ledger (≥5 ปีตามบัญชี) | Data lifecycle jobs + ตาราง §15 ใน ARCHITECTURE | V1 |
| C-PDPA-08 | **DPO**: ประเมินว่าเข้าเกณฑ์ต้องแต่งตั้งหรือไม่ `[ที่ปรึกษา]` — V3: chat log + community + loyalty profile ทำให้ปริมาณ/การติดตามพฤติกรรมเพิ่ม — น้ำหนักไปทาง "ควรมี" | ระบุชื่อ+ช่องทางใน privacy notice | ก่อน scale |
| C-PDPA-09 | **(V2) ข้อมูลผ่าน Channel Partner**: กำหนดบทบาท controller/processor + ข้อสัญญาในสัญญา channel `[ที่ปรึกษา]` | Template สัญญา channel มีหมวด PDPA | ก่อนเปิด F-CHN (V1) |

## 4. กฎเกณฑ์การชำระเงิน (C-PAY)

หลักการใหญ่: **เราไม่แตะเงิน/ไม่เก็บบัตรเอง** — ใช้ PSP ที่มีใบอนุญาต ธปท.

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-PAY-01 | ใช้ **PSP ที่มีใบอนุญาต ธปท.** — ห้ามรับโอนเข้าบัญชีบริษัทตรง | PSP abstraction (ADR-04) | MVP |
| C-PAY-02 | **บัตร**: hosted fields/redirect ของ PSP เท่านั้น (PCI SAQ-A) + 3DS | Checkout ไม่มีฟอร์มบัตรของเรา | MVP |
| C-PAY-03 | **PromptPay**: push payment เพิกถอนไม่ได้ → refund = โอนขาออกแยก — ยืนยัน PSP มี **refund API** (OQ-07) | saga capture-then-confirm (ADR-03) | MVP |
| C-PAY-04 | **ผ่อนชำระ (IPP)**: ขั้นต่ำ ~3,000 บาท เงื่อนไขต่างตามธนาคาร | method eligibility ใน checkout | V1 |
| C-PAY-05 | **ห้าม DCC**: รับชำระ THB เท่านั้น | i18n/currency (ADR-06) | MVP |
| C-PAY-06 | **Webhook ของ PSP**: signature + idempotent + out-of-order | webhook handler (ARCHITECTURE §11) | MVP |
| C-PAY-07 | **Reconciliation** รายวัน — ส่วนต่างเข้า ops queue | Recon job + admin report | V1 (MVP: manual) |
| C-PAY-08 | **(V2) วิธีจ่ายเงินต่างชาติ (Alipay+/UnionPay/JCB)**: ผ่าน PSP ไทยที่เป็น acquirer เท่านั้น · settle THB เสมอ `[ที่ปรึกษา]` (OQ-12) | method eligibility ตาม corridor | V1 |
| C-PAY-09 | **(V3) Partial refund ราย Booking Item** (Trip Plan — BR-TRP-03): PSP ที่เลือกต้องรองรับ partial refund หลายครั้งบน charge เดียว — เพิ่มเข้า checklist OQ-07 | PaymentProvider interface (ADR-04) | ก่อนเปิด F-TRP (V1) |
| C-PAY-10 | **(V3.1) Asiavoy Guarantee / settle-on-check-in — ขอบเขตกฎหมาย:** การถือเงินจนเช็คอิน + เลื่อน settle supplier + ทำการตลาด "Guarantee" **ต้องตรวจว่าไม่เข้าข่ายธุรกิจที่ต้องขอ license** — (ก) **ไม่ใช่ escrow business อิสระ:** เงินไหลผ่าน PSP ที่มี license (C-PAY-01) + merchant account ของเรา เราควบคุมแค่จังหวะ capture/settle ไม่ได้รับฝากเงินบุคคลที่สาม (ข) **ไม่ใช่ "ประกัน":** Guarantee = นโยบายชดเชยบริการของเราเอง ทุนจาก margin — ห้ามใช้คำ/โครงสร้างแบบประกันภัย (เลี่ยง พ.ร.บ.ประกันวินาศภัย) (ค) สอดคล้องสิทธิคืนเงินผู้บริโภค (C-CP-02) `[ที่ปรึกษา]` ยืนยันทั้งสามข้อ + ภาษีเงินที่ถือ (OQ-18) | F-GRT + BR-GRT-04 + ป้าย/ถ้อยคำผ่าน legal · settle-on-check-in ผ่าน PSP delayed-capture (ADR-22) | ก่อนเปิด F-GRT (V1) |
| C-PAY-11 | **(V3.1) Local cross-border QR (DuitNow/QRIS/PayNow/UPI):** รับผ่าน **acquirer ไทยที่เป็น scheme member และมี license ธปท.** เท่านั้น — ไม่ทำสัญญาตรงกับเครือข่ายต่างชาติเอง (หลักเดียวกับ C-PAY-08) · settle THB เสมอ (D-14) · True Price: ค่าธรรมเนียม/อัตราอยู่ในข้อตกลง acquirer ไม่ผลัก FX ให้ลูกค้าหน้าสุดท้าย (แก้ RP-4) · ภาระภาษี/เอกสาร cross-border `[ที่ปรึกษา]` (OQ-19) | Payment method ตาม corridor (F-CORE-07 V3.1) — เปิด/ปิดต่อ corridor ผ่าน config (ADR-23) | V1 (มาเลย์/DuitNow) → V2 (อินเดีย/UPI) |

## 5. ภาษี (C-TAX)

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-TAX-01 | **VAT 7%**: ราคาที่แสดง**ต้องรวม VAT แล้ว** · rate เป็น config effective-dated | Sell Price = VAT-inclusive เสมอ | MVP |
| C-TAX-02 | ⚠️ **agent vs principal**: กระทบ pricing engine + ใครออกใบกำกับ — ต้องได้คำตอบ**ก่อน freeze สเปก pricing** (OQ-05) `[ที่ปรึกษา]` | รองรับทั้งสองโหมดผ่าน config | ก่อนเขียนโค้ด pricing |
| C-TAX-03 | **e-Tax Invoice & e-Receipt**: ผ่าน service provider ที่ได้รับอนุญาต | Checkout เก็บ: เลข 13 หลัก, สาขา, ที่อยู่ | V1 (MVP: PDF + เก็บฟิลด์) |
| C-TAX-04 | **Withholding tax** เมื่อจ่าย Supplier `[ที่ปรึกษา]` | settlement report + หนังสือรับรอง | V1 |
| C-TAX-05 | VAT treatment เฉพาะของ inbound package `[ที่ปรึกษา]` | — | ก่อนขาย inbound package |
| C-TAX-06 | **Affiliate payout = หัก ณ ที่จ่าย** + ออก 50 ทวิ `[ที่ปรึกษา]` (OQ-09) | F-AFF-01 เก็บเลขภาษี · F-AFF-05 หักอัตโนมัติ | V1 |
| C-TAX-07 | **(V3) Voy Points ในมุมภาษี**: points ที่ redeem = ส่วนลดการขาย (ลดฐาน VAT ของรายการนั้น) หรือถือเป็น expense? + แต้มคงค้างเป็น provision ทางบัญชี `[ที่ปรึกษา]` ตอบพร้อม OQ-05/OQ-14 | pricing engine รองรับส่วนลด points ใน VAT base ทั้งสองโหมด + liability report (F-ADM-13) | ก่อนเปิด F-LOY-01 จริง |

## 6. Localization Conventions (C-LOC)

| ID | Convention | กฎ | ผลต่อระบบ |
|----|-----------|-----|------------|
| C-LOC-01 | **ปี พ.ศ. / ค.ศ.** | UI ไทย = พ.ศ., UI อังกฤษ = ค.ศ. — DB/API เก็บ ISO-8601 UTC เสมอ | Date formatter กลางตัวเดียว |
| C-LOC-02 | **รูปแบบวันที่ไทย** | "ศ. 14 ส.ค. 2569" (ย่อ) / เต็ม | i18n date tokens |
| C-LOC-03 | **สกุลเงิน** | "฿1,290" — เก็บ integer สตางค์ | Money type กลาง (ADR-06) |
| C-LOC-04 | **ที่อยู่ไทย** | เลขที่/หมู่/ซอย/ถนน/แขวง/เขต/จังหวัด/รหัสไปรษณีย์ | Address form + ตารางจังหวัด |
| C-LOC-05 | **ชื่อผู้เข้าพัก 2 ภาษา** | ชื่อโรมันบังคับ (ส่งโรงแรม), ชื่อไทย optional | Booking form |
| C-LOC-06 | **เบอร์โทร** | +66, normalize E.164 | Phone input |
| C-LOC-07 | **ปฏิทินฤดูกาลไทย** | สงกรานต์/ปีใหม่/วันหยุดยาว = input ของ Markup season rules | ตาราง seasons แอดมินแก้ได้ |
| C-LOC-08 | **ภาษา UI (V2/V3.1)** | Phased ตาม **D-22 (แก้ลำดับจาก D-14):** ไทย/อังกฤษ → +มาเลย์ (ms-MY) +จีน (zh-CN) → +ฮินดี/อังกฤษอินเดีย (hi/en-IN) +ญี่ปุ่น/เกาหลี — locale เป็น config | i18n 3 ชั้น (ADR-06) — เพิ่มภาษา = เพิ่ม catalog + review ไม่แตะโค้ด |
| C-LOC-09 | **(V2) ข้อมูลเท่าเทียมทุกภาษา** | ข้อมูลที่กระทบการตัดสินใจซื้อครบเท่ากันทุกภาษา — **V3: รวมคำตอบของ Voy (BR-AI-02 ทำให้จริงโดยอัตโนมัติ — component เดียวกัน)** | Fallback chain + TranslatedBadge |

## 7. LINE Ecosystem (C-LINE)

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-LINE-01 | **LINE Official Account** (verified badge) เป็นช่องทางซัพพอร์ตหลัก | ลิงก์ LINE OA ทุกหน้า + voucher · **V3: ปลายทาง Human Handoff (BR-AI-03)** | MVP |
| C-LINE-02 | **LINE Login** เป็น social login อันดับหนึ่ง | Auth (ADR-09) | MVP |
| C-LINE-03 | **Messaging API**: voucher/แจ้งเตือนเป็น Flex Message — คุมต้นทุนต่อข้อความ · **V3: Support Bot ตอบใน LINE OA (OQ-17) — ข้อความที่ bot ส่งนับ cost เดียวกัน** | Notification: LINE-first (V1) | V1 |
| C-LINE-04 | **SMS sender name** จดทะเบียนตามเกณฑ์ กสทช. | เลือกผู้ให้บริการ SMS | MVP |

## 8. คุ้มครองผู้บริโภค — สคบ./OCPB (C-CP)

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-CP-01 | **โฆษณาราคาต้องครบถ้วน** — ราคาที่โชว์ = ราคาที่จ่ายจริง · **V3: รวมราคาที่ Voy บอก (BR-AI-02)** | All-in pricing ทุก surface | MVP |
| C-CP-02 | **สิทธิเลิกสัญญา/คืนเงินตามกฎตลาดแบบตรง** — ข้อยกเว้นบริการระบุวัน `[ที่ปรึกษา]` | แยกสิทธิ์ตามกฎหมาย vs นโยบาย rate plan | ก่อน launch |
| C-CP-03 | **ราคาเปรียบเทียบ (strikethrough) ต้องจริง** | Promotion engine เก็บ price history | V1 |
| C-CP-04 | **รีวิวต้องไม่ปลอม/ไม่จ้าง** — verified-booking-only · **V3: ครอบ Community Post (BR-COM-01) + AI Review Summary ต้อง trace กลับรีวิวจริง (F-AI-03)** | Review + community ผูก booking COMPLETED | V1 |
| C-CP-05 | **Disclosure ของ creator** ตามแนวทาง สคบ. — ToS บังคับ + **V3: ระบบติดป้าย "ลิงก์รับค่าแนะนำ" อัตโนมัติใน feed (C-UGC-04) — เปลี่ยนจากหวังพึ่ง creator เป็นบังคับโดยระบบ** `[ที่ปรึกษา]` ร่าง ToS | F-AFF-01 (ToS) + DisclosureTag อัตโนมัติ | V1 |
| C-CP-06 | **Single-tier เท่านั้น** — ห้ามมีกลไก referral ระหว่าง affiliate โดยสิ้นเชิง `[ที่ปรึกษา]` (OQ-09) — **V3: Commission Tier (BR-TIER) คือขั้นอัตราจากผลงานตัวเอง ไม่ใช่การชวนต่อ — ให้ที่ปรึกษายืนยันการตีความนี้ด้วย** | BR-AFF-05 + BR-TIER-03 — บังคับเชิงสถาปัตยกรรม | V1 |

## 9. AI — Voy (C-AI) [V3 ใหม่]

> หลัก: AI ของเราเป็น "ผู้ช่วยที่ตอบจากข้อมูลจริงของระบบ" — ความเสี่ยงกฎหมายหลักคือ (1) ข้อมูลส่วนบุคคลในบทสนทนา (2) คำตอบที่ทำให้ผู้บริโภคเข้าใจผิด (3) เนื้อหาที่ AI สร้างเผยแพร่โดยไม่ติดป้าย — ทั้งสามถูกปิดด้วย BR-AI + โครงสร้าง grounding (ADR-17)

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-AI-01 | **Disclosure ว่าเป็น AI**: ทุกจุดที่ Voy สื่อสารกับลูกค้า ระบุชัดว่าเป็น AI ไม่ใช่คน (หลัก fairness ผู้บริโภค + แนวปฏิบัติสากล) + ลิงก์คำอธิบายการใช้ข้อมูล | `AIBadge` ทุก surface (UX-PR-09) + หน้านโยบาย AI | MVP (พร้อม F-AI-01) |
| C-AI-02 | **Chat log = ข้อมูลส่วนบุคคล (PDPA)**: กำหนด lawful basis (สัญญา-support / consent-ปรับปรุงบริการ), retention ชัด (default 90 วัน → anonymize — config), DSR ครอบถึง (ลบ/ขอดู), **ส่งข้อมูลให้ LLM provider เท่าที่จำเป็น + DPA + ข้อตกลง no-training + ประเมินมาตรา 28-29 (ประมวลผลนอกไทย)** `[ที่ปรึกษา]` ทบทวนสัญญา provider | `chat-retention` worker + privacy notice update (C-PDPA-02) + DPA กับ LLM provider (ADR-17) | MVP (พร้อม F-AI-01) |
| C-AI-03 | **Grounding requirement (มุม สคบ.)**: ข้อมูลที่กระทบการตัดสินใจซื้อ (ราคา/นโยบาย/เงื่อนไข) ที่ AI สื่อสาร ต้องตรงกับข้อมูลจริงของระบบ 100% — คำตอบผิด = โฆษณาทำให้เข้าใจผิด (C-CP-01) | BR-AI-02 + output filter + eval suite เป็น release gate (ARCHITECTURE §16.4) | MVP |
| C-AI-04 | **Human Handoff ต้องมีจริง**: ช่องทางถึงคนจริงเปิดเสมอ (อย่างน้อยเวลาทำการ) + SLA แสดงตรงไปตรงมา — ห้ามใช้ AI ปิดกั้นการเข้าถึงคน (มุมคุ้มครองผู้บริโภค + แก้ P-13) | BR-AI-03 + handoff_tickets + M-18 | MVP |
| C-AI-05 | **AI-generated content ติดป้าย + ผ่าน review**: เนื้อหาที่ AI สร้างและเผยแพร่ public (Review Summary, Listing copy, Content Kit) ติดป้ายว่า AI สร้าง · content บน funnel หลักต้องผ่านคน review ก่อน publish (คิว F-ADM-06) | ป้ายใน F-AI-03/04/06 + pipeline review | V1 |

## 10. Loyalty — Voy Points (C-LOY) [V3 ใหม่]

> หลัก: ออกแบบให้ points เป็น "ส่วนลด" ไม่ใช่ "เงิน" ตั้งแต่โครงสร้าง (BR-PTS-05, ADR-18) — เส้นที่ห้ามข้ามคือ e-money ตามกฎหมายระบบการชำระเงิน

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-LOY-01 | **อยู่นอกขอบเขต e-money/เงินอิเล็กทรอนิกส์ (ธปท.)**: points แบบ closed-loop — ใช้ได้เฉพาะบนแพลตฟอร์มเรา, ไม่ cash-out, ไม่โอนระหว่างบัญชี, ไม่ซื้อขาย, ได้มาจากการซื้อเท่านั้น (ไม่ใช่เติมเงินแลกแต้ม) `[ที่ปรึกษา]` ยืนยันกับนิยาม/แนว ธปท. (OQ-14) — ถ้าเห็นต่าง: ปรับเป็นคูปองส่วนลดอัตโนมัติ (A-09) | BR-PTS-05 บังคับเชิงสถาปัตยกรรม (ไม่มี endpoint/ตารางรองรับการโอน/ถอน/เติม) | ก่อนเปิด F-LOY-01 จริง |
| C-LOY-02 | **ความเป็นธรรมต่อผู้บริโภค (สคบ.)**: กติกาโปรแกรมเปิดเผยชัด อ่านเข้าใจง่าย · แต้มหมดอายุต้องแจ้งล่วงหน้า (เราตั้ง 30 วัน — BR-PTS-04) · เปลี่ยนกติกาแจ้งล่วงหน้า ≥ 30 วัน และไม่ลดมูลค่าแต้มที่ลูกค้าถืออยู่ | หน้า `/policy/rewards` + notification + BR-PTS-04 | V1 (พร้อม expiry) |
| C-LOY-03 | **บัญชี/ภาษี**: แต้มคงค้าง = ภาระผูกพัน (provision) ต้องวัดได้ทุกงวด · การ redeem กระทบฐาน VAT (ดู C-TAX-07) `[ที่ปรึกษา]` | points liability report (F-ADM-13) + ledger append-only ≥ 5 ปี | MVP (โครง) → ก่อนปิดงบปีแรก |
| C-LOY-04 | **โปรโมชันที่เกี่ยวกับแต้มต้องไม่ทำให้ราคาเข้าใจผิด**: "จ่ายเพียง X เมื่อใช้แต้ม" ต้องแสดงราคาเต็มชัด + เงื่อนไขครบ (สอดคล้อง C-CP-01/03) — bonus points campaign มี budget cap + บันทึก (pattern BR-CPN) | PriceBreakdown แสดงส่วนลดแต้มแยกบรรทัด + F-ADM-13 campaign log | V1 |

## 11. UGC / Community (C-UGC) [V3 ใหม่]

> หลัก: เราเป็น "ผู้ให้บริการ" ที่มี UGC — มีภาระตาม พ.ร.บ. ว่าด้วยการกระทำความผิดเกี่ยวกับคอมพิวเตอร์ฯ + PDPA + ลิขสิทธิ์ · โครงสร้าง verified-only + internal-link-only (ADR-19) ลด surface ความเสี่ยงไปมากแล้ว — ที่เหลือคือกระบวนการ

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-UGC-01 | **พ.ร.บ. คอมพิวเตอร์ฯ**: มีกระบวนการ notice & takedown ที่ใช้ได้จริง (รับแจ้ง → ระงับ → บันทึก) + เก็บ log ตามกฎหมาย (traffic data ตามประกาศที่เกี่ยวข้อง) + ความรับผิดของผู้ให้บริการเมื่อได้รับแจ้งแล้วไม่ดำเนินการ `[ที่ปรึกษา]` กำหนด SLA takedown + แบบฟอร์มรับแจ้ง (OQ-16) | F-COM-04 + F-ADM-14 (`takedown_record`) + soft-delete เก็บหลักฐาน (BR-COM-05) | ก่อนเปิด F-COM-02 (V2) |
| C-UGC-02 | **PDPA ของบุคคลที่สามในโพสต์** (รูปติดคนอื่น): ผู้โพสต์รับผิดชอบหลักตาม ToS + เรามีช่องทาง report หมวด "ละเมิดสิทธิ์" + takedown — privacy notice ระบุการเผยแพร่ UGC | ToS community + ReportSheet หมวด rights | V2 |
| C-UGC-03 | **ลิขสิทธิ์**: ผู้โพสต์ยืนยันเป็นเจ้าของรูป/ข้อความ + ให้ license เราใช้แสดง/ย่อ/แชร์บนแพลตฟอร์ม (ToS) · รับแจ้งละเมิด → takedown ตาม C-UGC-01 | ToS + upload consent ใน PostComposer | V2 |
| C-UGC-04 | **Disclosure ลิงก์รายได้ใน feed**: โพสต์/โปรไฟล์ที่มีลิงก์ ref ของ creator ติดป้าย "ลิงก์รับค่าแนะนำ" **โดยระบบอัตโนมัติ** (ทำ C-CP-05 ให้เป็นจริงเชิงโครงสร้าง) | `DisclosureTag` อัตโนมัติ (BR-COM-03) | V1 (Share Card) → V2 (feed) |

## 12. Transport — Private Transfer (C-TRN) [V3 ใหม่ — เปิดใช้ V2 ของระบบ]

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-TRN-01 | **Operator ต้องมีใบอนุญาตขนส่งถูกประเภท**: รถรับจ้าง/รถตู้พร้อมคนขับต้องมีใบอนุญาตประกอบการขนส่ง + ทะเบียนรถถูกประเภท + ประกันภัยผู้โดยสาร — ความรับผิดของแพลตฟอร์มในฐานะตัวกลาง `[ที่ปรึกษา]` (OQ-15) | Canonical model เก็บ `operatorTransportLicenseNo` + `insuranceRef` (doc 04 D1) — บังคับก่อนขึ้นระบบ + แสดงบน voucher | ก่อนเปิด F-TRP-03 (V2) |
| C-TRN-02 | **Trip Plan ที่รวมห้อง+กิจกรรม/transfer = แพ็กเกจนำเที่ยว** ตามนิยาม พ.ร.บ. ธุรกิจนำเที่ยวฯ — ใบอนุญาต 11/ ของเราครอบคลุม แต่ต้องแสดงเลขใบอนุญาตบน Trip Plan/voucher (C-LIC-03/04) `[ที่ปรึกษา]` ยืนยันขอบเขต | BR-TRP-05 — เลขใบอนุญาตบนทุก Trip Plan surface | ก่อนเปิด F-TRP (V1) |

### 12.1 Wellness/Medical Tourism (C-MED) [V3.1 — backlog vertical, KF-5]

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-MED-01 | **(V3.1) ตัวกลางบริการเวลเนส/การแพทย์:** เราเป็น**ช่องทางจอง partner ที่ได้รับการรับรองเท่านั้น — ไม่ให้คำแนะนำทางการแพทย์ ไม่รับผิดในผลการรักษา** · partner (รพ./คลินิก/สปาการแพทย์) ต้องมีใบอนุญาตสถานพยาบาลถูกต้อง · โฆษณาบริการการแพทย์อยู่ใต้ พ.ร.บ. สถานพยาบาลฯ + ประกาศที่เกี่ยวข้อง (ห้ามโฆษณาเกินจริง/รับประกันผล) · ข้อมูลสุขภาพ = ข้อมูลอ่อนไหวตาม PDPA (ฐาน consent ชัดเจน + มาตรการพิเศษ) `[ที่ปรึกษา]` (OQ-20) | เกณฑ์รับรอง partner ใน F-ADM-07 + ป้าย "partner รับรอง" + แยก consent ข้อมูลสุขภาพ (C-PDPA) | ก่อนเปิด vertical wellness (V2/V3) |

## 13. Watch Items (C-WATCH)

| ID | เรื่อง | สถานะ | การเตรียมตัว |
|----|--------|--------|----------------|
| C-WATCH-01 | ค่าเหยียบแผ่นดินนักท่องเที่ยวต่างชาติ | เลื่อนมาตลอด | ถ้ามา: สื่อสารใน FAQ |
| C-WATCH-02 | อัตรา VAT (7% เป็นอัตราลดชั่วคราว) | ติดตามพระราชกฤษฎีกา | VAT rate config effective-dated |
| C-WATCH-03 | มาตรฐาน e-Tax ปรับเวอร์ชัน | ติดตาม ETDA | ใช้ service provider |
| C-WATCH-04 | พ.ร.ฎ. แพลตฟอร์มดิจิทัล (ETDA) — จดแจ้งแพลตฟอร์มตัวกลาง `[ที่ปรึกษา]` | มีผลแล้วสำหรับแพลตฟอร์มเข้าเกณฑ์ — **V3: community/marketplace ลักษณะเพิ่ม น้ำหนักไปทาง "เข้าเกณฑ์"** | ประเมิน + จดแจ้งถ้าเข้า |
| **C-WATCH-05 (V3)** | **กฎหมาย/แนวกำกับ AI ของไทย** (ร่างกฎหมาย AI, แนวทาง สคส. เรื่อง AI กับข้อมูลส่วนบุคคล) | ยังเป็นร่าง/แนวทาง — ติดตาม | สถาปัตยกรรม C-AI-01..05 ออกแบบตามหลักสากล (disclosure/grounding/human oversight) แล้ว — ปรับ config ได้เมื่อกฎจริงออก |

---

## 14. Compliance Traceability

> ทุกแถวต้องมีปลายทางเป็น feature/ADR หรือ "accepted gap + owner" — อัปเดตล่าสุด: V3 pass 2026-06-12

| Compliance ID | ปลายทาง (Feature/ADR/Doc) | สถานะ |
|---------------|---------------------------|--------|
| C-LIC-01, C-LIC-02 | PRD §13 (compliance gate) + OQ-06 | ✅ mapped — รอ legal |
| C-LIC-03 | F-CORE-08 + `TrustStrip` + **BR-TRP-05 (V3)** | ✅ mapped |
| C-LIC-04 | F-TRP + C-TRN-02 — active เมื่อเปิด Trip Plan | ✅ mapped — รอ legal (V1) |
| C-LIC-05 | F-ADM-07 (`operatorLicenseNo`) + doc 04 Part C | ✅ mapped |
| C-REG-01..04 | PRD §13 compliance gate + `TrustStrip` + OQ-04 | ✅ mapped |
| C-PDPA-01..03 | F-CORE-15 (`ConsentBanner`, consent_logs) + privacy notice (รวม AI) | ✅ mapped |
| C-PDPA-04 | F-ADM-11 (V1) — ครอบ chat/UGC | ✅ mapped |
| C-PDPA-05 | doc 04 B2 (DPA checklist) | ✅ mapped |
| C-PDPA-06 | ADR-12 (region BKK) + **ADR-17 (DPA กับ LLM provider — C-AI-02)** | ✅ mapped — รอ legal review สัญญา provider |
| C-PDPA-07, C-PDPA-08 | ARCHITECTURE §15 (data map V3) + retention jobs | ✅ mapped |
| C-PDPA-09 | สัญญา channel template + privacy notice | ✅ mapped — รอ legal (V1) |
| C-PAY-01..02 | ADR-04 + F-CORE-07 | ✅ mapped |
| C-PAY-03 | ADR-03 + BR-CXL-03 + OQ-07 | ✅ mapped |
| C-PAY-04 | F-CORE-07 (V1) | ✅ mapped |
| C-PAY-05 | ADR-06 + F-CORE-13 | ✅ mapped |
| C-PAY-06..07 | ARCHITECTURE §11 | ✅ mapped |
| C-PAY-08 | F-CORE-07 V2 + OQ-12 | ✅ mapped — รอเช็ค PSP |
| **C-PAY-09 (V3)** | ADR-04 (partial refund) + BR-TRP-03 + OQ-07 checklist | ✅ mapped — รอเช็ค PSP |
| **C-PAY-10 (V3.1)** | F-GRT + BR-GRT-04 + ADR-22 + OQ-18 — ถ้อยคำ Guarantee ผ่าน legal (ไม่ใช่ประกัน/escrow) | ✅ mapped — รอ legal |
| **C-PAY-11 (V3.1)** | F-CORE-07 V3.1 + ADR-23 + OQ-19 (acquirer Local QR) | ✅ mapped — รอเช็ค acquirer |
| **C-MED-01 (V3.1)** | scope §4 Wellness + F-ADM-07 (เกณฑ์รับรอง) + OQ-20 | ✅ mapped — รอ legal (backlog) |
| C-TAX-01 | F-CORE-04 (VAT-inclusive `PriceTag`) | ✅ mapped |
| C-TAX-02 | BR-MKP-07 + `quotes.vat_mode` + OQ-05 — **blocker ก่อนโค้ด pricing** | ✅ mapped — รอ accountant |
| C-TAX-03 | F-CORE-12 + `tax_invoice_profiles` | ✅ mapped |
| C-TAX-04..05 | V1 settlement report — gap ยอมรับใน MVP, owner: accountant | ✅ logged gap |
| C-TAX-06 | F-AFF-01/05 + OQ-09 | ✅ mapped — รอ accountant |
| **C-TAX-07 (V3)** | BR-PTS + F-ADM-13 (liability) + OQ-14 — ตอบพร้อม OQ-05 | ✅ mapped — รอ accountant |
| C-LOC-01..03 | ADR-06 + formatter กลาง | ✅ mapped |
| C-LOC-04 | F-CORE-12 (address form) | ✅ mapped |
| C-LOC-05 | F-HTL-06 / doc 04 A2 | ✅ mapped |
| C-LOC-06 | `GuestForm` | ✅ mapped |
| C-LOC-07 | BR-MKP-05 + F-ADM-01 | ✅ mapped |
| C-LOC-08 | ADR-06 + F-CORE-13 | ✅ mapped |
| C-LOC-09 | ADR-06 fallback chain + UX-PR-08 + **BR-AI-02 (V3)** | ✅ mapped |
| C-LINE-01 | F-CORE-11 + `LineCTA` + **handoff ปลายทาง (BR-AI-03)** | ✅ mapped |
| C-LINE-02 | F-CORE-10 / ADR-09 | ✅ mapped |
| C-LINE-03 | F-CORE-08/11 + **F-AI-01 ใน LINE (OQ-17)** | ✅ mapped |
| C-LINE-04 | F-CORE-11 (SMS) | ✅ mapped |
| C-CP-01 | F-CORE-04 + UX-PR-01 + **BR-AI-02 (V3)** | ✅ mapped |
| C-CP-02 | BR-CXL + `[ที่ปรึกษา]` | ✅ mapped — รอ legal |
| C-CP-03 | BR-CPN + price history (V1) | ✅ logged gap (MVP) |
| C-CP-04 | F-CORE-14 + **BR-COM-01 + F-AI-03 trace (V3)** | ✅ mapped |
| C-CP-05 | F-AFF-01 (ToS) + **C-UGC-04 DisclosureTag อัตโนมัติ (V3)** | ✅ mapped — รอ legal ร่าง ToS |
| C-CP-06 | BR-AFF-05 + **BR-TIER-03 (V3)** + OQ-09 | ✅ mapped — รอ legal |
| **C-AI-01 (V3)** | `AIBadge` (UX-PR-09) + หน้านโยบาย AI | ✅ mapped |
| **C-AI-02 (V3)** | BR-AI-05 + `chat-retention` worker + DPA LLM provider (ADR-17) + privacy notice | ✅ mapped — รอ legal review สัญญา |
| **C-AI-03 (V3)** | BR-AI-02 + output filter + eval gate (ARCH §16.4) | ✅ mapped |
| **C-AI-04 (V3)** | BR-AI-03 + `handoff_tickets` + M-18 | ✅ mapped |
| **C-AI-05 (V3)** | ป้าย AI ใน F-AI-03/04/06 + คิว review F-ADM-06 | ✅ mapped |
| **C-LOY-01 (V3)** | BR-PTS-05 (closed-loop เชิงสถาปัตยกรรม) + OQ-14 + A-09 | ✅ mapped — รอ legal |
| **C-LOY-02 (V3)** | BR-PTS-04 + `/policy/rewards` + `ExpiryNotice` | ✅ mapped |
| **C-LOY-03 (V3)** | F-ADM-13 liability report + C-TAX-07 | ✅ mapped — รอ accountant |
| **C-LOY-04 (V3)** | `PriceBreakdown` แยกบรรทัดแต้ม + campaign log F-ADM-13 | ✅ mapped |
| **C-UGC-01 (V3)** | F-COM-04 + F-ADM-14 `takedown_record` + BR-COM-05 + OQ-16 | ✅ mapped — รอ legal (V2) |
| **C-UGC-02 (V3)** | ToS community + ReportSheet | ✅ mapped — รอ legal (V2) |
| **C-UGC-03 (V3)** | ToS + upload consent ใน PostComposer | ✅ mapped — รอ legal (V2) |
| **C-UGC-04 (V3)** | `DisclosureTag` อัตโนมัติ (BR-COM-03) | ✅ mapped |
| **C-TRN-01 (V3)** | doc 04 D1 (license+insurance บังคับ) + OQ-15 | ✅ mapped — รอ legal (V2) |
| **C-TRN-02 (V3)** | BR-TRP-05 + C-LIC-04 | ✅ mapped — รอ legal (V1) |

**แหล่งอ้างอิงหลัก:**
- [กรมการท่องเที่ยว — ประเภทธุรกิจนำเที่ยวและเงินหลักประกัน](https://www.dot.go.th/news/inform/detail/7219)
- [Biz Portal — ขอใบอนุญาตธุรกิจนำเที่ยว](https://portal.info.go.th/starting-a-tourism-business-with-bizportal/)
- พ.ร.บ. ธุรกิจนำเที่ยวและมัคคุเทศก์ พ.ศ. 2551 · พ.ร.บ. คุ้มครองข้อมูลส่วนบุคคล พ.ศ. 2562 · พ.ร.บ. ขายตรงและตลาดแบบตรง พ.ศ. 2545 · พ.ร.บ. ว่าด้วยการกระทำความผิดเกี่ยวกับคอมพิวเตอร์ฯ · พ.ร.บ. ระบบการชำระเงิน พ.ศ. 2560 (ขอบเขต e-money/escrow — C-PAY-10) · พ.ร.บ. ประกันวินาศภัย (เส้นแบ่ง "Guarantee" ≠ ประกัน — C-PAY-10) · พ.ร.บ. การขนส่งทางบก (ใบอนุญาต operator — C-TRN) · พ.ร.บ. สถานพยาบาล พ.ศ. 2541 + ประกาศโฆษณาบริการการแพทย์ (C-MED-01)
- งานวิจัยต้นทาง V3.1: `Asian_OTA_Competitive_Analysis.docx` (เจ้าของโปรเจกต์ — สรุปใน `docs/brainstorms/2026-06-13-asiavoy-killing-features-from-competitive-research.md`)
