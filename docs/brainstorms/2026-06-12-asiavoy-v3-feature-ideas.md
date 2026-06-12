---
version: 1.0.0
status: Brainstorm Output (input ของ docs V3)
last_updated: 2026-06-12
depends_on: [../../README.md, ../01-PRD.md, 2026-06-12-asiavoy-v2-feature-ideas.md]
---

# Brainstorm: ฟีเจอร์สำหรับ V3 ของ Asiavoy — AI, Honest Rewards, Community, Trip Builder

> **โจทย์จากเจ้าของโปรเจกต์ (2026-06-12):** ยกระดับเอกสารทั้งชุดเป็น V3 โดย (1) UX/UI ที่ดีกว่า Trip.com และ OTA รายอื่นแบบพิสูจน์ได้ — responsive, SEO ดี, เร็ว, ค้นหา-จองเร็ว (2) ออกแบบให้แปลงเป็น Mobile Application ได้ในอนาคต (3) **AI เป็น Killing Feature** — ช่วยจอง + Chatbot ฝั่ง Sale และ Support — อำนวยความสะดวกให้นักท่องเที่ยว ผู้ใช้โรงแรม Admin และผู้ใช้อื่นทุกกลุ่ม (4) ฟีเจอร์แนว Gamification ที่ทำให้ลูกค้ายึดติดกับแพลตฟอร์ม **แต่ใช้ง่ายไม่ซับซ้อน**
>
> **คำตัดสินเพิ่มเติมของเจ้าของโปรเจกต์ (ตอบคำถามระหว่างวางแผน):** เอา loyalty **ครบชุด** — Points (1 Point = 1 บาท) + Travel Stamps + Member Tier · เปิดทางลูกค้าเป็น Creator (Affiliate) โดย**ยิ่งทำยอดมาก % ผลตอบแทนยิ่งสูง** · มีฟีเจอร์ Social Media: Feed, Share, Like, Comment, Community · มี Trip Builder ที่แพลตฟอร์มเป็นตัวกลาง customize ทริปได้ทั้ง**รถ โรงแรม ร้านอาหาร** · AI phasing: **Support Bot ใน MVP → Concierge เต็มใน V1**
>
> วิธีคิด: Product Trio (PM / Designer / Engineer) เหมือน V2 → คัดเข้า docs V3 ตามคำตัดสินข้างต้น

## ความตึงที่ต้องคลี่ก่อน: V2 เคยประกาศ "ไม่มี gamification"

PRD V2 §1 เคยระบุ Non-goal "❌ Loyalty points / เหรียญ / gamification ทุกชนิด (ขัด positioning 'ไม่มีลูกเล่น')" — V3 **supersede ข้อนี้ด้วย D-15** โดยไม่ทิ้ง DNA เดิม: สิ่งที่เราต่อต้านจริงๆ คือ *ลูกเล่นหลอกลวง* (fake urgency, เหรียญหลายสกุลที่มูลค่างง, ภารกิจที่ออกแบบให้ทำไม่สำเร็จ) ไม่ใช่ *การตอบแทนลูกค้า* — V3 จึงนิยามหมวดนี้ใหม่เป็น **"Honest Rewards"** ภายใต้ guardrails 4 ข้อ:

1. **มูลค่าเป็นบาทจริงเสมอ** — 1 Point = 1 บาท ไม่มีอัตราแลกซ่อน ไม่มีสกุลแต้มซ้อนกัน
2. **กติกาอ่านจบใน 1 นาที** — ทุก mechanic อธิบายได้ใน ≤ 5 bullet
3. **ไม่มี dark pattern** — ไม่มี fake urgency/ภารกิจบีบพฤติกรรม/หมดอายุเงียบ (แจ้งล่วงหน้าเสมอ)
4. **ไม่รก funnel** — UX-PR-03 (หนึ่งหน้าจอ หนึ่งโปรโม) ยังบังคับ — ของเล่นทั้งหมดอยู่ในพื้นที่ member/community ไม่ใช่ขวางทางจอง

