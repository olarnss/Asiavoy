---
version: 2.0.0
status: Draft
last_updated: 2026-06-12
depends_on: []
---

# Asiavoy — เอกสารโปรเจกต์ (Phase 0, V2)

> **Asiavoy** — แพลตฟอร์ม OTA จากไทยที่ออกแบบเพื่อเติบโตสู่ระดับเอเชีย ครอบคลุม **โรงแรม + ทัวร์/กิจกรรม** รองรับ**หลายภาษาของนักท่องเที่ยว** (ไทย/อังกฤษ → จีน → ญี่ปุ่น/เกาหลี แบบ phased ตาม D-14) ด้วยโมเดลรายได้ **Net Rate + Markup** — จุดยืนของแบรนด์คือ **"OTA ที่ไม่มีลูกเล่นหลอกลวง"**: ราคาที่เห็น = ราคาที่จ่าย, ไม่มี fake urgency, คืนเงินไว, ซัพพอร์ตเป็นภาษาของลูกค้า
>
> **โมเดล V2** — ฝั่ง supply: **โรงแรม/operator สัญญาตรง** (fast-track onboarding + Extranet-lite) + supplier รายใดก็ได้ผ่าน adapter มาตรฐานกลาง · ฝั่ง demand: B2C ของเราเอง + **Channel Partner (B2B2C)** เชื่อมกับ platform ที่มีฐานลูกค้าใช้งานอยู่แล้ว (แอปธนาคาร, สายการบิน, loyalty program) ผ่าน Channel API

**สถานะปัจจุบัน:** Phase 0 — Documentation V2 | ชื่อแพลตฟอร์ม: **Asiavoy** (ล็อกแล้ว — D-08) | Xcaliber ถูกตัดออกจาก scope แล้ว (D-12) — ไฟล์ `Xcaliber_2026.pdf` เก็บเป็นข้อมูลอ้างอิงประวัติศาสตร์เท่านั้น

**V2 Changelog (2026-06-12):** ชื่อ Asiavoy · ตัด Xcaliber ทุก scope · เพิ่ม Channel Partner B2B2C (PRD §16, ADR-16) · ภาษา phased multi-language (D-14) · supply หลัก = โรงแรมตรง + Extranet-lite เลื่อนขึ้น V1 · Bilingual Voucher + Communication Card · payment ตาม corridor (Alipay+/UnionPay เริ่ม V1) — ที่มา: `docs/brainstorms/2026-06-12-asiavoy-v2-feature-ideas.md`

---

## 1. ผู้อ่านเอกสารชุดนี้

