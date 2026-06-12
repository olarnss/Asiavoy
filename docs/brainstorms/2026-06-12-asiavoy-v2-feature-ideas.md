---
version: 1.0.0
status: Brainstorm Output (input ของ docs V2)
last_updated: 2026-06-12
depends_on: [../../README.md, ../01-PRD.md]
---

# Brainstorm: ฟีเจอร์สำหรับ Positioning V2 ของ Asiavoy

> **โจทย์:** Asiavoy ปรับ positioning เป็น OTA ระดับ Asia — รองรับหลายภาษาของนักท่องเที่ยว · ตัด Xcaliber ออกจาก scope · supply = โรงแรมตรง + adapter suppliers · demand = B2C ของเราเอง + **เชื่อมกับ platform ที่มีฐานลูกค้าอยู่แล้ว (B2B2C)** · คำถาม: feature อะไรแก้ pain ของลูกค้าที่เจอกับ OTA เจ้าตลาด โดยเฉพาะนักท่องเที่ยวเอเชีย
>
> วิธีคิด: Product Trio (PM / Designer / Engineer) อย่างละ 5 ไอเดีย → คัด Top 5 เข้า docs V2

## Pain เพิ่มเติมของนักท่องเที่ยวเอเชีย (นอกเหนือ 20 ข้อเดิมใน PRD §3)

| # | Pain เฉพาะนักท่องเที่ยวต่างชาติในไทย/เอเชีย |
|---|------------------------------------------------|
| AP-1 | เนื้อหาแปลเครื่องอ่านไม่รู้เรื่อง รีวิวเป็นภาษาที่อ่านไม่ออก |
| AP-2 | จ่ายด้วยวิธีที่ใช้ที่บ้านไม่ได้ (Alipay/UnionPay/JCB/PayNow) — Trip.com ชนะคนจีนด้วยเรื่องนี้ |
| AP-3 | ถึงหน้า front desk แล้วสื่อสารไม่ได้ — voucher ภาษาอังกฤษ พนักงานอ่านไทย ลูกค้าอ่านจีน |
| AP-4 | ติดต่อโรงแรม/operator ไม่ได้เพราะกำแพงภาษา (โทรไปก็คุยไม่รู้เรื่อง) |
| AP-5 | ไม่มีเน็ตระหว่างเดินทาง — voucher/QR เปิดไม่ขึ้น |
| AP-6 | จุดนัดพบทัวร์อธิบายเป็นภาษาถิ่น หาไม่เจอ |
| AP-7 | ตัวกรองเฉพาะวัฒนธรรม (halal, มังสวิรัติ, ห้องครอบครัวใหญ่) หายาก |

## มุมที่ 1 — Product Manager (คุณค่าธุรกิจ/กลยุทธ์)

| # | ไอเดีย | สาระ |
|---|--------|-------|
| PM-1 | **Channel Partner API (B2B2C Booking Rail)** | ให้ platform ที่มีลูกค้าอยู่แล้ว (แอปธนาคาร, สายการบิน, loyalty program, super-app) ฝัง inventory ของเราผ่าน API — แก้ปัญหา CAC เชิงโครงสร้าง: ลูกค้าของเขา + ของของเรา |
| PM-2 | **Per-channel Pricing + Co-brand Voucher** | Markup engine มีมิติ "channel" (โครงสร้าง customer group เดิมรองรับแล้ว) — partner ตั้งราคา/โปรต่างกันได้ + voucher ติดแบรนด์ร่วม |
| PM-3 | **Direct Hotel Fast-Track ("ขึ้นระบบใน 48 ชม.")** | ทีมเรา key ให้ก่อน + extranet-lite ให้โรงแรมจัดการเองภายหลัง — จุดขายกับโรงแรม: take rate ต่ำกว่า OTA เดิม + ไม่บังคับ rate parity |
| PM-4 | **Corridor Launch Kit** | เปิดตลาดทีละ "ระเบียงนักท่องเที่ยว": จีน (zh-CN + Alipay/UnionPay), ญี่ปุ่น (ja + JCB), เกาหลี (ko) — ภาษา+จ่ายเงิน+คอนเทนต์+ซัพพอร์ตครบเป็นชุด ไม่หว่านทีละชิ้น |
| PM-5 | **Asia Trust Standard (KPI สาธารณะ)** | เปิดเผย anti-pain KPIs ต่อสาธารณะรายภาษา (อัตราราคาเปลี่ยน, วันคืนเงิน) — เจ้าตลาดเลียนแบบไม่ได้เพราะโมเดลรายได้เขาพึ่งความคลุมเครือ |

