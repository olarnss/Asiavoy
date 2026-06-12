---
version: 2.0.0
status: Draft
last_updated: 2026-06-12
depends_on: [README.md, 01-PRD.md, 03-ARCHITECTURE.md]
---

# 04 — Supplier Integration Spec — Asiavoy

> สามส่วน: **Part A** = Adapter Contract (interface ศักดิ์สิทธิ์ที่ supply ทุกแหล่งต้อง implement) · **Part B (V2)** = Direct Supply Onboarding (โรงแรม/operator สัญญาตรง — supply หลักตาม D-12) + Supplier Engagement Checklist กลางสำหรับ supplier ภายนอกทุกราย · **Part C** = จุดยืนเรื่อง supply ทัวร์
>
> หลักการจาก ADR-01/D-07: booking module รู้จักแค่ canonical model — **ไม่มีโค้ดส่วนไหนของระบบรู้จัก supplier รายใดเป็นการเฉพาะ** นอกจาก adapter ของรายนั้นเอง
>
> **V2 (2026-06-12):** Xcaliber ถูกตัดออกจาก scope (D-12) — เนื้อหาการเจรจา Xcaliber เดิมถูกแทนที่ด้วย checklist กลาง (B2 ใช้ได้กับทุกราย) + สเปก Direct Hotel Fast-Track (B1)

---

# Part A — Canonical Adapter Contract

## A1. Canonical Domain Model

ทุก adapter แปลงข้อมูล supplier → โครงสร้างนี้ (ทิศทางเดียว — โครงสร้างของ supplier ห้ามรั่วออกนอก adapter)

| Type | Fields หลัก | หมายเหตุ |
|------|--------------|----------|
| `SupplierProperty` | `supplierKey`, `externalId`, `name{th,en}`, `starRating`, `geo{lat,lng}`, `address`, `destinationCode`, `amenityCodes[]`, `images[]`, `checkInOut`, `localTz`, `policies` | `externalId` = ID ฝั่ง supplier · `localTz` จำเป็นต่อ P-16 |
| `SupplierRoomType` | `externalId`, `propertyExternalId`, `name{th,en}`, `bedConfig`, `maxOccupancy{adults,children}`, `sizeSqm?`, `images[]` | |
| `SupplierRatePlan` | `externalId`, `roomTypeExternalId`, `mealPlan` (RO/BB/HB), `refundable`, `cancellationTiers[]`, `payNow`, `inclusions[]` | `cancellationTiers` ตามโครง BR-CXL-01: `{beforeHours, refundPct}[]` |
| `SupplierTourProduct` | `externalId`, `name{th,en}`, `destinationCode`, `durationHours`, `itinerary[]`, `includes[]/excludes[]`, `meetingPoint{name,geo,mapUrl,photo?}`, `pickupZones[]`, `paxTiers[]`, `confirmMode` (instant/on_request), `onRequestSlaHours?`, `cutoffHours`, `operatorLicenseNo` | `paxTiers`: `{tier, ageMin, ageMax, label}` (P-20) · `operatorLicenseNo` ตาม C-LIC-05 |
| `Availability` | `date`, `unitsLeft?`, `status` (open/closed/stop_sell) | `unitsLeft` ใส่เมื่อ supplier บอกจริงเท่านั้น (BR-ALT-04) |
| `NetPrice` | `amountSatang`, `currency`, `inclusions` (ภาษีฝั่ง supplier รวมหรือยัง), `validUntil?` | currency อาจไม่ใช่ THB (supplier ต่างชาติ) — แปลงที่ pricing module พร้อม snapshot rate |
| `QuoteResult` | `supplierQuoteRef?`, `netPrice`, `availability: confirmed`, `cancellationTiers[]`, `expiresAt`, `priceChanged: boolean`, `previousNetPrice?` | หัวใจ F-CORE-06 |
| `ConfirmResult` | `supplierBookingRef`, `status` (confirmed/pending/failed), `confirmedAt?`, `hotelConfirmationNo?`, `raw` | `hotelConfirmationNo` = เลขที่ลูกค้าใช้อ้างกับโรงแรม (P-15) |
| `CancellationQuote` | `refundableSatang`, `feeSatang`, `deadlineTier`, `validUntil` | คำนวณจาก tier ณ เวลาเรียก |