เอกสารชุดนี้เขียนสำหรับ **ทีม Dev และ AI coding agents** เป็นหลัก — ทุก requirement มี ID, ทุก diagram เป็น Mermaid (parse ได้), ศัพท์ทุกคำยึดตาม [Glossary](#4-glossary-อภิธานศัพท์) ห้ามใช้คำพ้อง

**ลำดับการอ่านที่แนะนำ (สำหรับ AI agent ที่จะ implement):**

1. `README.md` (ไฟล์นี้) — เข้าใจภาพรวม + glossary + การตัดสินใจที่ล็อกแล้ว
2. `docs/01-PRD.md` — WHAT: ฟีเจอร์ทั้งหมดพร้อม acceptance criteria
3. `docs/02-UX-STRATEGY.md` — HOW IT FEELS: หลักการออกแบบ + user flows + error states
4. `docs/03-ARCHITECTURE.md` — HOW: สถาปัตยกรรม + 16 ADRs
5. `docs/04-SUPPLIER-INTEGRATION.md` — adapter contract (interface สำคัญที่สุดในระบบ)
6. `docs/05-THAI-MARKET-COMPLIANCE.md` — ข้อบังคับ/กฎหมายไทยที่เป็น requirement

---

## 2. Document Map

| คำถาม | ไปอ่านที่ |
|--------|-----------|
| ภาพรวมทั้งโครงการ + แผน + งบประมาณ (สำหรับผู้บริหาร) | `PROPOSAL.md` (มีฉบับ Word: `Proposal-Asiavoy-V2.docx`) |
| ระบบนี้ทำอะไร มีฟีเจอร์อะไรบ้าง | `01-PRD.md` §5–§10 |
| ทำไมเราต่างจาก Trip.com/Agoda | `01-PRD.md` §3 + `02-UX-STRATEGY.md` §2 |
| Markup คิดยังไง ใครตั้งค่าได้ | `01-PRD.md` §7 (BR-MKP-xxx) |
| จ่ายเงินด้วยอะไรได้บ้าง flow เป็นยังไง | `01-PRD.md` §8 + `03-ARCHITECTURE.md` ADR-03/ADR-04 |
| ถ้า supplier ล่มกลางทางจะเกิดอะไรขึ้น | `03-ARCHITECTURE.md` ADR-03 (saga) + `02-UX-STRATEGY.md` §3.5 (error states) |
| หน้าจอไหนต้องมีบ้าง วาง layout ยังไง | `02-UX-STRATEGY.md` §5 |
| Backend ใช้ภาษา/framework อะไร เพราะอะไร | `03-ARCHITECTURE.md` ADR-10 |
| Database schema เป็นยังไง | `03-ARCHITECTURE.md` §7 (ERD) |
| จะต่อ API กับ supplier ใหม่ต้องทำอะไร | `04-SUPPLIER-INTEGRATION.md` Part A |
| จะรับโรงแรมเข้าระบบตรง (fast-track/Extranet-lite) ยังไง | `04-SUPPLIER-INTEGRATION.md` Part B |
| Channel Partner (B2B2C) เชื่อมยังไง แบ่งรายได้ยังไง | `01-PRD.md` §16 + `03-ARCHITECTURE.md` ADR-16 |
| รองรับภาษาอะไรบ้าง เพิ่มภาษาใหม่ทำยังไง | `01-PRD.md` F-CORE-13 + `03-ARCHITECTURE.md` ADR-06 (V2) |
| Affiliate สมัคร/ติดตาม/จ่ายเงินยังไง | `01-PRD.md` §15 + `03-ARCHITECTURE.md` ADR-15 |
| ไอเดีย V2 มาจากไหน เลือก/ไม่เลือกอะไร | `docs/brainstorms/2026-06-12-asiavoy-v2-feature-ideas.md` |
| ทัวร์เอา inventory มาจากไหน | `04-SUPPLIER-INTEGRATION.md` Part C |
| ต้องขอใบอนุญาต/จดทะเบียนอะไรบ้าง | `05-THAI-MARKET-COMPLIANCE.md` §1–§2 |
| PDPA/ภาษี/e-Tax ต้องทำอะไร | `05-THAI-MARKET-COMPLIANCE.md` §3, §5 |
| วันที่ พ.ศ./ที่อยู่ไทย จัดการยังไง | `05-THAI-MARKET-COMPLIANCE.md` §6 |

**สถานะเอกสาร:**

| ไฟล์ | Version | Status |
|------|---------|--------|
| `PROPOSAL.md` (+ ฉบับ Word) | 2.0.0 | For Executive Review |
| `README.md` | 2.0.0 | Draft — รอ review เจ้าของโปรเจกต์ |
| `docs/01-PRD.md` | 2.0.0 | Draft — ปรับ positioning V2 แล้ว |
| `docs/02-UX-STRATEGY.md` | 2.0.0 | Draft — ปรับ positioning V2 แล้ว |
| `docs/03-ARCHITECTURE.md` | 2.0.0 | Draft — ปรับ positioning V2 แล้ว |
| `docs/04-SUPPLIER-INTEGRATION.md` | 2.0.0 | Draft — ปรับ positioning V2 แล้ว |
| `docs/05-THAI-MARKET-COMPLIANCE.md` | 2.0.0 | Draft — ปรับ positioning V2 แล้ว (รายการ `[ที่ปรึกษา]` รอ legal/accountant) |

> Consistency pass V1 2026-06-11: glossary lint ✅ · ทุก F-xxx มี module เจ้าของ · ทุก booking state มีหน้าจอรองรับ · compliance map ครบ · adversarial scenarios ครบ — V2 pass ดูท้ายตาราง changelog ด้านบน

---

## 3. ชื่อแพลตฟอร์ม: Asiavoy ✅

> **สถานะ: เลือกแล้ว (2026-06-12)** — **Asiavoy** (Asia + voyage) ใช้ในเอกสาร/โค้ด/แบรนด์ทั้งหมดตั้งแต่ V2 เป็นต้นไป

**เหตุผลที่ชื่อนี้ตอบโจทย์ positioning V2:** สื่อความเป็น OTA ระดับเอเชียตรงตัว (ไม่ผูกกับไทยอย่างเดียว — โตข้ามตลาดได้โดยไม่ต้อง rebrand) · ออกเสียงได้ใกล้เคียงกันทุกภาษาหลักของนักท่องเที่ยว (a-sia-voy) · สะกดจากการได้ยินได้ (radio test ผ่าน) · ความหมายกลาง ไม่มีนัยลบในภาษาหลัก · ไม่ชนกับ OTA เดิมในตลาด

**Checklist จดทะเบียน (ยังต้องทำ — ดู OQ-04):**
- [ ] จด domain: `asiavoy.com` (หลัก), `.co.th`, `.asia`
- [ ] เช็ค/จดชื่อนิติบุคคลที่ DBD
- [ ] จดเครื่องหมายการค้า (จำพวก 39 ท่องเที่ยว, 43 ที่พัก) — ไทยก่อน แล้วพิจารณา Madrid Protocol สำหรับตลาดเอเชียเมื่อขยาย
- [ ] จอง social handle: Facebook, Instagram, TikTok, LINE OA, WeChat OA (ตลาดจีน — V1)
- [ ] เช็คความหมายแฝงเพิ่มเติมในภาษา จีน/ญี่ปุ่น/เกาหลี ก่อนทำตลาด corridor นั้น

<details><summary>ประวัติ: ชื่อ candidates เดิม 8 ชื่อ (V1 — เก็บไว้อ้างอิง)</summary>

PaiNai (ไปไหน) · JongLoei (จองเลย) · TiewDee (เที่ยวดี) · SukTrip (สุขทริป) · Ploen (เพลิน) · PaiDuay (ไปด้วย) · JaiDee (ใจดี) · TamJai (ตามใจ) — ทั้งหมดเน้นตลาดไทยเป็นหลัก จึงไม่ตอบโจทย์ positioning ระดับเอเชียของ V2

</details>

---

## 4. Glossary (อภิธานศัพท์)

> **กฎเหล็ก:** เอกสารทุกฉบับและโค้ดในอนาคต ใช้คำตามตารางนี้เท่านั้น — คำใน "ห้ามใช้" ถือว่า fail glossary lint

| Term (canonical) | ความหมาย | ห้ามใช้ |
|------------------|-----------|---------|
| **Supplier** | แหล่ง inventory ฝั่งขาเข้า (โรงแรม/tour operator สัญญาตรง หรือ supplier ภายนอกผ่าน adapter) | vendor, provider, partner¹ |
| **Booking** | รายการจองของลูกค้า 1 รายการ (อาจมีหลาย Booking Item) | reservation, order |
| **Booking Item** | สินค้า 1 ชิ้นใน Booking (ห้องพัก 1 ประเภท หรือทัวร์ 1 รอบ) | line item |
| **Net Rate** | ราคาต้นทุนที่ Supplier ให้เรา | cost price, wholesale price |
| **Markup** | ส่วนบวกกำไรบน Net Rate (ตั้งตาม rule ได้) | commission², margin |
| **Sell Price** | ราคาขายลูกค้า = Net Rate + Markup (รวม VAT แล้วเสมอเมื่อแสดงผล) | retail price |
| **Price Floor** | ราคาขายขั้นต่ำ ≥ ราคาขาย direct ของ Supplier (ข้อจำกัด rate parity) | — |
| **Rate Plan** | แผนราคา 1 แบบของห้อง/ทัวร์ (เงื่อนไขยกเลิก, อาหารเช้า, การชำระเงิน ต่างกัน) | rate type |
| **Allotment** | โควต้าห้อง/ที่นั่งที่เราถือไว้ขายเอง (contracted block) | quota, inventory block |
| **Free-sale** | โหมดขายตาม availability จริงของ Supplier โดยไม่มีโควต้าจอง | on-demand |
| **Stop-sell** | คำสั่งหยุดขายชั่วคราวจาก Supplier หรือแอดมิน | blackout |
| **Quote** | ผลการ revalidate ราคา+ห้องว่างแบบ live ก่อนชำระเงิน มีอายุจำกัด | price check |
| **Revalidation** | การเช็คราคา/ห้องว่างสดกับ Supplier ก่อนเข้าสู่การชำระเงิน | re-check |
| **Hold** | การล็อก inventory ชั่วคราวก่อนชำระเงิน (Supplier บางเจ้าไม่รองรับ) | lock, block |
| **Confirm** | การยืนยันการจองกับ Supplier (ขั้นตอนที่เงินกับ inventory ผูกกัน) | book³ |
| **Instant Confirm** | Supplier ยืนยันการจองได้ทันทีแบบ synchronous | — |
| **On-request** | การจองที่ Supplier ต้องใช้เวลายืนยัน (ไม่ instant) | request basis |
| **Voucher** | เอกสารยืนยันการจองที่ส่งให้ลูกค้า (มีเลขยืนยันของ Supplier) | confirmation slip, ticket |
| **Saga / Compensation** | กลไกชดเชยเมื่อขั้นตอนหลังชำระเงินล้มเหลว (เช่น auto-refund เมื่อ confirm ไม่สำเร็จ) | rollback |
| **Idempotency Key** | คีย์กันคำสั่งซ้ำ (จ่ายซ้ำ/จองซ้ำ) ใช้ทั้งฝั่ง PSP และ Supplier | — |
| **PSP** | Payment Service Provider (เช่น Opn, 2C2P, K-Payment, Stripe) | gateway⁴ |
| **Tokenization** | การแทนข้อมูลบัตรด้วย token — เราไม่แตะ/ไม่เก็บ PAN เอง (PCI SAQ-A) | — |
| **Capture / Authorize** | Authorize = กันวงเงิน, Capture = ตัดเงินจริง (บัตรแยกสองจังหวะได้ PromptPay ไม่ได้) | — |
| **Pax Tier** | ระดับราคาผู้โดยสารของทัวร์: ผู้ใหญ่/เด็ก/ทารก | age band |
| **Session** | รอบของทัวร์ (วันที่ + เวลาเริ่ม + ความจุ) | slot, departure |
| **Cutoff Time** | เวลาปิดรับจองล่วงหน้าของ Session | — |
| **Extranet** | ระบบหลังบ้านเต็มรูปแบบให้ Supplier สัญญาตรงจัดการ inventory เอง (V2) | — |
| **Extranet-lite** | Extranet ฉบับเริ่มต้น (V1): โรงแรม/operator แก้ราคา-ห้องว่าง-ปิดขายเองได้ แต่การตั้งค่าซับซ้อนยังทำผ่านทีมเรา | self-service portal |
| **Channel Partner** | Platform ภายนอกที่มีฐานลูกค้าใช้งานอยู่แล้ว (แอปธนาคาร, สายการบิน, loyalty program) ที่ขาย inventory ของ Asiavoy ผ่าน Channel API — อยู่ฝั่ง demand | distribution partner, reseller |
| **Channel API** | REST API ชุดเดียวกับ frontend ของเรา ที่เปิดให้ Channel Partner ใช้ (partner key + scoped rate limit + webhook) | partner API⁹ |
| **Corridor** | "ระเบียงนักท่องเที่ยว" = ตลาดต้นทางหนึ่งๆ ที่เปิดเป็นชุดครบ: ภาษา + วิธีจ่ายเงิน + คอนเทนต์ + ซัพพอร์ต (เช่น corridor จีน = zh-CN + Alipay+/UnionPay) | market segment |
| **Communication Card** | การ์ด 2 ภาษา (ภาษาผู้ใช้ + ไทย) สำหรับยื่นให้พนักงานโรงแรม/ไกด์ดู — เปิดจาก Voucher ได้แบบ offline | — |
| **Guest Checkout** | การจองโดยไม่ต้องสมัครสมาชิก (claim เข้าบัญชีทีหลังได้) | — |
| **Capability Flag** | ธงบอกความสามารถของ Supplier adapter (supportsHold, instantConfirm, ...) | feature flag⁵ |
| **Canonical Model** | โครงสร้างข้อมูลกลางของเรา ที่ adapter ทุกตัวต้องแปลงเข้า | unified model |
| **Look-to-book** | อัตราส่วนผู้เข้าชมต่อผู้จองสำเร็จ | conversion⁶ |
| **GMV** | Gross Merchandise Value — มูลค่ารวมการจองก่อนหักต้นทุน | revenue⁷ |
| **Take Rate** | Markup เฉลี่ยเป็น % ของ GMV | — |
| **e-Tax Invoice** | ใบกำกับภาษีอิเล็กทรอนิกส์ตามมาตรฐานกรมสรรพากร/ETDA | — |
| **DSR** | Data Subject Rights ตาม PDPA (ขอดู/ลบ/แก้ข้อมูล) | — |
| **Affiliate** | พาร์ทเนอร์ผู้แนะนำ (creator/บล็อกเกอร์/เจ้าของเพจ/เว็บไซต์) ที่พาลูกค้ามาผ่านลิงก์ติดตามและรับส่วนแบ่งจาก Markup | partner¹, agent, influencer⁸ |
| **Affiliate Commission** | ค่าตอบแทน Affiliate = % ของ **Markup ที่เกิดจริง** (ไม่ใช่ % ของ GMV) — เขียนเต็มสองคำเสมอ | ค่าคอม, commission เดี่ยวๆ² |
| **Attribution** | การระบุว่า booking มาจาก Affiliate ไหน — last-click ภายใน 30 วัน (BR-AFF-02) | tracking |
| **Clawback** | การเรียกคืน/หักล้าง Affiliate Commission เมื่อ booking ถูกยกเลิกหรือคืนเงิน | — |
| **Payout** | การจ่าย Affiliate Commission สะสมตามรอบ (รายเดือน หักภาษี ณ ที่จ่าย) | withdrawal |

¹ "Partner" สงวนไว้ใช้กับความสัมพันธ์ทางธุรกิจทั่วไปเท่านั้น ในเชิงระบบ/ข้อมูลให้ใช้ Supplier
² "Commission" เดี่ยวๆ ใช้ได้เฉพาะเมื่อพูดถึงโมเดลค่าคอมมิชชันของ OTA อื่นจริงๆ ห้ามใช้แทน Markup ของเรา — ค่าตอบแทน Affiliate ให้เขียนเต็มว่า "Affiliate Commission" เสมอ
³ ในโค้ด/เอกสาร ใช้ confirm สำหรับการยืนยันกับ Supplier และ booking สำหรับ entity การจองของลูกค้า
⁴ เขียนเต็มว่า Payment Gateway ได้เฉพาะใน UI ที่ลูกค้าเห็น — ในเอกสารเทคนิคใช้ PSP
⁵ Feature flag = toggle ฟีเจอร์ของระบบเรา, Capability flag = ความสามารถของ Supplier — คนละเรื่อง
⁶ Conversion ใช้กับ checkout funnel ได้ แต่ metric ระดับธุรกิจใช้ Look-to-book
⁷ Revenue ของเราคือ Markup รวม ไม่ใช่ GMV — ระวังสับสนในรายงาน
⁸ "Influencer" ใช้ได้ในบริบทการตลาด/กฎหมายโฆษณา แต่ entity ในระบบเรียก Affiliate เท่านั้น
⁹ Channel Partner = องค์กร (B2B2C, มีสัญญา, ขายผ่าน API) · Affiliate = บุคคล/เพจ (ลิงก์แนะนำ) — เงินไหลคนละราง แต่ใช้ ledger โครงสร้างเดียวกัน (ADR-15/16)

---

## 5. Decision Log (การตัดสินใจที่ล็อกแล้ว)

> AI agents: **ห้าม re-litigate การตัดสินใจในตารางนี้** — ถ้าพบเหตุผลใหม่ที่ขัดแย้ง ให้บันทึกเป็น open question แทน

| ID | การตัดสินใจ | เหตุผลย่อ | วันที่ |
|----|-------------|-----------|--------|
| D-01 | Phase 0 ส่งมอบเอกสารเท่านั้น ยังไม่เขียนโค้ด | ล็อก scope/สถาปัตยกรรมก่อนลงทุนโค้ด | 2026-06-11 |
| D-02 | Scope = โรงแรม + ทัวร์/กิจกรรม ทั้งคู่ตั้งแต่ phase แรก | ตลาดเป้าหมายต้องการทั้งคู่ (data model รองรับตั้งแต่แรก ถูกกว่า retrofit) | 2026-06-11 |
| D-03 | Frontend / Backend แยกกันชัดเจน | รองรับ mobile app ในอนาคต + ทีมแยกงานได้ | 2026-06-11 |
| D-04 | Backend tech ตัดสินจาก trade-off analysis ใน ARCHITECTURE (แนะนำ NestJS) | การตัดสินใจระยะยาว ต้องมีเหตุผลบันทึกไว้ | 2026-06-11 |
| D-05 | เอกสารภาษาไทย + ศัพท์เทคนิคอังกฤษ | ทีมไทยอ่านเร็ว + ศัพท์เทคตรงกับโค้ด | 2026-06-11 |
| D-06 | ผู้อ่านหลัก = ทีม Dev / AI coding agents | กำหนดระดับความละเอียด (ID ทุก requirement, Mermaid ทุก diagram) | 2026-06-11 |
| D-07 | Multi-supplier adapter บังคับตั้งแต่วันแรก ห้าม couple กับ supplier รายใดรายหนึ่ง | สถาปัตยกรรมต้องรอดทุกสถานการณ์ดีล — พิสูจน์คุณค่าแล้วตอนตัด Xcaliber ออกโดยไม่กระทบ design (D-12) | 2026-06-11 |
| D-08 | ~~ยังไม่ล็อกชื่อ~~ → **ล็อกแล้ว: Asiavoy** | สื่อ Asia-level ตรงตัว, ออกเสียงได้ทุกภาษาหลัก, ไม่ต้อง rebrand เมื่อขยายตลาด | 2026-06-12 |
| D-09 | โมเดลรายได้ = Net Rate + Markup (ไม่ใช่ commission) + รองรับ Allotment | ตามบรีฟ All Hotel Project + ควบคุมราคาขายเองได้ | 2026-06-11 |
| D-10 | Affiliate = โปรแกรม **single-tier** (ชั้นเดียว ห้ามชวนต่อเป็นชั้นๆ) แบบ tracking link · ค่าตอบแทน = % ของ Markup ที่เกิดจริง · **เก็บ attribution ตั้งแต่ MVP, เปิดโปรแกรมเต็มใน V1** | กันเข้าข่ายขายตรงหลายชั้น (C-CP-06) · % ของ markup ปกป้อง margin โดยโครงสร้าง · attribution data ย้อนหลังสร้างไม่ได้จึงต้องเก็บแต่แรก | 2026-06-11 |
| D-11 | **Repositioning V2:** Asiavoy = OTA จากไทยสู่ระดับเอเชีย — ปฏิบัติการ Thailand-first แต่สถาปัตยกรรม/แบรนด์/ข้อมูล Asia-ready ตั้งแต่วันแรก | โตข้ามตลาดได้โดยไม่ rebrand/re-architect · ตลาดไทยเป็น proving ground | 2026-06-12 |
| D-12 | **ตัด Xcaliber ออกจาก scope ทั้งหมด** — supply = โรงแรม/operator สัญญาตรง (fast-track + Extranet-lite) + supplier ใดๆ ผ่าน adapter | กันความสับสนในเอกสาร/ทีม · ดีลไม่มีความคืบหน้าและ brochure ไม่ยืนยันว่ามี API · adapter pattern ทำให้กลับมาต่อภายหลังได้เสมอถ้าดีลฟื้น | 2026-06-12 |
| D-13 | **Demand V2 = B2C ของเราเอง + Channel Partner (B2B2C)** ผ่าน Channel API — channel attribution/รายได้ใช้ ledger โครงสร้างเดียวกับ Affiliate | แก้ CAC เชิงโครงสร้าง: ยืมฐานลูกค้า platform ที่มีอยู่แล้ว · reuse REST contract (ADR-08) + ledger (ADR-15) — effort ต่ำเทียบ impact | 2026-06-12 |
| D-14 | **ภาษาแบบ phased:** MVP = ไทย/อังกฤษ (โครงสร้างรองรับ N ภาษา) → V1 = +จีนตัวย่อ → V2 = +ญี่ปุ่น/เกาหลี · การเงิน settle THB เท่านั้น (สกุลอื่น display-only) ไม่เปลี่ยน | เนื้อหาเป็น structured data → ภาษาเพิ่มที่ต้นทุนเกือบคงที่ (ADR-06 V2) · corridor จีนมูลค่าสูงสุดจึงมาก่อน · settle THB ตัดความซับซ้อน FX/license | 2026-06-12 |

---

## 6. Open Questions Register

| ID | คำถาม | Owner | สถานะ | Blocking อะไร |
|----|--------|-------|--------|----------------|
| OQ-01 | ~~Xcaliber มี distribution API จริงไหม?~~ | — | **ปิด (2026-06-12)** — Xcaliber ถูกตัดออกจาก scope (D-12) | — |
| OQ-02 | แหล่ง supply ทัวร์ MVP — ยืนยัน direct operator contracts ตามข้อเสนอ doc 04 Part C? | เจ้าของโปรเจกต์ | รอตัดสิน | F-TUR-xxx implementation |
| OQ-03 | Backend stack final sign-off (ARCHITECTURE แนะนำ NestJS) | เจ้าของโปรเจกต์ + ทีม dev | รอ approve | เริ่มโค้ด Phase 1 |
| OQ-04 | ~~เลือกชื่อ~~ → **เหลือ:** จด domain asiavoy.com/.co.th + DBD + เครื่องหมายการค้า + social handles | เจ้าของโปรเจกต์ | ชื่อล็อกแล้ว (Asiavoy) — รอจดทะเบียน | LINE OA, PSP merchant account, e-Tax setup |
| OQ-05 | VAT: เราเป็น agent (VAT บน margin) หรือ principal (VAT บนราคาเต็ม)? | นักบัญชี/ที่ปรึกษาภาษี | ยังไม่เริ่ม | Freeze สเปก pricing engine + รายงานภาษี |
| OQ-06 | ใบอนุญาตธุรกิจนำเที่ยว: ประเภทไหน, ระยะเวลาขอ, เงินประกันเท่าไร | ที่ปรึกษากฎหมาย | ยังไม่เริ่ม | Launch ฝั่งทัวร์ (launch blocker) |
| OQ-07 | เลือก PSP เจ้าไหน (แนะนำ Opn/Omise) — ต้องยืนยันว่ารองรับ PromptPay refund ผ่าน API | เจ้าของโปรเจกต์ | ยังไม่เริ่ม | สเปก auto-refund saga |
| OQ-08 | ทีม dev จริงจะเป็นใคร/กี่คน/ถนัดอะไร | เจ้าของโปรเจกต์ | ยังไม่เริ่ม | ยืนยัน ADR-10 (ถ้าทีมถนัด Go ให้ re-score) |
| OQ-09 | Affiliate payout: อัตราหัก ณ ที่จ่าย (บุคคล/นิติบุคคล), ออก 50 ทวิอย่างไร, และ single-tier affiliate อยู่นอกขอบเขต พ.ร.บ. ขายตรงฯ แน่หรือไม่ | นักบัญชี + ที่ปรึกษากฎหมาย | ยังไม่เริ่ม | เปิดโปรแกรม Affiliate (V1) — ไม่ block MVP |
| OQ-10 | Channel Partner นำร่อง 2–3 ราย: ใคร (ธนาคาร/สายการบิน/loyalty)? โมเดลแบ่งรายได้ที่เขายอมรับ? ใครเป็น merchant of record ฝั่งเขา? | เจ้าของโปรเจกต์/BD | ยังไม่เริ่ม | เปิด Channel API (V1) — สเปกเขียนได้เลย แต่ต้องมี LOI ก่อนลงแรง integration จริง |
| OQ-11 | โรงแรมนำร่อง direct contract: เป้า 20 แห่งใน 3 จังหวัด (ภูเก็ต/เชียงใหม่/พัทยา) — ใครทำ BD? เงื่อนไข net rate + เครดิตเทอม? | เจ้าของโปรเจกต์/BD | ยังไม่เริ่ม | Supply โรงแรมของ MVP ทั้งหมด (critical path ใหม่แทน Xcaliber) |
| OQ-12 | PSP ที่เลือก (OQ-07) ให้ Alipay+/UnionPay/JCB ได้ไหม เงื่อนไข/ค่าธรรมเนียมเท่าไร | เจ้าของโปรเจกต์ | ยังไม่เริ่ม | Corridor จีน/ญี่ปุ่น (V1–V2) — ไม่ block MVP |

---

## 7. โครงสร้างโฟลเดอร์

```
C:\Dev\Asiavoy\
├── README.md                          ← ไฟล์นี้
├── PROPOSAL.md                        ← ข้อเสนอผู้บริหาร: แนวคิด+แผน+งบ (ต้นฉบับ)
├── Proposal-Asiavoy-V2.docx           ← ฉบับ Word สำหรับส่งผู้บริหาร (generate จาก PROPOSAL.md)
├── All Hotel Project.docx             ← บรีฟต้นทาง (4 แกนฟีเจอร์ — ประวัติศาสตร์)
├── Xcaliber_2026.pdf                  ← อ้างอิงประวัติศาสตร์เท่านั้น (ตัดจาก scope แล้ว — D-12)
├── scripts\
│   └── md2docx.py                     ← ตัวแปลง Markdown → Word (python scripts/md2docx.py <src.md> <dst.docx>)
└── docs\
    ├── 01-PRD.md
    ├── 02-UX-STRATEGY.md
    ├── 03-ARCHITECTURE.md
    ├── 04-SUPPLIER-INTEGRATION.md
    ├── 05-THAI-MARKET-COMPLIANCE.md
    └── brainstorms\
        └── 2026-06-12-asiavoy-v2-feature-ideas.md   ← ที่มาของ V2 (Top 5 ideas + ที่จงใจไม่เอา)
```