## Pain เพิ่มเติมที่ V3 เจาะ (ต่อจาก 20+7 ข้อเดิม)

| # | Pain ที่ผู้ใช้เจอกับ OTA เดิม |
|---|------------------------------|
| P-21 | วางแผนทริปหนึ่งครั้งต้องเปิดเป็นสิบแท็บ (OTA, บล็อก, แผนที่, รีวิว, ร้านอาหาร) — ไม่มีที่ไหนประกอบทริปจบในที่เดียว |
| P-22 | Chatbot ของ OTA ตอบสคริปต์วนซ้ำ ไม่รู้ context การจองของเรา และหาทางคุยกับคนจริงไม่เจอ (ขยายจาก P-13) |
| P-23 | โปรแกรมสะสมแต้ม OTA ซับซ้อน: เหรียญ/คูปอง/แต้มหลายสกุล อัตราแลกงง เงื่อนไขยาว หมดอายุแบบเงียบๆ |
| P-24 | คนรีวิว/แชร์ทริปสร้างยอดขายให้ OTA ฟรีๆ — ไม่มีช่องทางได้ผลตอบแทนกลับที่โปร่งใส |

## มุมที่ 1 — Product Manager (คุณค่าธุรกิจ/กลยุทธ์)

| # | ไอเดีย | สาระ |
|---|--------|-------|
| PM-1 | **Voy AI เป็น "พนักงานคนแรกที่ลูกค้าเจอ"** | Support Bot (MVP) ตอบจากข้อมูลจริงของ booking/นโยบาย + ส่งต่อคนได้เสมอ → ลด support ticket ต่อ 100 bookings (M-08) และเปิด 24 ชม. ทุกภาษา corridor — cost ต่อ ticket ต่ำกว่าจ้างทีมข้ามภาษาหลายเท่า |
| PM-2 | **Concierge → Conversion engine** | AI ที่*จองได้จริง* (ประกอบตะกร้า + ส่งเข้า checkout) ไม่ใช่แค่แชทบอทแนะนำ — แปลง intent กว้างๆ ("ทะเลใกล้กรุงเทพ งบหมื่นนึง 3 วัน") เป็น Trip Plan ที่กดจองได้ — สิ่งที่ Trip.com มี (TripGenie) แต่ผูกกับ inventory มหาศาลจน generic เราเล็กกว่าแต่ deep กว่าใน supply ไทยที่เราคัดเอง |
| PM-3 | **Honest Rewards เป็นเหตุผลกลับมาจองตรง** | Points 1:1 บาท = เครื่องมือสู้ "เปิดหลาย OTA เทียบราคา": ราคาเท่ากันแต่ที่เราได้แต้มเป็นบาทจริง → repeat booking (M-11) โดยไม่ลดราคาหน้าร้าน (รักษา Price Floor) |
| PM-4 | **Customer → Creator pipeline** | สมาชิกทุกคนเปิดเป็น Affiliate ได้ 1 คลิก + Commission Tier ตามผลงาน (ยิ่งขายยิ่งได้ % สูง) — ขยายฐาน creator จากหลักสิบเป็นหลักพันโดย CAC ≈ 0 และ supply คอนเทนต์ให้ Travel Feed |
| PM-5 | **Trip Builder = ตั๋วขยาย vertical อย่างมีหลักยึด** | รถรับส่ง/ร้านอาหารเข้ามาในฐานะ*ชิ้นส่วนของทริป* (ไม่ใช่ vertical เดี่ยวที่ต้องสร้าง demand เอง) — ใช้ canonical model + adapter เดิม → AOV ต่อ booking สูงขึ้น และเป็นจุดที่ OTA โรงแรมล้วนไม่มี |

## มุมที่ 2 — Product Designer (ประสบการณ์/ความเชื่อใจ)