## A2. Operations Interface

```typescript
interface SupplierAdapter {
  readonly key: string;                       // 'direct-inventory' | 'mock' | '{supplier-key}' ...
  readonly capabilities: SupplierCapabilities; // A3

  // -- Content & discovery (batch/sync ได้ ไม่อยู่บน hot path) --
  listProperties(cursor?: string): Promise<Page<SupplierProperty>>;
  listTourProducts(cursor?: string): Promise<Page<SupplierTourProduct>>;
  getContent(refs: ExternalRef[]): Promise<(SupplierProperty | SupplierTourProduct)[]>;

  // -- Availability & pricing (hot path — timeout budget A4) --
  searchHotelAvail(q: { propertyIds?: string[]; destinationCode?: string;
    checkIn: ISODate; checkOut: ISODate; rooms: OccupancyReq[] }): Promise<HotelAvailResult[]>;
  searchTourAvail(q: { productIds?: string[]; destinationCode?: string;
    dateFrom: ISODate; dateTo: ISODate; pax: PaxCount }): Promise<TourAvailResult[]>;

  // -- Booking funnel --
  createQuote(req: { items: QuoteItem[] }): Promise<QuoteResult>;          // = revalidation สด
  createHold?(req: { quoteRef: string }): Promise<{ holdRef: string; expiresAt: ISODateTime }>;
  confirmBooking(req: {
    idempotencyKey: string;                    // บังคับ — invariant #3 (ADR-03)
    quoteRef: string; holdRef?: string;
    guests: GuestName[];                       // ชื่อโรมัน (C-LOC-05)
    specialRequests?: string;
    contact: { phone: string; email: string };
  }): Promise<ConfirmResult>;
  getBookingStatus(supplierBookingRef: string): Promise<BookingStatusResult>; // ใช้โดย watchdog + on-request polling
  getCancellationQuote(supplierBookingRef: string): Promise<CancellationQuote>;
  cancelBooking(req: { idempotencyKey: string; supplierBookingRef: string;
    reason?: string }): Promise<{ status: 'cancelled' | 'pending' | 'failed' }>;

  healthCheck(): Promise<{ ok: boolean; latencyMs: number }>;              // F-ADM-02
}
```

**สัญญาเชิงพฤติกรรม (ทุก adapter ต้องรักษา):**
1. `createQuote` คือการเช็คสด — ผลต้องสะท้อนราคา/ห้องว่าง ณ วินาทีนั้น ห้ามตอบจาก cache ภายใน adapter
2. `confirmBooking` ด้วย `idempotencyKey` เดิม = ผลเดิม (ห้ามจองซ้ำ) — ถ้า supplier ไม่มี idempotency ฝั่งเขา adapter ต้อง dedupe เองผ่านตาราง `supplier_requests`
3. ทุก operation โยน `SupplierError` ตาม taxonomy A4 เท่านั้น — ห้าม throw error ดิบ
4. ทุก request/response ดิบ log ลง `supplier_requests` (JSONB) — debug ได้โดยไม่ต้องเดา

## A3. Capability Flags

| Flag | ความหมาย | ผลต่อ booking flow |
|------|-----------|---------------------|
| `verticals: ('hotel'\|'tour')[]` | ขายอะไรได้ | กำหนด module ที่เรียกใช้ |
| `liveAvailability: boolean` | เช็คห้องว่างสดได้ | false = ใช้ availability sync รายวัน + เสี่ยง sold-out สูงขึ้น (F-CORE-17 รับ) |
| `supportsHold: boolean` (+`holdMinutes`) | ล็อกห้องก่อนจ่ายได้ | true = hold ระหว่าง checkout (BR-ALT-03) · false = ข้าม ไป confirm เลย |
| `instantConfirm: boolean` | ยืนยันได้ทันที | false = on-request flow (F-TUR-04) + SLA watchdog |
| `supportsWebhooks: boolean` | push สถานะ/availability | false = poll `getBookingStatus` ตาม schedule |
| `cancellationViaApi: boolean` | ยกเลิกผ่าน API ได้ | false = สร้าง ops task ใน F-ADM-03 แทน (manual) |
| `ratesAreNet: boolean` | ราคาเป็น Net Rate | false (commissionable) = pricing module คิด markup จากส่วนลด commission แทน (A-01) |
| `contentLanguages: string[]` | ภาษา content ที่มี | ขาด th หรือ en → เข้าคิวแปล F-ADM-06 |
| `maxLeadDays`, `maxLOS` | จองล่วงหน้า/พักได้สูงสุด | validate ที่ search form |