## มุมที่ 2 — Product Designer (ประสบการณ์/ความเชื่อใจ)

| # | ไอเดีย | สาระ |
|---|--------|-------|
| DS-1 | **Native-language Everything** | ไม่ใช่แค่แปล UI: นโยบายยกเลิก render จากโครงสร้างข้อมูล (BR-CXL-01) เป็นภาษาผู้ใช้แบบแม่นยำ, รีวิวแปลอัตโนมัติ+กดดูต้นฉบับ, ราคา/วันที่ตาม locale |
| DS-2 | **Hotel Communication Card ("ยื่นให้พนักงานดู")** | การ์ดใบเดียว 2 ภาษาเคียงกัน (ภาษาผู้ใช้ + ไทย): เลขจอง, ชื่อ, ห้อง, วันที่, คำขอพิเศษ — แตะเดียวจาก voucher, ใช้ได้ offline — ฆ่า pain AP-3 ตรงๆ |
| DS-3 | **Language-aware Support Routing** | จุดเข้า support ต่อตลาด (LINE สำหรับไทย, WeChat/อีเมลจีน, WhatsApp) + คิวคนตามภาษา + SLA ตอบ |
| DS-4 | **Meeting Point Wayfinding** | จุดนัดพบทัวร์: รูปถ่ายจริง 3 มุม + คำอธิบายหลายภาษา + ปุ่มเปิดแผนที่ + ข้อความ "ถามคนแถวนั้น" ภาษาไทยให้ยื่นดู (ต่อยอด F-TUR-01) |
| DS-5 | **Offline Voucher Wallet (PWA)** | กระเป๋า voucher เปิดได้ไม่มีเน็ต: QR, การ์ดสื่อสาร, เบอร์ฉุกเฉิน — นักท่องเที่ยวไม่มี roaming คือเคสปกติ ไม่ใช่ edge case |

## มุมที่ 3 — Software Engineer (ความเป็นไปได้/ความได้เปรียบทางเทคนิค)

| # | ไอเดีย | สาระ |
|---|--------|-------|
| EN-1 | **Structured-content i18n Pipeline** | เพราะ policy/facility/itinerary เป็นข้อมูลโครงสร้าง (ไม่ใช่ free text) → render N ภาษาได้แบบ deterministic แทบไม่มีต้นทุนเพิ่มต่อภาษา; MT เฉพาะ prose + คิว human review (ต่อยอด F-ADM-06) — เจ้าตลาดทำตามยากเพราะคอนเทนต์เขาเป็น text ปนกันหมด |
| EN-2 | **Channel API = REST contract เดิม** | ADR-08 (contract-first OpenAPI) จ่ายผลตอบแทน: partner ใช้ API ชุดเดียวกับ frontend เรา + partner key, scoped rate limit, idempotency ต่อ channel, webhook แจ้งสถานะ booking เข้า ระบบ partner |
| EN-3 | **Payment-method Abstraction ต่อตลาด** | ADR-04 ขยาย: Alipay+/UnionPay/JCB เพิ่มเป็น method ใหม่ใต้ PSP abstraction โดย core ไม่เปลี่ยน + eligibility ตาม locale/บัตร |
| EN-4 | **Locale-aware Search** | Meilisearch หลาย index ต่อภาษา + alias dictionary เป็นข้อมูล ("清迈"→เชียงใหม่, "チェンマイ"→เชียงใหม่) — ค้นชื่อสถานที่ไทยด้วยภาษาตัวเองได้ |
| EN-5 | **Channel Attribution บน rails ของ Affiliate** | attribution + append-only ledger ของ F-AFF ใช้ซ้ำกับ channel partner ได้ทั้งดุ้น (เปลี่ยนแค่ party type + เงื่อนไขจ่าย) — B2B2C revenue share ไม่ต้องสร้างระบบเงินใหม่ |

