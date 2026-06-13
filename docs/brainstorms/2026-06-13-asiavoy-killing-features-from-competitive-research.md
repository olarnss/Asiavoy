---
version: 1.0.0
status: Brainstorm Output (input ของ docs V3.1)
last_updated: 2026-06-13
depends_on: [../../README.md, ../01-PRD.md, 2026-06-12-asiavoy-v3-feature-ideas.md]
---

# Killing Features จากงานวิจัยคู่แข่ง — Asian OTA Competitive Analysis

> **ที่มา:** เจ้าของโปรเจกต์ส่งงานวิจัยเชิงลึก `Asian_OTA_Competitive_Analysis.docx` (วิเคราะห์ Agoda/Trip.com/Traveloka/Klook + ข้อมูลตลาดไทย 2025–2026) และสั่งให้คิด Killing Feature เพิ่มที่แก้ Pain Point จากวิจัย (2026-06-13) · เอกสารนี้สรุปการวิเคราะห์ + การ map เข้าฟีเจอร์ V3.1 — ของจริงเขียนใน docs 01/03/05 + README decision log

## Insight แกนกลาง: Pain ของเจ้าตลาดมาจาก 3 ทางเลือกที่ Asiavoy ปฏิเสธไปแล้ว

งานวิจัยพบ Pain Point เชิงโครงสร้าง 5 ข้อ — ทั้งหมดสืบรากจาก (1) โมเดล **reseller/ค้าส่ง** (2) การส่ง **VCC** ให้โรงแรมตัดเอง (3) การ **ชาร์จผ่านนิติบุคคลนอกประเทศ** · Asiavoy ตัดทั้งสามทิ้งไปแล้ว (direct contract + merchant of record + settle THB ในไทย — D-09/D-12, ADR-04) → เราอยู่ในตำแหน่งที่ทำ killing feature เหล่านี้ได้ "โดยธรรมชาติ" ในขณะที่คู่แข่งติดโมเดลตัวเอง · **ยุทธศาสตร์: เปลี่ยนข้อได้เปรียบเชิงสถาปัตยกรรมที่มองไม่เห็น → เป็นคำสัญญาที่ลูกค้าเห็นและขายได้ + อุดช่องว่างจริง 3 จุด (corridor, crisis support, utilities)**

## Pain Point 5 ข้อจากวิจัย → Killing Feature

| # | Pain (จากวิจัย) | รากของปัญหา | Killing Feature ที่เพิ่ม |
|---|------------------|-------------|---------------------------|
| RP-1 | **วังวนคืนเงินสามเส้า** — ลูกค้าถูกจับเป็นตัวประกันระหว่าง OTA↔supplier นานเป็นสัปดาห์ | OTA เป็น reseller จ่าย supplier ไปแล้ว ดึงเงินคืนไม่ได้ | **KF-1 Asiavoy Guarantee** (F-GRT, D-21): escrow/settle-on-check-in + disruption engine คืนเงินฝ่ายเดียวได้ |
| RP-2 | **ตั๋วขาแยกไม่คุ้มครอง** — flight ขาแรก delay → ตกเครื่องขาสอง → ไม่มีใครรับผิด | bundling ตั๋ว flight คนละสัญญา | ไม่ทำ flight (non-goal) — หลักการ map เป็น **Trip Protection** (F-GRT-04) สำหรับ Trip Plan หลายชิ้น |
| RP-3 | **VCC ล้มเหลว** — ถึงโรงแรมแล้วถูกบอกยังไม่ได้รับเงิน ต้องจ่ายซ้ำ | merchant model ส่ง VCC ให้โรงแรมตัด | เราไม่ใช้ VCC (direct settlement) — pain หายโดยโครงสร้าง + ทำเป็น **Check-in Guarantee ที่มองเห็น** (F-GRT-02) |
| RP-4 | **FX แฝง 2-4% + ค่าธรรมเนียมโผล่หน้าสุดท้าย** | ชาร์จผ่านนิติบุคคลนอกประเทศ | **KF-2 Pay Like a Local** (F-CORE-07 ext, D-22): QR ข้ามพรมแดน DuitNow/QRIS/PayNow/UPI + True Price |
| RP-5 | **ไม่มีหลักค้ำประกันผู้บริโภค** — supplier เจ๊ง/แพลตฟอร์มล้ม = เงินหาย ไม่มี ATOL แบบยุโรป | สัญญาจดนอกเขตกฎหมายปลายทาง | **KF-1 escrow ค้ำโดยธรรมชาติ** + ป้าย Asiavoy Guarantee (F-GRT-04) — เงินไม่ถูกปล่อยจนบริการเกิดจริง |

## 5 เสายุทธศาสตร์ที่วิจัยแนะนำ → สถานะใน Asiavoy

| เสายุทธศาสตร์ (วิจัย) | สถานะ V3 เดิม | การกระทำ V3.1 |
|------------------------|----------------|----------------|
| Unified Escrow & Instant Disruption Engine | settle ตามรอบ (ADR-04) — ยังไม่มี escrow/check-in | **เพิ่ม KF-1 (F-GRT, ADR-22)** |
| Zero-Fee Multi-Currency & Local Payment | THB-only + corridor จีนเท่านั้น | **เพิ่ม KF-2 + แก้ corridor (D-22, ADR-23)** |
| Human-in-the-Loop (60 วิ + คนมีอำนาจคืนเงิน) | Handoff <5 นาที ไม่มีอำนาจคืนเงิน | **เพิ่ม KF-3 Travel SOS (F-AI-08)** |
| Direct SME Extranet | มีแล้ว (F-EXT + AI Listing Assistant) | ✓ ครอบแล้ว — ตอกย้ำใน positioning |
| Essential Utilities & Experience Bundling | Trip Builder มีโรงแรม/ทัวร์/รถ/ร้าน | **เพิ่ม KF-4 Travel Essentials (F-TRP-05)** eSIM/transit |