## A4. Error Taxonomy + Timeout/Retry Budget

**Error codes (adapter โยนได้แค่นี้ — FE map เป็น microcopy ตาม UX §5):**

| Code | ความหมาย | Retry? | พฤติกรรม booking flow |
|------|-----------|--------|------------------------|
| `SOLD_OUT` | ห้อง/รอบหมด | ❌ | Sold-out recovery (F-CORE-17) |
| `PRICE_CHANGED` | ราคา quote ≠ ตอนค้น | ❌ | Consent screen (F-CORE-06) |
| `RATE_NOT_AVAILABLE` | rate plan หาย/ปิดขาย | ❌ | เสนอ rate อื่นของห้องเดิม |
| `INVALID_REQUEST` | payload ผิด (บั๊กเรา) | ❌ | 500 + Sentry — ห้ามโทษลูกค้า |
| `SUPPLIER_TIMEOUT` | เกิน timeout budget | ✅ (idempotent ops) | retry ตาม budget → degrade |
| `SUPPLIER_ERROR` | 5xx/พังฝั่งโน้น | ✅ | เหมือน timeout + นับเข้า circuit breaker |
| `SUPPLIER_MAINTENANCE` | ปิดปรับปรุงประกาศ | ❌ | ตัดออกจากผลค้นหาชั่วคราว + ป้าย cache |
| `DUPLICATE_REQUEST` | idempotency key ชน payload ต่าง | ❌ | บั๊กเรา — alert ทันที |
| `CANCELLATION_NOT_ALLOWED` | เกินเงื่อนไข | ❌ | แสดงเงื่อนไข + เส้นทาง F-ADM-04 |
| `AUTH_FAILED` | credentials หมดอายุ | ❌ | circuit เปิด + alert P0 (ทั้ง supplier ใช้ไม่ได้) |
| `RATE_LIMITED` | โดนจำกัดโควต้าเรียก | ✅ backoff | ลด fan-out + เพิ่ม cache TTL ชั่วคราว |

**Budget ต่อ operation (เริ่มต้น — tune จากข้อมูลจริง):**

| Operation | Timeout | Retries (backoff) | Idempotent? |
|-----------|---------|--------------------|-------------|
| searchAvail | 5s | 1 (ทันที) | ✓ |
| getContent / list* | 15s | 2 | ✓ |
| createQuote | 8s | 1 | ✓ (อ่านสด) |
| createHold | 10s | 0 — ถ้าพังถือว่าไม่มี hold ไปต่อแบบ no-hold | ✗ |
| **confirmBooking** | **30s** | **3 (5s/30s/120s — ผ่าน BullMQ)** | **✓ ด้วย key** |
| getBookingStatus | 10s | 3 | ✓ |
| cancelBooking | 30s | 3 | ✓ ด้วย key |

## A5. Content & Availability Sync

- **Static content** (โรงแรม/ทัวร์/รูป/นโยบาย): sync รายคืน (`listProperties` + `listTourProducts` ทั้งชุด, upsert ตาม `externalId`) → diff → invalidate CDN + reindex Meilisearch · content ที่ขาด th/en เข้าคิวแปล
- **Availability**: ถ้า `liveAvailability` → ไม่ sync, เช็คสดตอน search/quote ตาม cache policy ADR-02 · ถ้าไม่ → sync calendar รายวัน + ติดป้ายความสดของข้อมูลใน UI
- **Webhook** (เมื่อมี): availability change → invalidate cache ตรงเป้า · booking status change → จับเข้า state machine ทันที (เร็วกว่า polling)
- Property ที่หายไปจาก feed: soft-delete (หยุดขาย เก็บประวัติ booking) — ห้าม hard delete