| # | ไอเดีย | สาระ |
|---|--------|-------|
| DS-1 | **AI ที่ "รู้ตัวว่าไม่รู้"** | ทุกคำตอบนโยบาย/ราคา render จาก structured data (ไม่ paraphrase) · ถ้าไม่มีข้อมูล = ตอบตรงๆ ว่าไม่รู้ + ปุ่ม "คุยกับคน" ≤ 1 แตะพร้อม transcript — ฆ่า P-13/P-22 แทนที่จะซ้ำรอย |
| DS-2 | **Earn preview ที่ตรงไปตรงมา** | ใน checkout แสดง "จองนี้ได้ 45 Points = ฿45 ใช้ครั้งหน้า" — ไม่มี modal เด้ง ไม่มี progress bar ปลอม · balance อยู่ใน account ไม่ใช่ลอยทับ funnel |
| DS-3 | **Stamp Passport** | หน้าพาสปอร์ตดิจิทัล: แสตมป์ต่อจังหวัด/ประเภทประสบการณ์ที่*เดินทางจริง* (COMPLETED) — สนุก สะสม แชร์เป็นการ์ดสวยได้ — ไม่มีมูลค่าเงิน = ไม่มีทางกลายเป็นลูกเล่นการเงิน |
| DS-4 | **Feed ของคนเดินทางจริง ไม่ใช่ engagement farm** | ทุกโพสต์ผูก booking ที่ COMPLETED (badge "เดินทางจริง") · เรียงตามเวลา+คุณภาพ ไม่มี algorithm บีบ engagement · ลิงก์ในโพสต์เป็นสินค้าในแพลตฟอร์มเท่านั้น + ป้ายอัตโนมัติเมื่อเป็นลิงก์รับค่าแนะนำ (สคบ. compliance โดยระบบ ไม่ใช่หวังพึ่ง creator) |
| DS-5 | **Trip Plan board เดียว เห็นราคารวมจริง** | ประกอบโรงแรม+ทัวร์ (+รถ/ร้านอาหารใน V2) บนกระดานเดียว เห็นราคา all-in รวมทุกชิ้น + จองทั้งชุดใน checkout เดียว — แก้ P-21 ตรงตัว |

## มุมที่ 3 — Software Engineer (ความเป็นไปได้/ความได้เปรียบทางเทคนิค)

| # | ไอเดีย | สาระ |
|---|--------|-------|
| EN-1 | **AI grounded ด้วยของที่เรามีอยู่แล้ว** | ADR-06 ทำให้นโยบาย/เงื่อนไขเป็น structured data → AI ส่ง component ที่ render แล้วแทนการ generate เอง = **ผิดความหมายไม่ได้โดยโครงสร้าง** — moat เดียวกับ i18n ใช้ซ้ำกับ AI ได้ทั้งดุ้น (เจ้าตลาดคอนเทนต์ free-text ทำตามยาก) |
| EN-2 | **AI tool-use = REST contract เดิม (ADR-08 จ่ายผลตอบแทนรอบที่ 3)** | Concierge เรียก search/quote/booking ผ่าน API `/v1` ชุดเดียวกับ frontend และ Channel Partner — ไม่มี API ชุดที่สอง, authorization scope เดียวกัน, audit เดียวกัน |
| EN-3 | **Points ledger = pattern เดิมของ Affiliate Commission** | append-only ledger + accrue เมื่อ COMPLETED + clawback เมื่อ CANCELLED/REFUNDED — copy โครงสร้าง ADR-15 เปลี่ยนแค่ party — ระบบเงินใหม่ที่ *ไม่ใหม่* |
| EN-4 | **LLM provider abstraction + model routing** | interface เดียว (complete/stream/tool-use) — งานเบา (classify, screen UGC) ใช้รุ่นเล็กถูก, concierge ใช้รุ่นใหญ่ · เพดาน token ต่อ session/วัน + circuit breaker → degrade เป็น search ปกติ — cost ควบคุมได้เชิงสถาปัตยกรรม |
| EN-5 | **Vertical ใหม่ = adapter เดิม** | Transfer/Restaurant เข้า canonical model แบบเดียวกับ tour (session-based) → DirectInventoryAdapter รองรับได้แทบไม่แตะ booking module — D-07 พิสูจน์คุณค่าอีกครั้ง |

