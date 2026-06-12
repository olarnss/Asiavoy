---
version: 2.0.0
status: Draft
last_updated: 2026-06-12
depends_on: [README.md]
---

# 05 — Thai Market Compliance & Localization — Asiavoy

> **V2 (2026-06-12):** เพิ่ม C-PDPA-09 (ข้อมูลผ่าน Channel Partner), C-PAY-08 (วิธีจ่ายเงินต่างชาติผ่าน PSP ไทย), C-LOC-09 (ข้อมูลเท่าเทียมทุกภาษา) — ฐานปฏิบัติการยังเป็นไทย (D-11: "Asia" คือฝั่ง demand/ภาษา) ข้อบังคับไทยจึงยังเป็นแกนทั้งหมด

> ข้อบังคับทางกฎหมาย ภาษี และธรรมเนียมท้องถิ่นของตลาดไทย ที่เป็น **requirement โดยตรงของระบบ** — ทุกข้อมี ID (`C-xxx-nn`) และจะถูก map ไปยัง feature ID ใน [ตาราง Traceability](#10-compliance-traceability) ท้ายเอกสาร
>
> ⚠️ เอกสารนี้จัดทำเพื่อการวางแผนระบบ ไม่ใช่คำปรึกษาทางกฎหมาย — ข้อที่ tag `[ที่ปรึกษา]` ต้องยืนยันกับนักกฎหมาย/นักบัญชีก่อน launch

---

## 1. ใบอนุญาตธุรกิจนำเที่ยว (C-LIC)

ออกตาม **พ.ร.บ. ธุรกิจนำเที่ยวและมัคคุเทศก์ พ.ศ. 2551** โดย **กรมการท่องเที่ยว (DOT)** — หมายเหตุ: คนทั่วไปมักเรียก "ใบอนุญาต ททท./TAT" แต่หน่วยงานออกใบอนุญาตจริงคือกรมการท่องเที่ยว (สำนักทะเบียนธุรกิจนำเที่ยวและมัคคุเทศก์)

| ประเภท | รหัสนำหน้า | ขอบเขต | เงินหลักประกัน* |
|--------|------------|--------|------------------|
| ทั่วไป (รวม Outbound) | 11/xxxxx | นำเที่ยวทุกแบบ ทั้งในและต่างประเทศ ลูกค้าไทย+ต่างชาติ | 200,000 บาท |
| นำเที่ยวจากต่างประเทศ (Inbound) | 14/xxxxx | รับนักท่องเที่ยวต่างชาติเที่ยวในไทย | 100,000 บาท |
| ในประเทศ (Domestic) | 12/xxxxx | คนไทยเที่ยวในไทยทั่วประเทศ | 50,000 บาท |
| เฉพาะพื้นที่ | 13/xxxxx | เฉพาะจังหวัดที่จดทะเบียน + ข้างเคียง ลูกค้าไทยเท่านั้น | 10,000 บาท |

\* อัตรามาตรฐาน — เคยมีมาตรการลดชั่วคราวช่วงโควิด ให้เช็คอัตรา ณ วันยื่นกับกรมการท่องเที่ยวอีกครั้ง ([อ้างอิง: กรมการท่องเที่ยว](https://www.dot.go.th/news/inform/detail/7219))

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-LIC-01 | การ**ขายทัวร์/แพ็กเกจนำเที่ยว**บนแพลตฟอร์มเข้าข่ายธุรกิจนำเที่ยว ต้องมีใบอนุญาตก่อนเปิดขายจริง — มีโทษอาญา (จำคุก/ปรับ) หากประกอบกิจการโดยไม่มีใบอนุญาต | **Launch blocker ฝั่งทัวร์** — อยู่บน critical path ของ roadmap | ก่อน MVP launch |
| C-LIC-02 | แพลตฟอร์มเรารับทั้งลูกค้าไทยและต่างชาติ + ทัวร์ทั่วประเทศ → แนะนำขอ**ประเภททั่วไป (11/)** เงินประกัน 200,000 บาท `[ที่ปรึกษา]` ยืนยันประเภทที่เหมาะสม | งบตั้งต้น + เวลาดำเนินการต้องอยู่ในแผนธุรกิจ | ก่อน MVP launch |
| C-LIC-03 | ต้อง**แสดงเลขที่ใบอนุญาต**บนเว็บไซต์ ทุกหน้าที่ขายทัวร์ และในเอกสาร Voucher | Footer component + voucher template มีฟิลด์เลขใบอนุญาต | MVP |
| C-LIC-04 | การขาย**ห้องพักอย่างเดียว** (ไม่พ่วงนำเที่ยว) โดยทั่วไปไม่เข้าข่ายธุรกิจนำเที่ยว แต่การ**จัดแพ็กเกจห้อง+กิจกรรม/รถรับส่ง** อาจเข้าข่าย `[ที่ปรึกษา]` | กำหนดเส้นแบ่ง product type ใน data model (hotel-only vs package) | ก่อนทำ Packages (V2) |
| C-LIC-05 | กรณีโมเดล "ตัวแทนขายให้ tour operator ที่มีใบอนุญาตอยู่แล้ว" — ความรับผิดและความจำเป็นของใบอนุญาตของตัวแพลตฟอร์มเอง `[ที่ปรึกษา]` (แนวปฏิบัติ OTA ในไทยส่วนใหญ่ถือใบอนุญาตเอง) | สัญญากับ tour operator ต้องเก็บเลขใบอนุญาตของ operator ไว้แสดง | MVP |

## 2. ทะเบียนธุรกิจอื่นๆ (C-REG)

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-REG-01 | จดทะเบียนนิติบุคคล (บจก.) + วัตถุประสงค์ครอบคลุมธุรกิจนำเที่ยว/ตัวแทนจำหน่าย | ชื่อบริษัทต้องล็อกก่อน (OQ-04) | ก่อนทุกอย่าง |
| C-REG-02 | **ทะเบียนพาณิชย์อิเล็กทรอนิกส์ (DBD)** สำหรับการขายออนไลน์ + ติดเครื่องหมาย DBD Registered บนเว็บ | Footer แสดง DBD badge + เลขทะเบียน | ก่อน launch |
| C-REG-03 | **ตลาดแบบตรง (สคบ./OCPB)** ตาม พ.ร.บ. ขายตรงและตลาดแบบตรงฯ — การขายออนไลน์ B2C อาจต้องจดทะเบียนตลาดแบบตรง มีข้อยกเว้นบางกรณีที่เปลี่ยนตามกฎกระทรวง `[ที่ปรึกษา]` | ถ้าต้องจด: มีหน้าที่ตามกฎหมายเรื่องสิทธิเลิกสัญญา/คืนเงิน (ดู C-CP-02) | ก่อน launch |
| C-REG-04 | จด **VAT (ภ.พ.20)** เมื่อรายได้เกิน 1.8 ล้านบาท/ปี — OTA ควรจดตั้งแต่แรก (ลูกค้าองค์กรต้องการใบกำกับภาษี) | เปิดทาง e-Tax Invoice (C-TAX-03) | ก่อน launch |

## 3. PDPA — พ.ร.บ. คุ้มครองข้อมูลส่วนบุคคล พ.ศ. 2562 (C-PDPA)

โทษปกครองสูงสุด 5,000,000 บาท + โทษอาญาสำหรับข้อมูลอ่อนไหว — บังคับใช้เต็มรูปแบบแล้ว

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-PDPA-01 | **Lawful basis ต่อ purpose**: ข้อมูลการจอง = ฐานสัญญา (ไม่ต้องขอ consent), การตลาด/newsletter = ฐาน consent (แยก checkbox ไม่ pre-tick), กันโกง = legitimate interest | Consent management ใน checkout + profile; เก็บ consent log (เวลา, เวอร์ชันข้อความ) | MVP |
| C-PDPA-02 | **Privacy Notice ไทย+อังกฤษ** ระบุ: ข้อมูลที่เก็บ, purpose, ระยะเวลาเก็บ, การส่งต่อให้ Supplier/PSP, สิทธิเจ้าของข้อมูล, ช่องทางติดต่อ | หน้า static + ลิงก์จาก checkout ก่อนกดจ่าย | MVP |
| C-PDPA-03 | **Cookie consent banner** ตามแนวทาง สคส. (PDPC) — จำแนกหมวด necessary/analytics/marketing, ปฏิเสธได้จริง | Cookie consent component + tag manager gating | MVP |
| C-PDPA-04 | **DSR flows**: ขอเข้าถึง/แก้ไข/ลบ/ระงับ/ถอน consent — ตอบภายใน 30 วัน | หน้า request form + admin queue สำหรับจัดการ DSR + audit log | V1 (MVP: รับทาง email ได้) |
| C-PDPA-05 | **การส่งข้อมูลให้ Supplier** (ชื่อผู้เข้าพัก, ติดต่อ): จำเป็นตามสัญญา — ต้องมี **DPA (Data Processing Agreement)** หรือข้อสัญญาคุ้มครองข้อมูลกับ Supplier และ PSP ทุกราย `[ที่ปรึกษา]` ว่ารายไหนเป็น processor vs controller ร่วม | Checklist ใน supplier onboarding (doc 04 Part B รวมข้อนี้แล้ว) | ก่อนต่อ supplier จริง |
| C-PDPA-06 | **Cross-border transfer**: ถ้า host นอกไทย (เช่น AWS Singapore) ต้องมีมาตรการคุ้มครองที่เหมาะสมตามมาตรา 28-29 — เลือก region Bangkok (ap-southeast-7) ตัดประเด็นนี้ได้ | Input ของ ADR-12 (infra region) | ตัดสินตอน setup infra |
| C-PDPA-07 | **Retention schedule**: ข้อมูลบัญชี/การจองเก็บตามอายุความ+กฎหมายบัญชี/ภาษี (5 ปีขั้นต่ำสำหรับเอกสารภาษี `[ที่ปรึกษา]`), ข้อมูลการตลาดลบเมื่อถอน consent | Data lifecycle job + ตาราง retention ต่อ entity ใน ARCHITECTURE §15 | V1 |
| C-PDPA-08 | **DPO**: ประเมินว่าธุรกิจเข้าเกณฑ์ต้องแต่งตั้ง DPO หรือไม่ (core activity = ติดตามพฤติกรรมอย่างเป็นระบบ/ข้อมูลจำนวนมาก) `[ที่ปรึกษา]` | ถ้าต้องมี: ระบุชื่อ+ช่องทางใน privacy notice | ก่อน scale |
| C-PDPA-09 | **(V2) ข้อมูลผ่าน Channel Partner**: partner ส่งข้อมูลลูกค้าของเขามาให้เราเพื่อทำ booking — ต้องกำหนดบทบาท controller/processor/joint controller + ข้อสัญญาคุ้มครองข้อมูลในสัญญา channel ทุกฉบับ และ privacy notice ของเราต้องระบุการรับข้อมูลจาก partner `[ที่ปรึกษา]` | Template สัญญา channel (BR-CHN) มีหมวด PDPA บังคับ · เก็บ data-source ต่อ booking (`channel_id`) เพื่อรองรับ DSR ข้ามองค์กร | ก่อนเปิด F-CHN (V1) |

## 4. กฎเกณฑ์การชำระเงิน (C-PAY)

หลักการใหญ่: **เราไม่แตะเงิน/ไม่เก็บบัตรเอง** — ใช้ PSP ที่มีใบอนุญาต ธปท. (e-Payment license) เป็นผู้รับชำระ ทำให้เราอยู่นอก scope การขอใบอนุญาต payment เองและลด PCI scope เหลือ SAQ-A

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-PAY-01 | ใช้ **PSP ที่มีใบอนุญาต ธปท.** (candidates: Opn/Omise, 2C2P, K-Payment, Stripe TH) — ห้ามรับโอนเข้าบัญชีบริษัทตรงในระบบ production | PSP abstraction layer (ADR-04) | MVP |
| C-PAY-02 | **บัตรเครดิต/เดบิต**: hosted fields/redirect ของ PSP เท่านั้น (PCI SAQ-A), บังคับ 3-D Secure ตามที่ issuer ไทยกำหนด | Checkout ไม่มีฟอร์มบัตรของเราเอง — embed ของ PSP | MVP |
| C-PAY-03 | **PromptPay (Tag 30 dynamic QR)**: เป็น push payment **เพิกถอนไม่ได้ ไม่มี chargeback** → การคืนเงิน = โอนขาออกแยกธุรกรรม มี SLA ต่างจากบัตร — ต้องยืนยันว่า PSP ที่เลือกมี **refund API สำหรับ PromptPay** (OQ-07) | Booking saga ฝั่ง PromptPay เป็น capture-then-confirm (ADR-03); refund pipeline แยก method | MVP |
| C-PAY-04 | **ผ่อนชำระ (IPP)**: ขั้นต่ำต่อรายการโดยทั่วไป ~3,000 บาท เงื่อนไขต่างกันตามธนาคารผู้ออกบัตร/แคมเปญ | Payment method eligibility rules ใน checkout (ซ่อน IPP ถ้ายอดไม่ถึง) | V1 |
| C-PAY-05 | **ห้าม DCC / ชาร์จสกุลอื่น**: รับชำระเป็น THB เท่านั้น สกุลอื่นแสดงเป็นราคาประมาณการ labeled | i18n/currency (ADR-06) | MVP |
| C-PAY-06 | **Webhook ของ PSP**: ตรวจ signature, idempotent processing, รองรับ out-of-order delivery | Payment webhook handler spec (ARCHITECTURE §11) | MVP |
| C-PAY-07 | **Reconciliation**: กระทบยอด PSP settlement กับ booking ทุกวัน — ส่วนต่างเข้า ops queue | Recon job + admin report | V1 (MVP: manual export) |
| C-PAY-08 | **(V2) วิธีจ่ายเงินต่างชาติ (Alipay+/UnionPay/JCB)**: รับผ่าน **PSP ไทยที่มี license และเป็น acquirer ของ method นั้น**เท่านั้น — เราไม่ทำสัญญาตรงกับ wallet จีน/เครือข่ายต่างชาติเอง (ตัดประเด็น license ข้ามประเทศ) · settle เข้าเราเป็น THB เสมอ (D-14) · ค่าธรรมเนียม/อัตราของ method เหล่านี้สูงกว่าบัตรปกติ — ใส่ใน pricing assumption `[ที่ปรึกษา]` ยืนยันภาระภาษี/เอกสารเพิ่มเติม (OQ-12) | Payment method eligibility ตาม locale (F-CORE-07 V2) — เปิด/ปิดต่อ corridor ผ่าน config | V1 (corridor จีน) |

## 5. ภาษี (C-TAX)

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-TAX-01 | **VAT 7%** (อัตราลดตามพระราชกฤษฎีกา ต่ออายุเป็นระยะ — ติดตามการเปลี่ยนแปลง): ราคาที่แสดงต่อผู้บริโภค**ต้องรวม VAT แล้ว** | Sell Price = VAT-inclusive เสมอใน UI; VAT rate เป็น config ไม่ hardcode | MVP |
| C-TAX-02 | ⚠️ **คำถามชี้ขาด agent vs principal**: เราเป็น "ตัวแทน" (VAT คิดบน markup/ค่าบริการของเรา, ใบกำกับภาษีค่าห้องออกโดยโรงแรมถึงลูกค้า) หรือ "ผู้ขายหลัก" (VAT บนราคาเต็ม, เราออกใบกำกับเอง)? **กระทบ pricing engine + ใครออกใบกำกับ + รายงานภาษีโดยตรง** — ต้องได้คำตอบจากนักบัญชี**ก่อน freeze สเปก pricing engine** (OQ-05) `[ที่ปรึกษา]` | โครงสร้าง invoice/receipt + ฟิลด์ VAT ใน data model รอคำตอบนี้; ออกแบบให้รองรับทั้งสองโหมดไว้ก่อน | ก่อนเขียนโค้ด pricing |
| C-TAX-03 | **e-Tax Invoice & e-Receipt** (มาตรฐานกรมสรรพากร/ETDA): ใช้ผู้ให้บริการที่ได้รับอนุญาต (service provider) ออก XML ลงลายเซ็นดิจิทัล — ลูกค้าองค์กรต้องการแน่นอน | Checkout เก็บ: ประเภทบุคคล/นิติบุคคล, ชื่อตามทะเบียน, **เลขผู้เสียภาษี 13 หลัก**, **สำนักงานใหญ่/สาขา + รหัสสาขา 5 หลัก**, ที่อยู่ตามทะเบียน | V1 (MVP: ใบเสร็จ PDF ธรรมดา + เก็บฟิลด์ครบไว้ก่อน) |
| C-TAX-04 | **Withholding tax** เมื่อจ่ายเงินให้ Supplier ในประเทศ (ค่าบริการหัก ณ ที่จ่าย 3% กรณีเราเป็นผู้จ่ายตามโมเดล principal) `[ที่ปรึกษา]` | Supplier settlement report + หนังสือรับรองหักภาษี | V1 |
| C-TAX-05 | ภาษีพิเศษของธุรกิจนำเที่ยว/บริการ inbound บางกรณีมี VAT treatment เฉพาะ `[ที่ปรึกษา]` | — | ก่อนขาย inbound package |
| C-TAX-06 | **Affiliate payout = เงินได้ที่ต้องหักภาษี ณ ที่จ่าย** (บุคคลธรรมดา/นิติบุคคล อัตราต่างกัน — ค่าบริการ/ค่านายหน้า) + ออกหนังสือรับรอง 50 ทวิ ให้ทุกงวด `[ที่ปรึกษา]` ยืนยันอัตราและประเภทเงินได้ (OQ-09) | F-AFF-01 ต้องเก็บเลขผู้เสียภาษี/เลขบัตร ตั้งแต่สมัคร · F-AFF-05 หักอัตโนมัติ + เอกสารดาวน์โหลดได้ | V1 (ก่อนเปิด Affiliate) |

## 6. Localization Conventions (C-LOC)

| ID | Convention | กฎ | ผลต่อระบบ |
|----|-----------|-----|------------|
| C-LOC-01 | **ปี พ.ศ. / ค.ศ.** | UI ภาษาไทยแสดง พ.ศ. (2569), UI อังกฤษแสดง ค.ศ. (2026) — **ฐานข้อมูล/API เก็บ ISO-8601 ค.ศ. UTC เสมอ** การแปลงทำที่ presentation layer เท่านั้น | Date formatter กลางตัวเดียว ห้ามแปลงเองตามหน้า — บั๊กคลาสสิกคือจองผิดปี |
| C-LOC-02 | **รูปแบบวันที่ไทย** | "ศ. 14 ส.ค. 2569" (ย่อ) / "วันศุกร์ที่ 14 สิงหาคม 2569" (เต็ม) — Date picker ต้องโชว์ทั้งสองปฏิทินถูกต้อง | i18n date tokens + ชื่อเดือนย่อไทย |
| C-LOC-03 | **สกุลเงิน** | "฿1,290" หรือ "1,290 บาท" — ไม่แสดงทศนิยมเมื่อเป็น .00; **เก็บเป็น integer สตางค์**ในระบบ | Money type กลาง (ADR-06) |
| C-LOC-04 | **ที่อยู่ไทย** | โครงสร้างฟิลด์: เลขที่ / หมู่ / อาคาร-ห้อง / ซอย / ถนน / **แขวง-ตำบล / เขต-อำเภอ / จังหวัด (77)** / รหัสไปรษณีย์ 5 หลัก — จำเป็นสำหรับ e-Tax invoice | Address form component + ตารางจังหวัด/อำเภอ/ตำบล |
| C-LOC-05 | **ชื่อผู้เข้าพัก 2 ภาษา** | คำนำหน้า (นาย/นาง/นางสาว/ด.ช./ด.ญ. หรือ Mr/Mrs/Ms) + ชื่อไทยสำหรับสื่อสาร + **ชื่อโรมัน (ตาม passport/บัตร) สำหรับส่งให้โรงแรมเช็คอิน** | Booking form: ฟิลด์ชื่อโรมันบังคับ, ชื่อไทย optional |
| C-LOC-06 | **เบอร์โทร** | +66 format, มือถือ 10 หลักขึ้นต้น 06/08/09 — validate และ normalize เป็น E.164 | Phone input component |
| C-LOC-07 | **ปฏิทินฤดูกาลไทย** | สงกรานต์, ปีใหม่, ตรุษจีน, วันหยุดยาว (ชดเชย), high season (พ.ย.–ก.พ.), green season (พ.ค.–ต.ค.) — เป็น **input ชั้นหนึ่งของ Markup season rules** | ตาราง seasons ที่แอดมินแก้ได้ + วันหยุดราชการรายปี |
| C-LOC-08 | **ภาษา UI (V2)** | Phased ตาม D-14: ไทย/อังกฤษ (MVP) → +จีนตัวย่อ (V1) → +ญี่ปุ่น/เกาหลี (V2) — locale เป็น config | i18n 3 ชั้น (ADR-06 V2) |
| C-LOC-09 | **(V2) ข้อมูลเท่าเทียมทุกภาษา** | ข้อมูลที่กระทบการตัดสินใจซื้อ (ราคา all-in, เงื่อนไขยกเลิก, ค่าธรรมเนียม, ข้อจำกัด) ต้อง**ครบถ้วนเท่ากันทุกภาษาที่เปิดขาย** — ห้ามมีกรณีภาษาหนึ่งเห็นเงื่อนไขแต่อีกภาษาไม่เห็น (มุมโฆษณา/สคบ. + หลัก fairness) — โครงสร้าง ADR-06 ชั้น 2 ทำให้ข้อนี้เป็นจริงโดยอัตโนมัติสำหรับ structured content; prose ที่ยังแปลไม่เสร็จต้อง fallback ไป en/th ไม่ใช่หายไป | Fallback chain (ADR-06 V2) + `TranslatedBadge` (UX-PR-08) |

## 7. LINE Ecosystem (C-LINE)

คนไทยเช็ค LINE ไม่เช็ค email — LINE เป็น first-class delivery channel ไม่ใช่ nice-to-have

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-LINE-01 | **LINE Official Account** (ขอ verified badge) เป็นช่องทางซัพพอร์ตหลัก — ต้องมีชื่อแบรนด์ก่อน (OQ-04) | ลิงก์ LINE OA ทุกหน้า + ใน voucher | MVP |
| C-LINE-02 | **LINE Login** (OAuth 2.0) เป็น social login อันดับหนึ่ง | Auth (ADR-09) | MVP |
| C-LINE-03 | **Messaging API**: ส่ง voucher/แจ้งเตือนเป็น Flex Message — มี cost ต่อข้อความเกิน free tier ต้องคุมต้นทุน | Notification service: LINE-first ถ้า user ผูกบัญชี, fallback email/SMS | V1 (MVP: email/SMS ก่อนได้) |
| C-LINE-04 | **SMS sender name** ต้องจดทะเบียนผ่าน aggregator ตามเกณฑ์ กสทช. | เลือกผู้ให้บริการ SMS + sender name = ชื่อแบรนด์ | MVP |

## 8. คุ้มครองผู้บริโภค — สคบ./OCPB (C-CP)

| ID | Requirement | ผลต่อระบบ | Phase |
|----|-------------|-----------|-------|
| C-CP-01 | **โฆษณาราคาต้องครบถ้วน** ไม่ทำให้เข้าใจผิด — ราคาที่โชว์ตั้งแต่หน้าผลค้นหาต้องเป็นราคาที่จ่ายจริง (สอดคล้อง pain P-01/P-02 พอดี — กฎหมายบังคับในสิ่งที่เราตั้งใจทำอยู่แล้ว) | All-in pricing ตั้งแต่ search results | MVP |
| C-CP-02 | **สิทธิเลิกสัญญา/คืนเงินตามกฎตลาดแบบตรง**: cooling-off 7 วัน + คืนเงินภายในกำหนด — บริการที่ระบุวันใช้บริการ (ห้องพัก/ทัวร์มีวันที่แน่นอน) มีข้อยกเว้นหรือไม่ `[ที่ปรึกษา]` | Cancellation policy engine ต้องแยก: สิทธิตามกฎหมาย vs นโยบาย rate plan | ก่อน launch |
| C-CP-03 | **ราคาเปรียบเทียบ (strikethrough) ต้องจริง** — ห้ามตั้งราคาปลอมแล้วขีดฆ่า | Promotion engine เก็บหลักฐานราคาเดิม (price history) | V1 |
| C-CP-04 | **รีวิวต้องไม่ปลอม/ไม่จ้าง** — สอดคล้องนโยบาย verified-booking-only ของเรา | Review system ผูกกับ booking ที่ completed เท่านั้น | V1 |
| C-CP-05 | **Disclosure ของ creator:** การโพสต์เชิงโฆษณา/มีผลตอบแทนต้องเปิดเผยตามแนวทาง สคบ. (เช่น #ad/#สปอนเซอร์) — หน้าที่อยู่ที่ตัว Affiliate แต่ **ToS ของโปรแกรมต้องบังคับเป็นลายลักษณ์อักษร** + ระงับบัญชีหากฝ่าฝืนซ้ำ `[ที่ปรึกษา]` ร่าง ToS | F-AFF-01 (ToS ตอนสมัคร) + F-ADM-12 (ระงับ) | V1 |
| C-CP-06 | **Single-tier เท่านั้น** — โครงสร้างค่าตอบแทนหลายชั้น (ได้ส่วนแบ่งจากการชวน affiliate ต่อ) เสี่ยงเข้าข่ายธุรกิจขายตรงตาม พ.ร.บ. ขายตรงฯ ที่ต้องขออนุญาต — ระบบต้อง**ไม่มีกลไก referral ระหว่าง affiliate โดยสิ้นเชิง** `[ที่ปรึกษา]` ยืนยันขอบเขต (OQ-09) | BR-AFF-05 + D-10 — บังคับเชิงสถาปัตยกรรม (ไม่มีตาราง/ฟิลด์รองรับ multi-tier) | V1 |

## 9. Watch Items (C-WATCH)

| ID | เรื่อง | สถานะ | การเตรียมตัว |
|----|--------|--------|----------------|
| C-WATCH-01 | ค่าเหยียบแผ่นดินนักท่องเที่ยวต่างชาติ (300 บาท) | เลื่อนมาตลอด ยังไม่บังคับ | ถ้ามา: เก็บผ่านสายการบินเป็นหลัก ไม่กระทบ OTA โดยตรง แต่ต้องสื่อสารใน FAQ |
| C-WATCH-02 | อัตรา VAT (7% เป็นอัตราลดชั่วคราวที่ต่ออายุรายปี) | ติดตามพระราชกฤษฎีกา | VAT rate เป็น config + มีผลตามวันที่ (effective-dated) |
| C-WATCH-03 | มาตรฐาน e-Tax Invoice ปรับเวอร์ชัน | ติดตาม ETDA | ใช้ service provider แทนทำเอง — provider ปรับให้ |
| C-WATCH-04 | กฎ Platform Economy / พ.ร.ฎ. แพลตฟอร์มดิจิทัล (ETDA) — แพลตฟอร์มตัวกลางต้องจดแจ้ง | มีผลแล้วสำหรับแพลตฟอร์มเข้าเกณฑ์ `[ที่ปรึกษา]` | ประเมินว่าเราเข้านิยาม "บริการแพลตฟอร์มดิจิทัล" ที่ต้องจดแจ้งหรือไม่ |

---

## 10. Compliance Traceability

> ทุกแถวต้องมีปลายทางเป็น feature/ADR หรือ "accepted gap + owner" — อัปเดตล่าสุด: consistency pass 2026-06-11

| Compliance ID | ปลายทาง (Feature/ADR/Doc) | สถานะ |
|---------------|---------------------------|--------|
| C-LIC-01, C-LIC-02 | PRD §13 (compliance gate บน critical path) + OQ-06 | ✅ mapped — รอ legal |
| C-LIC-03 | F-CORE-08 (voucher) + `TrustStrip` (UX §9) | ✅ mapped |
| C-LIC-04 | PRD §13 V2 (Packages) — gap ยอมรับจนกว่าจะทำ packages, owner: legal | ✅ logged gap |
| C-LIC-05 | F-ADM-07 (`operatorLicenseNo`) + doc 04 Part C | ✅ mapped |
| C-REG-01..04 | PRD §13 compliance gate + `TrustStrip` (DBD badge) + OQ-04 | ✅ mapped |
| C-PDPA-01..03 | F-CORE-15 (`ConsentBanner`, consent_logs) | ✅ mapped |
| C-PDPA-04 | F-ADM-11 (V1) — MVP รับทาง email, owner: ops | ✅ mapped |
| C-PDPA-05 | doc 04 B2 (DPA ใน negotiation checklist) | ✅ mapped |
| C-PDPA-06 | ADR-12 (region Bangkok) | ✅ mapped |
| C-PDPA-07, C-PDPA-08 | ARCHITECTURE §15 (data map) + V1 retention job — owner: legal | ✅ mapped |
| C-PAY-01..02 | ADR-04 (PSP interface, hosted fields SAQ-A) + F-CORE-07 | ✅ mapped |
| C-PAY-03 | ADR-03 (PromptPay saga) + BR-CXL-03 + OQ-07 | ✅ mapped |
| C-PAY-04 | F-CORE-07 (V1 installment eligibility) | ✅ mapped |
| C-PAY-05 | ADR-06 + F-CORE-13 | ✅ mapped |
| C-PAY-06..07 | ARCHITECTURE §11 (webhook pipeline + recon job) | ✅ mapped |
| C-TAX-01 | F-CORE-04 (VAT-inclusive `PriceTag`) + config effective-dated | ✅ mapped |
| C-TAX-02 | BR-MKP-07 + `quotes.vat_mode` + OQ-05 — **blocker ก่อนโค้ด pricing** | ✅ mapped — รอ accountant |
| C-TAX-03 | F-CORE-12 + `tax_invoice_profiles` | ✅ mapped |
| C-TAX-04..05 | V1 settlement report — gap ยอมรับใน MVP, owner: accountant | ✅ logged gap |
| C-LOC-01..03 | ADR-06 + formatter กลางใน `packages/ui` | ✅ mapped |
| C-LOC-04 | F-CORE-12 (address form) | ✅ mapped |
| C-LOC-05 | F-HTL-06 / doc 04 A2 (`guests` ชื่อโรมัน) | ✅ mapped |
| C-LOC-06 | `GuestForm` (UX §9) | ✅ mapped |
| C-LOC-07 | BR-MKP-05 (season calendar) + F-ADM-01 | ✅ mapped |
| C-LOC-08 | ADR-06 + F-CORE-13 | ✅ mapped |
| C-LINE-01 | F-CORE-11 + `LineCTA` + OQ-04 (ต้องมีชื่อก่อน) | ✅ mapped |
| C-LINE-02 | F-CORE-10 / ADR-09 (LINE Login) | ✅ mapped |
| C-LINE-03 | F-CORE-08/11 (V1 LINE-first voucher) | ✅ mapped |
| C-LINE-04 | F-CORE-11 (SMS) — ทำตอนเลือกผู้ให้บริการ SMS | ✅ mapped |
| C-CP-01 | F-CORE-04 + UX-PR-01 | ✅ mapped |
| C-CP-02 | BR-CXL + `[ที่ปรึกษา]` — owner: legal ก่อน launch | ✅ mapped — รอ legal |
| C-CP-03 | BR-CPN + price history (V1) — gap ยอมรับใน MVP (ยังไม่มี strikethrough pricing เลย) | ✅ logged gap |
| C-CP-04 | F-CORE-14 (verified-only reviews) | ✅ mapped |
| C-TAX-06 | F-AFF-01 (เก็บเลขภาษี) + F-AFF-05 (หัก ณ ที่จ่าย + 50 ทวิ) + OQ-09 — BR-CHN-03 ใช้หลักเดียวกันกับ Channel Partner (นิติบุคคล) | ✅ mapped — รอ accountant |
| C-CP-05 | F-AFF-01 (ToS) + F-ADM-12 (enforcement) — รอร่าง ToS | ✅ mapped — รอ legal |
| C-CP-06 | BR-AFF-05 + D-10 (ไม่มีกลไก multi-tier ในระบบ) + OQ-09 | ✅ mapped — รอ legal |
| C-PDPA-09 | สัญญา channel template (BR-CHN) + privacy notice update — ก่อนเปิด F-CHN | ✅ mapped — รอ legal (V1) |
| C-PAY-08 | F-CORE-07 V2 (method ตาม corridor) + OQ-12 | ✅ mapped — รอเช็ค PSP |
| C-LOC-09 | ADR-06 V2 fallback chain + UX-PR-08 | ✅ mapped |

**แหล่งอ้างอิงหลัก:**
- [กรมการท่องเที่ยว — ประเภทธุรกิจนำเที่ยวและเงินหลักประกัน](https://www.dot.go.th/news/inform/detail/7219)
- [Biz Portal — ขอใบอนุญาตธุรกิจนำเที่ยว](https://portal.info.go.th/starting-a-tourism-business-with-bizportal/)
- พ.ร.บ. ธุรกิจนำเที่ยวและมัคคุเทศก์ พ.ศ. 2551, พ.ร.บ. คุ้มครองข้อมูลส่วนบุคคล พ.ศ. 2562, พ.ร.บ. ขายตรงและตลาดแบบตรง พ.ศ. 2545