## A6. Mock Supplier Adapter (implement ตัวแรก — บังคับ)

**เหตุ:** supply ภายนอกยังไม่มีใน MVP (D-12 — supply จริงคือ DirectInventoryAdapter) — Mock คือเครื่องมือทดสอบ failure scenarios ที่ DirectInventory ทำให้เกิดไม่ได้ (timeout, supplier ล่ม, ราคา drift จากระบบภายนอก) ใช้ใน staging + e2e ถาวร แม้มี supplier ภายนอกจริงแล้ว

- **Dataset กำหนดตายตัว (seed คงที่):** โรงแรม ~25 แห่ง (ภูเก็ต 10, เชียงใหม่ 8, กทม./พัทยา 7 — คละดาว/ราคา/นโยบาย) + ทัวร์ ~15 โปรแกรม (เกาะ/เดินป่า/city tour — คละ instant/on-request, pax tiers) — ราคาผันตามวัน (สูตร deterministic จากวันที่) เพื่อทดสอบ season markup
- **Fault injection ผ่าน external ID พิเศษ:**

| ID | พฤติกรรม | ใช้ทดสอบ |
|----|-----------|-----------|
| `MOCK-TIMEOUT` | ทุก op ค้างเกิน timeout | budget + circuit breaker |
| `MOCK-SLOW` | ตอบช้า 4-7s สุ่ม (ใน budget) | skeleton UX (NFR-02) |
| `MOCK-PRICE-DRIFT` | quote คืนราคา +10% จากที่ค้น | F-CORE-06 consent screen |
| `MOCK-SOLDOUT-ON-QUOTE` | ค้นเจอ แต่ quote = SOLD_OUT | sold-out recovery |
| `MOCK-FAIL-CONFIRM-2X` | confirm พัง 2 ครั้งแรก สำเร็จครั้ง 3 | retry/backoff + idempotency |
| `MOCK-FAIL-CONFIRM-ALWAYS` | confirm พังตลอด | saga → OPS_REVIEW → auto-refund ครบวง |
| `MOCK-ONREQ-{n}H` | on-request ยืนยันหลัง n ชม. (0 = ไม่ยืนยันเลย) | F-TUR-04 SLA watchdog |
| `MOCK-CANCEL-FAIL` | cancelBooking พัง | BR-CXL-05 ops path |

- ENV `MOCK_GLOBAL_LATENCY_MS`, `MOCK_ERROR_RATE` สำหรับ chaos เบาๆ ทั้ง adapter
- Mock ต้องผ่าน conformance checklist A7 ครบ 100% — เป็น reference implementation

## A7. Adapter Conformance Checklist (ทุก adapter ใหม่ต้องผ่านก่อนขึ้น prod)

1. ☐ Quote สดเสมอ (พิสูจน์: เปลี่ยนราคาฝั่ง supplier sandbox แล้ว quote เห็นทันที)
2. ☐ Confirm ด้วย key เดิมซ้ำ 3 ครั้ง = booking เดียว ผลเดิม
3. ☐ Confirm timeout แล้ว retry → ไม่เกิด booking ซ้ำ (เช็คผ่าน getBookingStatus)
4. ☐ ทุก error ออกเป็น taxonomy code ถูกตัว (ทดสอบครบทุก code ที่ supplier ทำให้เกิดได้)
5. ☐ Cancellation tiers แปลงถูก (เทียบ render ภาษาคนกับเอกสาร supplier)
6. ☐ ชื่อโรมัน + special requests ไปถึง supplier ครบ (เช็คใน extranet/sandbox ฝั่งโน้น)
7. ☐ `hotelConfirmationNo` ได้ค่าจริงและโชว์บน voucher
8. ☐ Timezone ของ property ถูก (deadline ยกเลิกตรงกับเวลาท้องถิ่น)
9. ☐ Raw payload ลง `supplier_requests` ทุก call
10. ☐ Circuit breaker เปิด/ปิดถูกตาม error rate + แสดงใน F-ADM-02
11. ☐ Content sync รายคืน idempotent (รันซ้ำไม่ duplicate)
12. ☐ Load: 50 quote พร้อมกันไม่เกิน budget + ไม่ชน rate limit ฝั่ง supplier