## 🏆 ที่คัดเข้า Docs V3 (ตามคำตัดสินเจ้าของโปรเจกต์)

| อันดับ | ชุดฟีเจอร์ (รวมจาก) | Phase | สมมติฐานที่ต้อง validate | เข้า docs ที่ |
|--------|----------------------|-------|----------------------------|----------------|
| 1 | **Voy AI family** — Support Bot → Concierge → Listing Assistant/Ops Copilot (PM-1, PM-2, DS-1, EN-1, EN-2, EN-4) | Bot: MVP · Concierge/Extranet/Ops: V1 · Content kit/Moderation: V2 | deflection ≥ 60% โดย CSAT ไม่ตก (M-17) · token cost ต่อ booking อยู่ในเพดาน (OQ-13) · LINE Messaging API integration (OQ-17) | PRD §18 (F-AI), ADR-17, BR-AI, C-AI, UX §AI |
| 2 | **Honest Rewards** — Voy Points 1:1 + Stamps + Tiers (PM-3, DS-2, DS-3, EN-3) | Points: MVP · Stamps/Tiers/expiry: V1 | points ไม่เข้านิยาม e-money (OQ-14) · redemption 40–70% + repeat lift (M-20) | PRD §19 (F-LOY), ADR-18, BR-PTS, C-LOY |
| 3 | **Creator Program (Customer → Affiliate)** — 1-click + Commission Tier (PM-4) | V1 (บนฐาน F-AFF ที่ capture ตั้งแต่ MVP) | member→creator ≥ 3% (M-21) · ยังอยู่นอกขอบเขตขายตรงหลายชั้น (OQ-09 เดิม — tier ตามผลงานตัวเอง ไม่ใช่ชวนต่อ) | PRD §15 V3, BR-TIER |
| 4 | **Community** — Share Card → Travel Feed + Like/Comment/Follow (DS-4) | Share Card: V1 · Feed เต็ม: V2 | มี creator/content liquidity พอก่อนเปิด feed · moderation ops รับไหว (OQ-16) | PRD §20 (F-COM), ADR-19, BR-COM, C-UGC |
| 5 | **Trip Builder** — Trip Plan (hotel+tour) → +Transfer/Restaurant (PM-5, DS-5, EN-5) | Plan+Concierge: V1 · vertical ใหม่: V2 | demand จองเป็นชุดจริง (วัด attach rate) · transport licensing (OQ-15) | PRD §21 (F-TRP), ADR-21, C-TRN |
| 6 | **Mobile-ready path** — PWA เต็ม → React Native (ตามโจทย์ข้อ 2) | PWA: V1 · App: V2+ | PWA ตอบ use case ส่วนใหญ่ก่อน — app เปิดเมื่อ retention/notification ต้องการจริง | ADR-20, UX §Mobile |

**ไอเดียที่จงใจยังไม่เอา (บันทึกไว้ไม่ให้หาย):**
- **Standalone car rental / เที่ยวบิน / รถไฟ** — ยังเป็น Non-goal: เข้าเฉพาะบริบท "ชิ้นส่วนของทริป" (transfer พร้อมคนขับ) — rental ต้องมี ops/ประกัน/มัดจำคนละโลก
- **Trip collaborative editing แบบ real-time** (แก้แผนพร้อมกันหลายคน) — effort สูง use case แคบ — เริ่มที่ "แชร์ลิงก์ + copy แผนไปแก้เอง" ก่อน
- **AI voice assistant / AR** — ยังไม่มีหลักฐาน demand ในตลาดเรา
- **เกม/ภารกิจรายวัน/ล้อหมุนชิงรางวัล** — ขัด guardrails Honest Rewards โดยตรง — ไม่ทำถาวร
- **White-label AI ให้ Channel Partner** — รอ Channel API + Concierge นิ่งก่อน (V3+)
- **Points marketplace / โอนแต้มข้ามแพลตฟอร์ม** — ชนขอบ e-money ทันที — ไม่ทำจนกว่าจะมีคำตอบกฎหมายชัดและเหตุผลธุรกิจแรงพอ