## 🏆 Top 5 ที่คัดเข้า Docs V2

| อันดับ | ไอเดีย (รวมจาก) | ทำไมถูกเลือก | สมมติฐานที่ต้อง validate | เข้า docs ที่ |
|--------|------------------|----------------|----------------------------|----------------|
| 1 | **Channel Partner Platform** (PM-1 + EN-2 + EN-5 + PM-2) | หัวใจของ positioning ใหม่ — แก้ CAC เชิงโครงสร้าง และ leverage สถาปัตยกรรมเดิมเกือบทั้งหมด (REST contract + ledger + markup dimension) — effort ต่ำผิดคาดเมื่อเทียบ impact | มี partner 2–3 รายยอมเซ็น LOI ภายใน 6 เดือน · โมเดลแบ่งรายได้ที่ partner ยอมรับ (จาก markup ไม่ใช่ fee คงที่) · ทีม BD มีคนทำ | PRD §16 (F-CHN), ADR-16, BR-CHN |
| 2 | **Structured-content Multi-language** (EN-1 + DS-1) | ทำให้คำว่า "รองรับหลายภาษา" เป็นความได้เปรียบจริงไม่ใช่ checkbox — ภาษาที่ N มีต้นทุนเกือบศูนย์เพราะออกแบบข้อมูลถูกตั้งแต่ต้น | คุณภาพ MT+review ระดับใช้งานจริงต่อภาษา · มีคน review ภาษาเป้าหมาย (จ้าง freelance ได้) | F-CORE-13 V2, F-ADM-06 V2, ADR-06 V2 |
| 3 | **Bilingual Voucher + Communication Card** (DS-2 + ส่วนหนึ่ง DS-5) | Impact/effort ดีที่สุดในลิสต์ — แก้ pain ที่เจ็บที่สุดของ inbound (AP-3) ด้วยการ render ข้อมูลที่มีอยู่แล้วเป็น 2 ภาษา + offline cache | โรงแรมไทยยอมรับการ์ดรูปแบบนี้ (ทดสอบกับโรงแรมนำร่อง 5 แห่ง) | F-CORE-08 V2 (+ การ์ด), UX §5 |
| 4 | **Direct Hotel Fast-Track + Extranet-lite เลื่อนขึ้น V1** (PM-3) | Xcaliber ออกจาก scope → supply ตรงคือเส้นเลือดใหม่ — และ extranet-lite คือ scaling lever ที่ทำให้ supply โตโดย headcount ไม่โต | โรงแรมอิสระยอม onboard โดยไม่มีแบรนด์ใหญ่การันตี (pilot 20 แห่ง 3 จังหวัด) · 48 ชม. ทำได้จริงเชิง ops | PRD §4 V2, F-EXT ใหม่ (V1), doc 04 Part B V2 |
| 5 | **Corridor Payment Methods** (EN-3 + PM-4) | นักท่องเที่ยวเอเชียเลือก OTA จากวิธีจ่ายเงินพอๆ กับราคา — ไม่มี Alipay/UnionPay = ไม่ต้องคุยตลาดจีน | PSP ไทย (Opn/2C2P) ให้ method เหล่านี้ได้จริงในเงื่อนไขที่รับได้ (ผูก OQ-07) | F-CORE-07 V2, doc 05 §4 |

**ไอเดียที่จงใจยังไม่เอา (บันทึกไว้ไม่ให้หาย):** PM-5 Asia Trust Standard (ทำหลังมี data จริง ≥ 6 เดือน — ตอนนี้เป็นคำสัญญาเปล่า), DS-3 Support routing หลายภาษา (รอ corridor ที่ 2 เปิดจริง), DS-4 Wayfinding รูปถ่าย (V2 — เพิ่ม ops ถ่ายรูปทุกจุด), EN-4 Locale search aliases (เริ่มเป็น data table เปล่าๆ ใน V1 เติมทีหลังได้ ไม่ต้องเป็น feature)