---

# Part B — Direct Supply Onboarding + Supplier Engagement (V2)

## B1. Direct Hotel/Operator Fast-Track Onboarding ("ขึ้นระบบใน 48 ชม.")

**Supply หลักของ Asiavoy (D-12):** สัญญาตรงกับโรงแรม/operator — เป้านำร่อง 20 โรงแรม + 10 ทัวร์ ใน 3 จังหวัด (OQ-11, A-02) · จุดขายกับ supplier: **take rate ต่ำกว่า OTA เจ้าตลาด (8–15% vs 15–25%) + ไม่บังคับ rate parity + เข้าถึงนักท่องเที่ยวหลายภาษา + จ่ายตรงเวลา**

**SOP 48 ชั่วโมง (วัดเป็น M-15):**

| ขั้น | งาน | ใคร | เวลา |
|------|------|------|------|
| 1 | BD ปิดดีล: เงื่อนไข net rate, ประเภทห้อง/ทัวร์ที่ขาย, นโยบายยกเลิก, เครดิตเทอม — ใช้สัญญามาตรฐาน (template เดียว แก้เฉพาะตาราง rate) | BD | วันที่ 0 |
| 2 | เก็บข้อมูล: รูป (มาตรฐานขั้นต่ำ 10 รูป/property), ข้อมูลห้อง/รอบ, สิ่งอำนวยความสะดวก, นโยบาย, ชื่อ-เลขใบอนุญาต (operator — C-LIC-05), ข้อมูลธนาคารสำหรับ settlement | BD + supplier | วันที่ 0–1 |
| 3 | Key เข้าระบบผ่าน F-ADM-07 (โครงสร้าง canonical ตาม Part A1 — บังคับครบทุก field ที่ UI ต้องใช้) | ทีม content | วันที่ 1 |
| 4 | QA: ตรวจราคา/นโยบาย render ถูกทุกภาษาที่เปิด, ทดสอบจองจริง 1 รายการ (test booking + ยกเลิก), เช็คเบอร์ติดต่อโรงแรมรับสายจริง | ทีม ops | วันที่ 2 |
| 5 | เปิดขาย + ส่ง welcome kit ให้ supplier (วิธีรับ booking, ช่องทางติดต่อ ops, กำหนดการเชิญเข้า Extranet-lite) | ops | วันที่ 2 |

**หลัง V1:** supplier ที่ active ได้รับเชิญเข้า **Extranet-lite (F-EXT)** — แก้ราคา/ห้องว่าง/ปิดขายเอง → ความสดของข้อมูลไม่พึ่งทีมเรา (แก้ความเสี่ยง A-01) · ทุก product ของ direct supply ถูกอ่านผ่าน `DirectInventoryAdapter` (Part C สถาปัตยกรรม) — booking module ไม่รู้ความต่างจาก supplier ภายนอก

<details><summary>📜 บันทึกประวัติศาสตร์: Xcaliber (ตัดออกจาก scope — D-12, 2026-06-12)</summary>

V1 ของเอกสารนี้วาง Xcaliber (The Direct Booking Company — SaaS โรงแรม 1,000+ แห่ง) เป็น supplier candidate หลัก แต่ brochure 25 หน้าที่ได้รับไม่มีเนื้อหา distribution API สำหรับ OTA เลย (โมเดลธุรกิจของเขาคือช่วยโรงแรม*ลด*การพึ่ง OTA) และดีลไม่มีความคืบหน้า — จึงตัดออกเพื่อกันความสับสน · ถ้าดีลฟื้นในอนาคต: ใช้ B2 checklist ประเมินเหมือน supplier ภายนอกรายอื่นทุกประการ ไฟล์ `Xcaliber_2026.pdf` เก็บไว้ที่ root เป็นข้อมูลอ้างอิง

