---
version: 3.1.0
status: Draft
last_updated: 2026-06-13
depends_on: []
---

# Asiavoy — เอกสารโปรเจกต์ (Phase 0, V3.1)

> **Asiavoy** — แพลตฟอร์ม OTA จากไทยที่ออกแบบเพื่อเติบโตสู่ระดับเอเชีย ครอบคลุม **โรงแรม + ทัวร์/กิจกรรม** (V2 ของระบบ: + transfer/ร้านอาหารในบริบททริป) รองรับ**หลายภาษาของนักท่องเที่ยว** (ไทย/อังกฤษ → จีน → ญี่ปุ่น/เกาหลี แบบ phased ตาม D-14) ด้วยโมเดลรายได้ **Net Rate + Markup** — จุดยืนของแบรนด์ V3: **"OTA ที่ไม่มีลูกเล่นหลอกลวง — และตอบแทนของจริง"**: ราคาที่เห็น = ราคาที่จ่าย, ไม่มี fake urgency, คืนเงินไว, ซัพพอร์ตเป็นภาษาของลูกค้า, แต้มที่มูลค่าเป็นบาทจริง, และ **AI ที่ตอบจากข้อมูลจริง จองได้จริง ส่งต่อคนได้เสมอ**
>
> **โมเดล V3** — ฝั่ง supply: **โรงแรม/operator สัญญาตรง** (fast-track + Extranet-lite + AI Listing Assistant) + supplier รายใดก็ได้ผ่าน adapter มาตรฐานกลาง · ฝั่ง demand: B2C ของเราเอง + **Channel Partner (B2B2C)** + **Creator Program** (ลูกค้าทุกคนเป็น Affiliate ได้ 1 คลิก) · ฝั่ง engagement: **Voy AI** (Support Bot → Concierge → Trip Builder) + **Honest Rewards** (Voy Points/Stamps/Tiers) + **Community** (Travel Feed จากนักเดินทางตัวจริง)

**สถานะปัจจุบัน:** Phase 0 — Documentation V3 | ชื่อแพลตฟอร์ม: **Asiavoy** (ล็อกแล้ว — D-08) | Xcaliber ถูกตัดออกจาก scope แล้ว (D-12) — ไฟล์ `Xcaliber_2026.pdf` เก็บเป็นข้อมูลอ้างอิงประวัติศาสตร์เท่านั้น

**V3 Changelog (2026-06-12):** ① **Voy AI family** (D-16): Support Bot ใน MVP → Concierge เต็มใน V1 → Listing Assistant (โรงแรม) + Ops Copilot (แอดมิน) + Content Kit (creator) — killing feature ที่ ground บน structured data + REST contract เดิม ② **Honest Rewards** (D-15 — supersede non-goal เดิมเรื่อง gamification): Voy Points (1 Point = 1 บาท) ใน MVP, Travel Stamps + Member Tiers ใน V1 ③ **Creator Program** (D-20): ลูกค้า→Affiliate 1 คลิก + Commission Tier ตามผลงาน (ยังคง single-tier ตาม D-10) ④ **Community** (D-17): Share Card (V1) → Travel Feed + Like/Comment/Follow (V2) — โพสต์จาก booking ที่เดินทางจริงเท่านั้น ⑤ **Trip Builder** (D-18): Trip Plan โรงแรม+ทัวร์ (V1) → เพิ่ม vertical transfer/ร้านอาหาร (V2) ⑥ **Mobile path** (D-19): PWA เต็มรูป (V1) → React Native app (V2+) ⑦ ยกเครื่อง doc 02 เป็น UX/UI strategy เต็ม: design tokens, performance budget, SEO architecture, AI UX — ที่มา: `docs/brainstorms/2026-06-12-asiavoy-v3-feature-ideas.md`