## ข้อมูลประชากร 2025–2026 → แก้ลำดับ Corridor (D-22 supersede ลำดับใน D-14)

| ตลาด | ข้อมูลวิจัย | นัยต่อ corridor |
|------|-------------|-----------------|
| 🇲🇾 มาเลเซีย | **อันดับ 1 — 4.50 ล้านคน** · ต้องการ cross-border land transport + แพ็กเกจ weekend | **ขึ้นมา V1 (ms-MY + DuitNow)** |
| 🇨🇳 จีน | **ลด 34% เหลือ 4.47 ล้าน** (เศรษฐกิจจีนชะลอ) | ยังใหญ่ — คงไว้ V1 แต่ **ไม่ใช่ที่ 1 อีกต่อไป** |
| 🇮🇳 อินเดีย | **โตเร็วสุด +17% = 2.49 ล้าน** · ต้องการ family package + ตัวกรองมังสวิรัติ + การตลาดเชิงวัฒนธรรม | **เพิ่ม V2 (hi/en-IN + UPI) + diet/family filters** |
| Wellness/Medical | CAGR 19% แตะ $3.3B ปี 2033 — niche margin สูง | **KF-5 Verified Wellness (vertical V2/V3)** |
| พฤติกรรม | จองล่วงหน้า **83 วัน** (จาก 46), หา off-peak | **KF-6 Price Confidence** (Voy off-peak + price-drop → Points) |

> ⚠️ แผน V3 เดิม (D-14): จีน → ญี่ปุ่น/เกาหลี **ไม่มีมาเลย์/อินเดียเลย** — ขัดกับข้อมูลตลาดจริงชัดเจน · D-22 แก้: อังกฤษ (MVP ครอบ inbound ที่ใช้อังกฤษได้รวมมาเลย์/อินเดีย/สิงคโปร์) → V1 +มาเลย์ +จีน → V2 +อินเดีย +ญี่ปุ่น/เกาหลี · "corridor" คือ **ภาษา + วิธีจ่าย local + ตัวกรองเชิงวัฒนธรรม** ไม่ใช่แค่แปล UI — settle THB คงเดิม (D-14 หลักนี้ไม่เปลี่ยน)

## ที่คัดเข้า V3.1 ทันที vs Backlog

| | ฟีเจอร์ | เหตุผล |
|---|---------|--------|
| **เข้าทันที** | KF-1 Asiavoy Guarantee · KF-2 Pay Like a Local + corridor · KF-3 Travel SOS | impact สูงสุด + reuse architecture เดิมเกือบทั้งหมด (escrow ต่อยอด merchant model, QR ต่อยอด PSP abstraction, SOS ต่อยอด Handoff) — เป็น moat ที่คู่แข่งตามยาก |
| **Phase 2-3 / backlog** | KF-4 Travel Essentials (eSIM/transit) · KF-5 Verified Wellness · KF-6 Price Confidence | effort/scope มากกว่า หรือพึ่ง demand ที่ต้องพิสูจน์ก่อน — ใส่ roadmap + OQ |

**ไอเดียที่จงใจยังไม่เอา:** เที่ยวบิน/ตั๋วขาแยก (non-goal เดิม — RP-2 แก้ด้วยหลักการ Trip Protection แทน) · เป็น escrow agent อิสระ (เลี่ยง — ใช้ delayed-capture/settle ผ่าน PSP ที่มี license แทน ไม่ถือเงินเอง — C-PAY-10) · ขาย "ประกัน" เป็น product (เลี่ยงกฎหมายประกัน — Asiavoy Guarantee = นโยบายชดเชยของเราเอง ไม่ใช่ insurance — C-PAY-10)

## หลักการออกแบบ KF-1 (สำคัญสุด — กันความเข้าใจผิดเชิงกฎหมาย)

Asiavoy Guarantee **ไม่ทำให้เรากลายเป็นธุรกิจ escrow/payment ที่ต้องขอ license** เพราะเงินไหลผ่าน PSP ที่มี license อยู่แล้ว (C-PAY-01) เราแค่ควบคุม*จังหวะ*:
- **บัตร:** authorize ตอนจอง → **capture ตอนเช็คอินจริง** (refundable rates — ลูกค้ายังไม่ถูกตัดเงินจนได้บริการ) · void = ฟรี ถ้าไม่ได้เช็คอิน
- **PromptPay** (เงินเข้าทันที เพิกถอนไม่ได้): เงินอยู่ใน merchant account เรา (เหมือนเดิม) → **settle ให้ supplier เมื่อเช็คอิน** + disruption = refund ผ่าน PSP API ทันที (เราตัดสินใจฝ่ายเดียวได้เพราะยังไม่ได้จ่าย supplier)
- method-dependent เหมือน saga เดิม (ADR-03) · ทั้งคู่ให้คำสัญญาเดียวกันกับลูกค้า: **"เงินคุณปลอดภัยจนกว่าจะได้ใช้บริการจริง"**