</details>

## B2. Supplier Engagement Checklist (ใช้กับ supplier ภายนอก**ทุกราย** — bedbank, channel manager, aggregator)

**Technical**
- [ ] มี Distribution/Affiliate API สำหรับดึง availability + จองไหม? สถานะ: production / beta / ต้องสร้างใหม่?
- [ ] เอกสาร API + Postman collection / OpenAPI spec?
- [ ] Sandbox + โรงแรมทดสอบ + test credentials?
- [ ] Auth แบบไหน (API key / OAuth)? Rate limits?
- [ ] เช็คห้องว่าง real-time ได้ไหม หรือ batch/cache เท่านั้น? (capability: `liveAvailability`)
- [ ] รองรับ hold ก่อนจ่ายไหม? นานเท่าไร? (capability: `supportsHold`)
- [ ] Confirm เป็น instant หรือมี on-request? (capability: `instantConfirm`)
- [ ] Webhook แจ้งสถานะ booking / availability change? (capability: `supportsWebhooks`)
- [ ] ยกเลิกผ่าน API ได้ไหม? (capability: `cancellationViaApi`)
- [ ] SLA uptime + ช่องทาง escalate ตอน API ล่ม?

**Commercial**
- [ ] โมเดลราคา: **Net rate ให้เรา markup เอง** หรือ commission บนราคาขาย? (กระทบ `ratesAreNet` + OQ-05)
- [ ] เงื่อนไขชำระ: prepay / credit line / วางมัดจำ? รอบ settlement?
- [ ] Rate parity: ห้ามขายต่ำกว่าราคา direct ของโรงแรมไหม? (→ BR-MKP-04)
- [ ] Allotment เฉพาะของเราได้ไหม หรือ free-sale อย่างเดียว?
- [ ] โรงแรมเลือก opt-in เข้าช่องทางเราเป็นรายแห่ง หรือเปิดทั้ง network?
- [ ] ค่าธรรมเนียม integration / minimum volume commitment?

**Content & Legal**
- [ ] License รูป/คำบรรยายโรงแรม ใช้บนแพลตฟอร์ม+โฆษณาเราได้? มีทั้ง TH/EN?
- [ ] PDPA: Data Processing Agreement สำหรับข้อมูลผู้เข้าพักที่เราส่งให้ (C-PDPA-05)
- [ ] ใครรับผิดชอบกรณี overbooking/relocation? มาตรฐานชดเชย?
- [ ] กระบวนการแก้ไข booking (เปลี่ยนวัน/ชื่อ) ทำผ่านไหน?

**คำถามปิดดีล (เมื่อคุยกับ supplier ภายนอกราย ใหม่):** API พร้อมแค่ไหน (production/beta)? เริ่ม pilot โรงแรมจำนวนจำกัดก่อนได้ไหม? เงื่อนไข volume commitment ต่อรองได้เมื่อเราพิสูจน์ demand แล้วหรือไม่?

## B3. ทางเลือก Supply เสริม (เมื่อ demand โตเกิน direct contract — V1+)

> V2 กลับลำดับจากเดิม: **direct contract คือ supply หลัก ไม่ใช่ fallback** (D-12) — ตารางนี้คือทางเลือก "เติมความกว้าง" เมื่อลูกค้าค้นหาแล้วไม่เจอของใน inventory เรา