**V3.1 Changelog (2026-06-13) — จากงานวิจัยคู่แข่ง `Asian_OTA_Competitive_Analysis.docx`:** ⑧ **Asiavoy Guarantee** (D-21, F-GRT, ADR-22): escrow/settle-on-check-in + Check-in Verification + Disruption Compensation Engine — แก้ "วังวนคืนเงินสามเส้า" (RP-1/RP-3/RP-5) ที่รากด้วยการถือเงินจนเช็คอินจริง (คู่แข่งทำไม่ได้เพราะเป็น reseller) ⑨ **Pay Like a Local + แก้ลำดับ Corridor** (D-22, ADR-23): QR ข้ามพรมแดน DuitNow/QRIS/PayNow/UPI + True Price (RP-4) · **มาเลเซีย (#1, 4.5M) + อินเดีย (โตเร็วสุด +17%) ขึ้นมาคู่จีน (ลด 34%)** — supersede ลำดับภาษาใน D-14 ⑩ **Travel SOS** (D-23, F-AI-08): ยกระดับ Human Handoff เป็น crisis tier <60 วินาที + คนมีอำนาจคืนเงิน/จองใหม่ ⑪ backlog: Travel Essentials (eSIM/transit — F-TRP-05), Verified Wellness (vertical margin สูง), Price Confidence (off-peak + price-drop → Points) — ที่มา: `docs/brainstorms/2026-06-13-asiavoy-killing-features-from-competitive-research.md`

---

## 1. ผู้อ่านเอกสารชุดนี้

เอกสารชุดนี้เขียนสำหรับ **ทีม Dev และ AI coding agents** เป็นหลัก — ทุก requirement มี ID, ทุก diagram เป็น Mermaid (parse ได้), ศัพท์ทุกคำยึดตาม [Glossary](#4-glossary-อภิธานศัพท์) ห้ามใช้คำพ้อง

**ลำดับการอ่านที่แนะนำ (สำหรับ AI agent ที่จะ implement):**

1. `README.md` (ไฟล์นี้) — เข้าใจภาพรวม + glossary + การตัดสินใจที่ล็อกแล้ว
2. `docs/01-PRD.md` — WHAT: ฟีเจอร์ทั้งหมดพร้อม acceptance criteria
3. `docs/02-UX-STRATEGY.md` — HOW IT FEELS: หลักการออกแบบ + design system + user flows + error states
4. `docs/03-ARCHITECTURE.md` — HOW: สถาปัตยกรรม + 21 ADRs (รวม AI architecture)
5. `docs/04-SUPPLIER-INTEGRATION.md` — adapter contract (interface สำคัญที่สุดในระบบ)
6. `docs/05-THAI-MARKET-COMPLIANCE.md` — ข้อบังคับ/กฎหมายไทยที่เป็น requirement

---

## 2. Document Map

| คำถาม | ไปอ่านที่ |
|--------|-----------|
| ภาพรวมทั้งโครงการ + แผน + งบประมาณ (สำหรับผู้บริหาร) | `PROPOSAL.md` (มีฉบับ Word: `Proposal-Asiavoy-V3.docx`) |
| ระบบนี้ทำอะไร มีฟีเจอร์อะไรบ้าง | `01-PRD.md` §5–§10, §15–§21 |
| ทำไมเราต่างจาก Trip.com/Agoda | `01-PRD.md` §3 + `02-UX-STRATEGY.md` §2 |
| AI ทำอะไรได้บ้าง มีขอบเขต/กฎอะไร | `01-PRD.md` §18 (F-AI) + `03-ARCHITECTURE.md` §16 + ADR-17 |
| แต้ม/Tier คิดยังไง หมดอายุยังไง | `01-PRD.md` §19 (F-LOY, BR-PTS) + ADR-18 |
| Community/Feed มีกติกาอะไร moderation ยังไง | `01-PRD.md` §20 (F-COM, BR-COM) + ADR-19 + `05` C-UGC |
| Trip Builder จองหลายอย่างพร้อมกันยังไง | `01-PRD.md` §21 (F-TRP) + ADR-21 |
| Markup คิดยังไง ใครตั้งค่าได้ | `01-PRD.md` §8 (BR-MKP-xxx) |
| จ่ายเงินด้วยอะไรได้บ้าง flow เป็นยังไง | `01-PRD.md` §9 + `03-ARCHITECTURE.md` ADR-03/ADR-04/ADR-23 |
| เงินลูกค้าปลอดภัยยังไง / คืนเงินไม่ต้องรอ supplier | `01-PRD.md` §22 (F-GRT) + `03-ARCHITECTURE.md` ADR-22 + `05` C-PAY-10 |
| รองรับตลาด/วิธีจ่ายของมาเลย์/อินเดีย/จีนยังไง | `01-PRD.md` §9 + F-CORE-07 + `03-ARCHITECTURE.md` ADR-23 + D-22 |
| ถ้า supplier ล่มกลางทางจะเกิดอะไรขึ้น | `03-ARCHITECTURE.md` ADR-03 (saga) + `02-UX-STRATEGY.md` §3.5 (error states) |
| หน้าจอไหนต้องมีบ้าง วาง layout ยังไง | `02-UX-STRATEGY.md` §5 |
| Design system / tokens / ฟอนต์ / สี ใช้อะไร | `02-UX-STRATEGY.md` §1.1 (Design System Foundation) |
| ทำเว็บให้เร็ว + SEO ดี มีเป้าอะไรบ้าง | `01-PRD.md` NFR-05/11 + `02-UX-STRATEGY.md` §7–§7.2 |
| จะแปลงเป็น mobile app ยังไง | `03-ARCHITECTURE.md` ADR-20 + `02-UX-STRATEGY.md` §7.3 |
| Backend ใช้ภาษา/framework อะไร เพราะอะไร | `03-ARCHITECTURE.md` ADR-10 |
| Database schema เป็นยังไง | `03-ARCHITECTURE.md` §7 (ERD) |
| จะต่อ API กับ supplier ใหม่ต้องทำอะไร | `04-SUPPLIER-INTEGRATION.md` Part A |
| จะรับโรงแรมเข้าระบบตรง (fast-track/Extranet-lite) ยังไง | `04-SUPPLIER-INTEGRATION.md` Part B |
| Supply รถรับส่ง/ร้านอาหาร (V2) วางท่าไว้ยังไง | `04-SUPPLIER-INTEGRATION.md` Part D |
| Channel Partner (B2B2C) เชื่อมยังไง แบ่งรายได้ยังไง | `01-PRD.md` §16 + `03-ARCHITECTURE.md` ADR-16 |
| รองรับภาษาอะไรบ้าง เพิ่มภาษาใหม่ทำยังไง | `01-PRD.md` F-CORE-13 + `03-ARCHITECTURE.md` ADR-06 (V2) |
| Affiliate/Creator สมัคร/ติดตาม/จ่ายเงิน/เลื่อน tier ยังไง | `01-PRD.md` §15 + `03-ARCHITECTURE.md` ADR-15 |
| ไอเดีย V3 มาจากไหน เลือก/ไม่เลือกอะไร | `docs/brainstorms/2026-06-12-asiavoy-v3-feature-ideas.md` |
| ทัวร์เอา inventory มาจากไหน | `04-SUPPLIER-INTEGRATION.md` Part C |
| ต้องขอใบอนุญาต/จดทะเบียนอะไรบ้าง | `05-THAI-MARKET-COMPLIANCE.md` §1–§2 |
| PDPA/ภาษี/e-Tax ต้องทำอะไร | `05-THAI-MARKET-COMPLIANCE.md` §3, §5 |
| AI/แต้ม/UGC มีข้อกฎหมายอะไร | `05-THAI-MARKET-COMPLIANCE.md` §9–§12 (C-AI, C-LOY, C-UGC, C-TRN) |
| วันที่ พ.ศ./ที่อยู่ไทย จัดการยังไง | `05-THAI-MARKET-COMPLIANCE.md` §6 |

**สถานะเอกสาร:**

| ไฟล์ | Version | Status |
|------|---------|--------|
| `PROPOSAL.md` (+ ฉบับ Word V3) | 3.1.0 | For Executive Review |
| `README.md` | 3.1.0 | Draft — รอ review เจ้าของโปรเจกต์ |
| `docs/01-PRD.md` | 3.1.0 | Draft — เพิ่ม F-AI/F-LOY/F-COM/F-TRP แล้ว |
| `docs/02-UX-STRATEGY.md` | 3.1.0 | Draft — ยกเครื่องเป็น UX/UI strategy เต็ม |
| `docs/03-ARCHITECTURE.md` | 3.1.0 | Draft — เพิ่ม ADR-17..21 + AI architecture |
| `docs/04-SUPPLIER-INTEGRATION.md` | 3.1.0 | Draft — เพิ่ม AI-assisted onboarding + Part D |
| `docs/05-THAI-MARKET-COMPLIANCE.md` | 3.1.0 | Draft — เพิ่ม C-AI/C-LOY/C-UGC/C-TRN (รายการ `[ที่ปรึกษา]` รอ legal/accountant) |

> Consistency pass V1 2026-06-11: glossary lint ✅ · V2 pass 2026-06-12 ✅ · V3 pass 2026-06-12 ✅ · **V3.1 pass 2026-06-13:** F-GRT/F-AI-08 มี module เจ้าของ · D-21/22/23 + ADR-22/23 อ้างถึงกันครบ · corridor D-22 supersede ลำดับ D-14 (settle THB คงเดิม) · compliance C-PAY-10/11 + C-MED-01 map ครบ · adversarial scenarios เพิ่มเป็น 21 ข้อ

---

## 3. ชื่อแพลตฟอร์ม: Asiavoy ✅

> **สถานะ: เลือกแล้ว (2026-06-12)** — **Asiavoy** (Asia + voyage) ใช้ในเอกสาร/โค้ด/แบรนด์ทั้งหมดตั้งแต่ V2 เป็นต้นไป · ชื่อ AI assistant: **Voy** (มาจากแบรนด์ตรงตัว สั้น ออกเสียงได้ทุกภาษา)

**เหตุผลที่ชื่อนี้ตอบโจทย์ positioning:** สื่อความเป็น OTA ระดับเอเชียตรงตัว (ไม่ผูกกับไทยอย่างเดียว — โตข้ามตลาดได้โดยไม่ต้อง rebrand) · ออกเสียงได้ใกล้เคียงกันทุกภาษาหลักของนักท่องเที่ยว (a-sia-voy) · สะกดจากการได้ยินได้ (radio test ผ่าน) · ความหมายกลาง ไม่มีนัยลบในภาษาหลัก · ไม่ชนกับ OTA เดิมในตลาด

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
| **Booking Item** | สินค้า 1 ชิ้นใน Booking (ห้องพัก 1 ประเภท, ทัวร์ 1 รอบ, transfer 1 เที่ยว, โต๊ะ/dining 1 รอบ) | line item |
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
| **Session** | รอบของทัวร์/ร้านอาหาร (วันที่ + เวลาเริ่ม + ความจุ) | slot, departure |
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
| **Affiliate** | พาร์ทเนอร์ผู้แนะนำ (creator/บล็อกเกอร์/เจ้าของเพจ/เว็บไซต์ — รวมสมาชิกที่เปิดใช้ Creator Program) ที่พาลูกค้ามาผ่านลิงก์ติดตามและรับส่วนแบ่งจาก Markup | partner¹, agent, influencer⁸ |
| **Affiliate Commission** | ค่าตอบแทน Affiliate = % ของ **Markup ที่เกิดจริง** (ไม่ใช่ % ของ GMV) — เขียนเต็มสองคำเสมอ | ค่าคอม, commission เดี่ยวๆ² |
| **Attribution** | การระบุว่า booking มาจาก Affiliate ไหน — last-click ภายใน 30 วัน (BR-AFF-02) | tracking |
| **Clawback** | การเรียกคืน/หักล้าง Affiliate Commission หรือ Voy Points เมื่อ booking ถูกยกเลิกหรือคืนเงิน | — |
| **Payout** | การจ่าย Affiliate Commission สะสมตามรอบ (รายเดือน หักภาษี ณ ที่จ่าย) | withdrawal |
| **Creator Program** (V3) | ชื่อการตลาดของโปรแกรม Affiliate ฝั่งสมาชิก — entity ในระบบยังคงเป็น Affiliate ทุกประการ | creator program แบบเป็น entity ใหม่ |
| **Commission Tier** (V3) | ระดับอัตรา Affiliate Commission ตามผลงานของ Affiliate รายนั้นเอง (rolling 90 วัน — BR-TIER) · **ไม่ใช่** โครงสร้างหลายชั้น/การชวนต่อ | level, MLM tier |
| **Voy** (V3) | ชื่อ AI assistant ของแพลตฟอร์ม — ครอบทั้ง Support Bot และ Voy Concierge | bot ลอยๆ, chatbot ลอยๆ¹⁰ |
| **Support Bot** (V3) | Voy ฝั่งซัพพอร์ต: ตอบ FAQ/นโยบาย/สถานะ booking + Human Handoff (MVP) | — |
| **Voy Concierge** (V3) | Voy ฝั่งขาย: ค้นหาด้วยภาษาธรรมชาติ, วางแผนทริป, ช่วยจอง (V1) | AI agent ลอยๆ |
| **Grounding** (V3) | การบังคับให้คำตอบ AI มาจาก structured data / live API ของระบบเท่านั้น — ห้ามตอบจากความจำของโมเดล | — |
| **Human Handoff** (V3) | การส่งต่อบทสนทนาจาก Voy ไปทีมซัพพอร์ตคน พร้อม transcript + context การจองครบ | escalate ลอยๆ |
| **Voy Points** (V3) | แต้มสะสม: **1 Point = 1 บาท** ใช้เป็นส่วนลดใน checkout — earn เมื่อ booking COMPLETED, ไม่ cash-out, ไม่โอน (BR-PTS) | เหรียญ, coin, cashback, แต้มบุญ |
| **Travel Stamp** (V3) | ตราประทับสะสมต่อจังหวัด/ประเภทประสบการณ์ เมื่อเดินทางจริง (COMPLETED) — ไม่มีมูลค่าเงิน | badge¹¹, sticker |
| **Member Tier** (V3) | ระดับสมาชิกจากการจองย้อนหลัง 12 เดือน: Member / Explorer / Voyager — benefit จริงเท่านั้น | level, rank, VIP |
| **Community Post** (V3) | โพสต์ใน Travel Feed — ผูกกับ booking ที่ COMPLETED ของผู้โพสต์เสมอ | story, moment |
| **Travel Feed** (V3) | หน้ารวม Community Post (เรียง recency + คุณภาพ — ไม่มี engagement-bait algorithm) | timeline, wall |
| **Trip Plan** (V3) | แผนทริปหลายรายการ (โรงแรม+ทัวร์ +transfer/ร้านอาหารใน V2) ที่ประกอบใน Trip Builder — แชร์ได้ จองทั้งชุดเป็น 1 Booking ได้ | itinerary¹², package¹² |
| **Trip Builder** (V3) | เครื่องมือประกอบ Trip Plan (มี Voy Concierge ช่วยร่าง) | trip planner |
| **Listing Assistant** (V3) | Voy ฝั่ง Supplier ใน Extranet: ช่วยสร้างคำบรรยาย/content หลายภาษาจาก structured facts + รูป (เข้าคิว review เสมอ) | — |
| **Ops Copilot** (V3) | Voy ฝั่งแอดมิน: สรุปคิว/เคส, ร่างข้อความให้คนตรวจก่อนส่ง | — |
| **Asiavoy Guarantee** (V3.1) | คำสัญญาของแพลตฟอร์ม: เงินลูกค้าปลอดภัยจนกว่าจะได้ใช้บริการจริง — ประกอบจาก escrow/settle-on-check-in + Check-in Verification + Disruption Compensation · **เป็นนโยบายชดเชยของเราเอง ไม่ใช่ผลิตภัณฑ์ประกัน** (C-PAY-10) | ประกัน, insurance¹³ |
| **Settle-on-Check-in** (V3.1) | จังหวะปลดเงินให้ Supplier เมื่อยืนยันเช็คอินจริง (ไม่ใช่จ่ายล่วงหน้า/ตามรอบเสมอ) — บัตร: authorize→capture ตอนเช็คอิน · PromptPay: ถือใน merchant account→settle ตอนเช็คอิน (ADR-22) | escrow agent¹⁴ |
| **Check-in Verification** (V3.1) | การยืนยันว่าลูกค้าเช็คอินสำเร็จ (สแกน QR ที่ property ผ่าน Extranet F-EXT-03 / ยืนยันโดย supplier) — เป็น trigger ปลดเงิน | — |
| **Disruption** (V3.1) | เหตุการณ์ที่บริการไม่เป็นไปตามจอง (โรงแรมหาการจองไม่เจอ, ห้องไม่ตรงปก, overbook, รอบทัวร์/รถยกเลิก) | — |
| **Disruption Compensation** (V3.1) | การชดเชยอัตโนมัติเมื่อเกิด Disruption: คืนเงินเต็ม/จองที่ใหม่ระดับเดียวกัน **โดยไม่ต้องรอ Supplier อนุมัติ** (ทำได้เพราะเงินยังอยู่กับเรา — F-GRT-03) | — |
| **Travel SOS** (V3.1) | โหมดวิกฤตของ Voy: ตรวจจับเหตุฉุกเฉินสูง → routing ด่วนไปคนจริงในภาษา corridor + คนมีอำนาจคืนเงิน/จองใหม่ทันที (F-AI-08) | — |
| **True Price** (V3.1) | ราคาที่ชำระ = ราคาที่แสดง โดยไม่มีค่าแปลงสกุล/FX แฝง — ทำได้ด้วย Local QR rail + ชาร์จ THB ที่อัตราเครือข่ายจริง | — |
| **Local QR / Cross-border QR** (V3.1) | การจ่ายผ่านเครือข่าย QR ท้องถิ่น (PromptPay·DuitNow·QRIS·PayNow·UPI) ผ่าน acquirer ไทยที่มี license — settle THB เสมอ | — |
| **Corridor (V3.1 ขยาย)** | ตลาดต้นทางที่เปิดเป็นชุด: ภาษา + วิธีจ่าย local + ตัวกรองเชิงวัฒนธรรม + ซัพพอร์ต (เช่น corridor มาเลเซีย = ms-MY + DuitNow + แพ็กเกจ weekend) | — |

¹ "Partner" สงวนไว้ใช้กับความสัมพันธ์ทางธุรกิจทั่วไปเท่านั้น ในเชิงระบบ/ข้อมูลให้ใช้ Supplier
² "Commission" เดี่ยวๆ ใช้ได้เฉพาะเมื่อพูดถึงโมเดลค่าคอมมิชชันของ OTA อื่นจริงๆ ห้ามใช้แทน Markup ของเรา — ค่าตอบแทน Affiliate ให้เขียนเต็มว่า "Affiliate Commission" เสมอ
³ ในโค้ด/เอกสาร ใช้ confirm สำหรับการยืนยันกับ Supplier และ booking สำหรับ entity การจองของลูกค้า
⁴ เขียนเต็มว่า Payment Gateway ได้เฉพาะใน UI ที่ลูกค้าเห็น — ในเอกสารเทคนิคใช้ PSP
⁵ Feature flag = toggle ฟีเจอร์ของระบบเรา, Capability flag = ความสามารถของ Supplier — คนละเรื่อง
⁶ Conversion ใช้กับ checkout funnel ได้ แต่ metric ระดับธุรกิจใช้ Look-to-book
⁷ Revenue ของเราคือ Markup รวม ไม่ใช่ GMV — ระวังสับสนในรายงาน
⁸ "Influencer" ใช้ได้ในบริบทการตลาด/กฎหมายโฆษณา แต่ entity ในระบบเรียก Affiliate เท่านั้น
⁹ Channel Partner = องค์กร (B2B2C, มีสัญญา, ขายผ่าน API) · Affiliate = บุคคล/เพจ (ลิงก์แนะนำ) — เงินไหลคนละราง แต่ใช้ ledger โครงสร้างเดียวกัน (ADR-15/16)
¹⁰ ใน UI/เอกสาร เรียกชื่อ "Voy" หรือระบุบทบาท (Support Bot / Voy Concierge) — คำว่า "chatbot" ใช้ได้เฉพาะตอนพูดถึง chatbot ของ OTA อื่น
¹¹ "Badge" สงวนไว้สำหรับ UI badge (เช่น RateBadge, ScarcityBadge) — ตราสะสมของผู้ใช้เรียก Travel Stamp เท่านั้น
¹² "Itinerary" = กำหนดการภายในทัวร์เดียว (F-TUR-01) · "Package" สงวนไว้สำหรับ product แบบ bundle ที่ขายเป็นชิ้นเดียว (V2 เดิม) · แผนที่ลูกค้าประกอบเองเรียก Trip Plan
¹³ ห้ามเรียก Asiavoy Guarantee ว่า "ประกัน/insurance" ในเอกสาร/UI/การตลาด — เป็นนโยบายชดเชยบริการของเราเอง ไม่ใช่ผลิตภัณฑ์ประกันที่อยู่ใต้กฎหมายประกันภัย (C-PAY-10)
¹⁴ ในเชิงกฎหมายเราไม่ใช่ "escrow agent" อิสระ — เงินไหลผ่าน PSP ที่มี license (C-PAY-01) เราควบคุมแค่จังหวะ capture/settle · ในเอกสารใช้ "settle-on-check-in" หรือ "ถือเงินจนเช็คอิน" ไม่ใช้ "escrow business"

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
| D-07 | Multi-supplier adapter บังคับตั้งแต่วันแรก ห้าม couple กับ supplier รายใดรายหนึ่ง | สถาปัตยกรรมต้องรอดทุกสถานการณ์ดีล — พิสูจน์คุณค่าแล้วตอนตัด Xcaliber ออกโดยไม่กระทบ design (D-12) และตอนเพิ่ม vertical ใหม่ (D-18) | 2026-06-11 |
| D-08 | ~~ยังไม่ล็อกชื่อ~~ → **ล็อกแล้ว: Asiavoy** | สื่อ Asia-level ตรงตัว, ออกเสียงได้ทุกภาษาหลัก, ไม่ต้อง rebrand เมื่อขยายตลาด | 2026-06-12 |
| D-09 | โมเดลรายได้ = Net Rate + Markup (ไม่ใช่ commission) + รองรับ Allotment | ตามบรีฟ All Hotel Project + ควบคุมราคาขายเองได้ | 2026-06-11 |
| D-10 | Affiliate = โปรแกรม **single-tier** (ชั้นเดียว ห้ามชวนต่อเป็นชั้นๆ) แบบ tracking link · ค่าตอบแทน = % ของ Markup ที่เกิดจริง · **เก็บ attribution ตั้งแต่ MVP, เปิดโปรแกรมเต็มใน V1** | กันเข้าข่ายขายตรงหลายชั้น (C-CP-06) · % ของ markup ปกป้อง margin โดยโครงสร้าง · attribution data ย้อนหลังสร้างไม่ได้จึงต้องเก็บแต่แรก | 2026-06-11 |
| D-11 | **Repositioning V2:** Asiavoy = OTA จากไทยสู่ระดับเอเชีย — ปฏิบัติการ Thailand-first แต่สถาปัตยกรรม/แบรนด์/ข้อมูล Asia-ready ตั้งแต่วันแรก | โตข้ามตลาดได้โดยไม่ rebrand/re-architect · ตลาดไทยเป็น proving ground | 2026-06-12 |
| D-12 | **ตัด Xcaliber ออกจาก scope ทั้งหมด** — supply = โรงแรม/operator สัญญาตรง (fast-track + Extranet-lite) + supplier ใดๆ ผ่าน adapter | กันความสับสนในเอกสาร/ทีม · ดีลไม่มีความคืบหน้าและ brochure ไม่ยืนยันว่ามี API · adapter pattern ทำให้กลับมาต่อภายหลังได้เสมอถ้าดีลฟื้น | 2026-06-12 |
| D-13 | **Demand V2 = B2C ของเราเอง + Channel Partner (B2B2C)** ผ่าน Channel API — channel attribution/รายได้ใช้ ledger โครงสร้างเดียวกับ Affiliate | แก้ CAC เชิงโครงสร้าง: ยืมฐานลูกค้า platform ที่มีอยู่แล้ว · reuse REST contract (ADR-08) + ledger (ADR-15) — effort ต่ำเทียบ impact | 2026-06-12 |
| D-14 | **ภาษาแบบ phased:** MVP = ไทย/อังกฤษ (โครงสร้างรองรับ N ภาษา) → V1 = +จีนตัวย่อ → V2 = +ญี่ปุ่น/เกาหลี · การเงิน settle THB เท่านั้น (สกุลอื่น display-only) ไม่เปลี่ยน | เนื้อหาเป็น structured data → ภาษาเพิ่มที่ต้นทุนเกือบคงที่ (ADR-06 V2) · corridor จีนมูลค่าสูงสุดจึงมาก่อน · settle THB ตัดความซับซ้อน FX/license | 2026-06-12 |
| D-15 | **(V3) Honest Rewards — supersede non-goal เดิมเรื่อง loyalty/gamification:** Voy Points (1 Point = 1 บาท, ใช้เป็นส่วนลดเท่านั้น, ไม่ cash-out/ไม่โอน) + Travel Stamps + Member Tiers · guardrails 4 ข้อ: มูลค่าบาทจริง / กติกา ≤ 5 bullet / ไม่มี dark pattern + แจ้งหมดอายุล่วงหน้า / ไม่รก funnel (UX-PR-03 คงเดิม) | คำสั่งเจ้าของโปรเจกต์ 2026-06-12: ต้องการ retention mechanic ที่ใช้ง่ายไม่ซับซ้อน · สิ่งที่แบรนด์ต่อต้านคือ*ลูกเล่นหลอกลวง* ไม่ใช่*การตอบแทนลูกค้า* — แต้มแบบ 1:1 บาทคือ anti-Trip.com โดยตัวมันเอง (P-23) | 2026-06-12 |
| D-16 | **(V3) Voy AI family:** Support Bot (MVP) → Voy Concierge (V1) → Listing Assistant + Ops Copilot (V1–V2) → Content Kit + AI Moderation (V2) · กฎเหล็ก: Grounding เท่านั้น (BR-AI-02), ไม่แตะ payment/confirm (BR-AI-04), ระบุตัวว่าเป็น AI, Human Handoff ≤ 1 แตะ (BR-AI-03) · LLM ผ่าน provider abstraction (ADR-17 — แนะนำ Claude API) | คำสั่งเจ้าของโปรเจกต์: AI เป็น killing feature · ความได้เปรียบเชิงโครงสร้าง: structured content (ADR-06) + contract-first API (ADR-08) ทำให้ AI เรา "ตอบถูกโดยออกแบบ + จองได้จริง" — เจ้าตลาดที่คอนเทนต์เป็น free-text เลียนแบบยาก · phasing ตามคำตอบเจ้าของโปรเจกต์ (Support Bot MVP → Concierge V1) | 2026-06-12 |
| D-17 | **(V3) Community แบบ phased:** Share Card + verified reviews (V1) → Travel Feed + Like/Comment/Follow + Creator Profile (V2) · UGC ผูก booking ที่ COMPLETED เท่านั้น · ลิงก์ในโพสต์ = product ภายใน + ป้าย disclosure อัตโนมัติ | feed ที่เปิดก่อนมี content liquidity = เมืองร้าง — seed ด้วย creator จาก Creator Program ก่อน · verified-only สอดคล้อง positioning และ C-CP-04 | 2026-06-12 |
| D-18 | **(V3) Trip Builder + vertical expansion:** Trip Plan (โรงแรม+ทัวร์) + Concierge ช่วยร่าง (V1) → เพิ่ม **private transfer พร้อมคนขับ** และ **ร้านอาหาร** (V2) ผ่าน canonical model/adapter เดิม · จองทั้งชุด = 1 Booking หลาย Booking Item · **standalone เช่ารถ/เที่ยวบิน/รถไฟ ยังเป็น non-goal** | คำสั่งเจ้าของโปรเจกต์: customize trip ครบ รถ+โรงแรม+ร้านอาหาร · เข้าเป็น "ชิ้นส่วนของทริป" ใช้ demand ที่มีอยู่ ไม่ต้องสร้าง vertical demand ใหม่ · Booking↔Booking Item รองรับอยู่แล้วเชิงโครงสร้าง | 2026-06-12 |
| D-19 | **(V3) Mobile path:** Responsive web 390px-first (MVP) → PWA installable เต็มรูป + web push (V1) → React Native/Expo app (V2+) แชร์ design tokens + OpenAPI-generated client · NFR-09 (ราคา web = app) บังคับตลอด | D-03 + ADR-08 เตรียมทางไว้แล้ว · PWA ให้ 80% ของคุณค่า app ที่ 20% ของต้นทุน · app จริงเปิดเมื่อ retention/notification ต้องการ | 2026-06-12 |
| D-20 | **(V3) Creator pipeline:** สมาชิกเปิดเป็น Affiliate ได้ 1 คลิก (KYC เมื่อจะ payout) + **Commission Tier ตามผลงานตัวเอง** rolling 90 วัน (BR-TIER) · ยังคง single-tier เด็ดขาด (D-10/C-CP-06 ไม่เปลี่ยน) | คำสั่งเจ้าของโปรเจกต์: ยิ่งทำยอดมาก % ยิ่งสูง · ลด friction → ฐาน creator โตเป็นหลักพัน · tier จากผลงาน*ตัวเอง*ไม่ใช่การชวนต่อ จึงไม่แตะขอบเขตขายตรงหลายชั้น | 2026-06-12 |
| D-21 | **(V3.1) Asiavoy Guarantee — escrow/settle-on-check-in + Disruption Compensation:** ถือเงินลูกค้า (ผ่าน PSP — บัตร: capture ตอนเช็คอิน · PromptPay: settle supplier ตอนเช็คอิน) → ปลดเงินให้ supplier เมื่อ Check-in Verification สำเร็จ · เกิด Disruption → คืนเงิน/จองใหม่ฝ่ายเดียวได้ทันที (F-GRT, ADR-22) · **เราไม่เป็น escrow agent อิสระ — ใช้ PSP ที่มี license** (C-PAY-10) · ปรับจังหวะ settle จาก ADR-04 "ตามรอบ" เป็น "เมื่อเช็คอิน" | คำสั่งเจ้าของโปรเจกต์ 2026-06-13 จากงานวิจัยคู่แข่ง: แก้ "วังวนคืนเงินสามเส้า" (RP-1/3/5) ที่ราก · เป็น moat เพราะคู่แข่งเป็น reseller ที่จ่าย supplier ไปแล้ว ทำตามไม่ได้ · reuse merchant-of-record model ที่มี (D-09) | 2026-06-13 |
| D-22 | **(V3.1) แก้ลำดับ Corridor + Pay Like a Local:** ลำดับใหม่ตามข้อมูลตลาด 2025–26 — MVP ไทย/อังกฤษ (อังกฤษครอบ inbound ที่ใช้อังกฤษได้) → **V1 +มาเลเซีย (ms-MY+DuitNow, #1 4.5M) +จีน (zh-CN+Alipay/UnionPay, ยังใหญ่แม้ลด 34%)** → **V2 +อินเดีย (hi/en-IN+UPI, โตเร็วสุด +17%) +ญี่ปุ่น/เกาหลี (+JCB)** · เพิ่ม Local QR rails (DuitNow/QRIS/PayNow/UPI) + True Price (ADR-23) · "corridor" = ภาษา+จ่าย local+ตัวกรองวัฒนธรรม · **settle THB คงเดิม (D-14 หลักนี้ไม่เปลี่ยน — supersede เฉพาะลำดับภาษา)** | คำสั่งเจ้าของโปรเจกต์ 2026-06-13: ข้อมูลวิจัยขัดแผน D-14 ชัดเจน (มาเลย์/อินเดีย > จีน) · จีนลด 34% แต่แผนเดิมวางจีนก่อนและไม่มีมาเลย์/อินเดียเลย — แก้ FX แฝง (RP-4) + จับ 2 ตลาดที่โตจริง | 2026-06-13 |
| D-23 | **(V3.1) Travel SOS — crisis tier บน Voy:** Voy ตรวจจับเหตุฉุกเฉินสูง (เช็คอินไม่ได้/ตกค้าง/ความปลอดภัย) → routing ด่วน <60 วินาทีไปคนจริงในภาษา corridor + **คนมี pre-authorized authority คืนเงิน/จองใหม่ในวงเงินตามนโยบาย** (F-AI-08, ขยาย BR-AI-03 + RBAC ADR-09) | คำสั่งเจ้าของโปรเจกต์ 2026-06-13: วิจัยชี้ Human-in-the-Loop 60 วิ + อำนาจคืนเงิน เป็นจุดที่เจ้าตลาด (เช่น Trip.com SOS) ทำ — เราต้องมีหรือดีกว่า · ทำได้เพราะ KF-1 ถือเงินไว้ → คนตัดสินใจได้โดยไม่รอ supplier | 2026-06-13 |

---

## 6. Open Questions Register

| ID | คำถาม | Owner | สถานะ | Blocking อะไร |
|----|--------|-------|--------|----------------|
| OQ-01 | ~~Xcaliber มี distribution API จริงไหม?~~ | — | **ปิด (2026-06-12)** — Xcaliber ถูกตัดออกจาก scope (D-12) | — |
| OQ-02 | แหล่ง supply ทัวร์ MVP — ยืนยัน direct operator contracts ตามข้อเสนอ doc 04 Part C? | เจ้าของโปรเจกต์ | รอตัดสิน | F-TUR-xxx implementation |
| OQ-03 | Backend stack final sign-off (ARCHITECTURE แนะนำ NestJS) | เจ้าของโปรเจกต์ + ทีม dev | รอ approve | เริ่มโค้ด Phase 1 |
| OQ-04 | จด domain asiavoy.com/.co.th + DBD + เครื่องหมายการค้า + social handles | เจ้าของโปรเจกต์ | ชื่อล็อกแล้ว (Asiavoy) — รอจดทะเบียน | LINE OA, PSP merchant account, e-Tax setup |
| OQ-05 | VAT: เราเป็น agent (VAT บน margin) หรือ principal (VAT บนราคาเต็ม)? | นักบัญชี/ที่ปรึกษาภาษี | ยังไม่เริ่ม | Freeze สเปก pricing engine + รายงานภาษี |
| OQ-06 | ใบอนุญาตธุรกิจนำเที่ยว: ประเภทไหน, ระยะเวลาขอ, เงินประกันเท่าไร | ที่ปรึกษากฎหมาย | ยังไม่เริ่ม | Launch ฝั่งทัวร์ (launch blocker) |
| OQ-07 | เลือก PSP เจ้าไหน (แนะนำ Opn/Omise) — ต้องยืนยันว่ารองรับ PromptPay refund ผ่าน API | เจ้าของโปรเจกต์ | ยังไม่เริ่ม | สเปก auto-refund saga |
| OQ-08 | ทีม dev จริงจะเป็นใคร/กี่คน/ถนัดอะไร | เจ้าของโปรเจกต์ | ยังไม่เริ่ม | ยืนยัน ADR-10 (ถ้าทีมถนัด Go ให้ re-score) |
| OQ-09 | Affiliate payout: อัตราหัก ณ ที่จ่าย (บุคคล/นิติบุคคล), ออก 50 ทวิอย่างไร, และ single-tier affiliate (รวม Commission Tier ตามผลงาน) อยู่นอกขอบเขต พ.ร.บ. ขายตรงฯ แน่หรือไม่ | นักบัญชี + ที่ปรึกษากฎหมาย | ยังไม่เริ่ม | เปิดโปรแกรม Affiliate/Creator (V1) — ไม่ block MVP |
| OQ-10 | Channel Partner นำร่อง 2–3 ราย: ใคร (ธนาคาร/สายการบิน/loyalty)? โมเดลแบ่งรายได้ที่เขายอมรับ? ใครเป็น merchant of record ฝั่งเขา? | เจ้าของโปรเจกต์/BD | ยังไม่เริ่ม | เปิด Channel API (V1) — สเปกเขียนได้เลย แต่ต้องมี LOI ก่อนลงแรง integration จริง |
| OQ-11 | โรงแรมนำร่อง direct contract: เป้า 20 แห่งใน 3 จังหวัด (ภูเก็ต/เชียงใหม่/พัทยา) — ใครทำ BD? เงื่อนไข net rate + เครดิตเทอม? | เจ้าของโปรเจกต์/BD | ยังไม่เริ่ม | Supply โรงแรมของ MVP ทั้งหมด (critical path) |
| OQ-12 | PSP ที่เลือก (OQ-07) ให้ Alipay+/UnionPay/JCB ได้ไหม เงื่อนไข/ค่าธรรมเนียมเท่าไร | เจ้าของโปรเจกต์ | ยังไม่เริ่ม | Corridor จีน/ญี่ปุ่น (V1–V2) — ไม่ block MVP |
| OQ-13 | **(V3) AI token cost ที่ scale:** ต้นทุนต่อ session/ต่อ booking จริงเท่าไร เพดานที่ยอมรับได้ (% ของ markup) + เงื่อนไข degrade | เจ้าของโปรเจกต์ + tech lead | ยังไม่เริ่ม | ตั้งค่า BR-AI-06 (cost guard) — ไม่ block การเริ่มพัฒนา (มี budget cap ตั้งแต่วันแรก) |
| OQ-14 | **(V3) Voy Points กับขอบเขต e-money ธปท.:** points แบบ closed-loop ไม่ cash-out/ไม่โอน อยู่นอกนิยาม e-money แน่หรือไม่ + ภาษี (points ที่ redeem = ส่วนลดการขาย กระทบ VAT base อย่างไร) `[ที่ปรึกษา]` | ที่ปรึกษากฎหมาย + นักบัญชี | ยังไม่เริ่ม | เปิดใช้ F-LOY-01 จริง (เก็บโครงสร้าง ledger ได้ก่อน) |
| OQ-15 | **(V3) Transport partner licensing:** รถตู้/รถรับส่งพร้อมคนขับต้องมีใบอนุญาตประเภทไหน (ขนส่ง/ป้ายเหลือง) + ประกันภัย + ความรับผิดของแพลตฟอร์ม `[ที่ปรึกษา]` | ที่ปรึกษากฎหมาย | ยังไม่เริ่ม | F-TRP-03 (V2) — ไม่ block MVP/V1 |
| OQ-16 | **(V3) UGC moderation ops:** ใครตรวจ กี่คน SLA เท่าไร เกณฑ์ takedown + ภาระเก็บ log ตาม พ.ร.บ. คอมพิวเตอร์ฯ | เจ้าของโปรเจกต์ + legal | ยังไม่เริ่ม | เปิด Travel Feed (V2) |
| OQ-17 | **(V3) LINE Messaging API สำหรับ Support Bot:** สถาปัตยกรรม webhook + ต้นทุนต่อข้อความเมื่อ bot ตอบใน LINE OA + ข้อจำกัด rich message | tech lead | ยังไม่เริ่ม | Support Bot ใน LINE OA (V1) — MVP เป็น web widget ก่อน |
| OQ-18 | **(V3.1) Escrow/settle-on-check-in — กฎหมาย + PSP + supplier:** (ก) การถือเงิน + เลื่อน settle supplier + ทำการตลาด "Guarantee" เข้าข่ายธุรกิจ payment/escrow/ค้ำประกันที่ต้องขอ license หรือไม่ และ "Guarantee" ต้องไม่ถูกตีเป็น "ประกัน" `[ที่ปรึกษา]` (ข) PSP รองรับ delayed capture (บัตร) + hold/settle ตามเวลา (PromptPay) ไหม (ค) โรงแรมยอมรับเงื่อนไข settle-เมื่อเช็คอิน (กระแสเงินสด) ไหม | ที่ปรึกษากฎหมาย + เจ้าของโปรเจกต์/PSP + BD | ยังไม่เริ่ม | เปิด F-GRT จริง — โครงสร้าง state/ledger เขียนได้ก่อน (C-PAY-10) |
| OQ-19 | **(V3.1) Local cross-border QR rails:** acquirer/aggregator ไทยรายใดให้รับ DuitNow/QRIS/PayNow/UPI สำหรับ merchant ไทย, ค่าธรรมเนียม, รอบ settle (THB), ข้อกำหนด reconciliation | เจ้าของโปรเจกต์/PSP | ยังไม่เริ่ม | เปิด corridor มาเลย์/อินเดีย (V1–V2) — ไม่ block MVP (C-PAY-11) |
| OQ-20 | **(V3.1) Verified Wellness/Medical vertical:** กฎหมายโฆษณา/ตัวกลางบริการการแพทย์, เกณฑ์รับรอง partner, ความรับผิด, การห้ามให้คำแนะนำทางการแพทย์ `[ที่ปรึกษา]` | ที่ปรึกษากฎหมาย + BD | ยังไม่เริ่ม | KF-5 (V2/V3) — backlog, ไม่ block อะไร |

---

## 7. โครงสร้างโฟลเดอร์

```
C:\Dev\Asiavoy\
├── README.md                          ← ไฟล์นี้
├── PROPOSAL.md                        ← ข้อเสนอผู้บริหาร: แนวคิด+แผน+งบ (ต้นฉบับ)
├── Proposal-Asiavoy-V3.docx           ← ฉบับ Word สำหรับส่งผู้บริหาร (generate จาก PROPOSAL.md)
├── Proposal-Asiavoy-V2.docx           ← ฉบับ Word V2 (ประวัติศาสตร์)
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
        ├── 2026-06-12-asiavoy-v2-feature-ideas.md   ← ที่มาของ V2
        ├── 2026-06-12-asiavoy-v3-feature-ideas.md   ← ที่มาของ V3 (AI + Honest Rewards + Community + Trip Builder)
        └── 2026-06-13-asiavoy-killing-features-from-competitive-research.md  ← ที่มาของ V3.1 (Guarantee/escrow + corridor + Travel SOS)
```

> หมายเหตุ: งานวิจัยต้นทาง `Asian_OTA_Competitive_Analysis.docx` เป็นไฟล์อัปโหลดของเจ้าของโปรเจกต์ (ไม่ได้ commit ในรีโป) — สาระถูกสรุปไว้ใน brainstorm 2026-06-13