| ทางเลือก | รูปแบบ | ข้อดี/ข้อเสีย |
|-----------|--------|----------------|
| **Direct contract + Extranet-lite (หลัก — ทำอยู่แล้ว)** | โรงแรม/operator key ผ่าน F-ADM-07 → จัดการเองผ่าน F-EXT | ✓ ไม่พึ่งใคร, margin ดีสุด, ความสัมพันธ์เป็น asset · ✗ scale ด้วย BD — Extranet-lite ช่วยให้ marginal cost ต่อแห่งต่ำลงเรื่อยๆ |
| Bedbank สากล (Hotelbeds-class) | API มาตรฐานอุตสาหกรรม, net rate | ✓ เติม inventory เร็วเป็นพันแห่ง · ✗ แข่งราคายาก (ทุก OTA เข้าถึงได้), volume commit — ใช้เป็น filler เฉพาะ destination ที่ direct ยังบาง |
| Channel manager ecosystem (SiteMinder-class) | ต่อผ่าน distribution program | ✓ เข้าถึงโรงแรมอิสระจำนวนมากผ่าน integration เดียว · ✗ ต้องผ่านการ approve ต่อราย + คุณภาพ content แกว่ง |
| Bedbank ภูมิภาค SEA | คล้าย bedbank แต่ rate ไทยลึกกว่า | ✓ ราคาแข่งได้ในไทย · ✗ คุณภาพ API แกว่ง — ใช้ conformance A7 คัด |

**กลยุทธ์ V2:** DirectInventoryAdapter (supply จริง) + Mock (test) ใน MVP → V1: ประเมิน supplier ภายนอกรายแรกด้วย B2 checklist เมื่อ demand เริ่มชนเพดาน inventory — **ทุกราย ต้องผ่าน conformance A7 ก่อนขึ้น prod ไม่มีข้อยกเว้น**

---

# Part C — Tours Supply (จุดยืน MVP)

**ตัวเลือกที่ประเมิน:**

| | A. Direct contract + จัดการเองใน admin | B. Tour aggregator API (GlobalTix/BeMyGuest-class) | C. Hybrid |
|---|---|---|---|
| Time to market | ✓ เร็วสุด (F-ADM-07 คือ supply tool ทั้งชุด) | ✗ ต่อ API + ดีลพาณิชย์ | กลาง |
| Margin | ✓ ดีสุด (คุยตรง operator) | ✗ บาง (ผ่านคนกลางอีกชั้น) | กลาง |
| ความลึก local (ทัวร์ไทยแท้ๆ) | ✓ คัดเองได้คุณภาพ | ✗ catalog เน้น attraction สากล | ✓ |
| Scale | ✗ โตช้า ต้องทีม BD | ✓ เปิดสวิตช์ได้เป็นพัน | ✓ |
| ตรงกับ positioning (คัดของดี ไม่ใช่เยอะสุด) | ✓✓ | ✗ | ✓ |

**🎯 จุดยืน: เริ่มด้วย A** — ทำสัญญาตรงกับ operator ที่มีใบอนุญาต (เก็บ `operatorLicenseNo` — C-LIC-05) ใน 3 พื้นที่นำร่อง: ภูเก็ต / เชียงใหม่ / กทม.-พัทยา เป้า ≥ 10 โปรแกรมคุณภาพก่อน launch (A-02) → B กลับมาพิจารณาเมื่อ demand ชัดและต้องการความกว้าง (V1+)

**สถาปัตยกรรมที่ทำให้ A สวย:** inventory ที่ key ผ่าน F-ADM-07 ถูกห่อด้วย **`DirectInventoryAdapter` ที่ implement `SupplierAdapter` interface เดียวกัน (A2) ทุกประการ** — อ่านจาก DB เราเองแทน HTTP · ผลคือ booking module เดินเส้นเดียวกัน 100% ไม่ว่า supply มาจาก API ภายนอกหรือมือเรา key เอง → วันที่เพิ่ม aggregator (B) ก็แค่ adapter ตัวที่ 3 — ไม่มี special case ใน business logic เลย

**On-request flow ของ direct tours:** ลูกค้าจ่าย → ระบบแจ้ง operator (LINE Notify/email — operator ไทยตัวจริงไม่เช็ค dashboard) → operator ตอบใน F-ADM-03 (หรือทีม ops key แทนจากการโทร) → SLA default 4 ชม. (config ต่อ product, `MOCK-ONREQ` ทดสอบ) → เกิน SLA = auto-refund (F-TUR-04)
