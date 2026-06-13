---
version: 3.1.0
status: Draft
last_updated: 2026-06-13
depends_on: [README.md, 01-PRD.md, 03-ARCHITECTURE.md]
---

# 04 — Supplier Integration Spec — Asiavoy

> สี่ส่วน: **Part A** = Adapter Contract (interface ศักดิ์สิทธิ์ที่ supply ทุกแหล่งต้อง implement) · **Part B (V2)** = Direct Supply Onboarding + Supplier Engagement Checklist กลาง · **Part C** = จุดยืนเรื่อง supply ทัวร์ · **Part D (V3)** = จุดยืน supply Transfer/ร้านอาหาร (V2 ของระบบ — D-18) · **(V3.1) Part D2** = Travel Essentials (eSIM/transit) + Wellness
>
> หลักการจาก ADR-01/D-07: booking module รู้จักแค่ canonical model — **ไม่มีโค้ดส่วนไหนของระบบรู้จัก supplier รายใดเป็นการเฉพาะ** นอกจาก adapter ของรายนั้นเอง
>
> **V3.1 (2026-06-13):** B1 เพิ่มเงื่อนไข **settle-on-check-in** (Asiavoy Guarantee — D-21/ADR-22) ในการปิดดีล + welcome kit · B2 commercial checklist เพิ่มข้อ settle timing · Part D2 (eSIM/transit/wellness supply)
>
> **V3 (2026-06-12):** B1 เพิ่มขั้น AI-assisted content (Listing Assistant — F-AI-04 ลดเวลางาน content ใน SOP 48 ชม.) · เพิ่ม Part D (transfer/restaurant) · A1 เพิ่ม canonical types ของ vertical ใหม่ (V2)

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
| **`SupplierTransferProduct` (V3 — ใช้จริง V2)** | `externalId`, `operatorName`, `route{from{geo,name}, to{geo,name}}`, `vehicleClass`, `maxPax`, `maxBags`, `durationEstimateMin`, `confirmMode` (on_request เริ่มต้น), `onRequestSlaHours`, `cancellationTiers[]`, `operatorTransportLicenseNo`, `insuranceRef` | license ตาม **C-TRN-01** — บังคับก่อนขึ้นระบบ (D-18) |
| **`SupplierRestaurantProduct` (V3 — ใช้จริง V2)** | `externalId`, `name{th,en}`, `geo`, `destinationCode`, `cuisineCodes[]`, `sessions[]` (pattern เดียวกับ tour: วันที่+รอบ+ความจุ+cutoff), `voucherType` (table/dining_voucher), `menuHighlights[]`, `dietAttributes[]` (halal/vegetarian/... — AP-7), `cancellationTiers[]` | Session/allotment ภายใน — instant confirm |
| `Availability` | `date`, `unitsLeft?`, `status` (open/closed/stop_sell) | `unitsLeft` ใส่เมื่อ supplier บอกจริงเท่านั้น (BR-ALT-04) |
| `NetPrice` | `amountSatang`, `currency`, `inclusions`, `validUntil?` | แปลงที่ pricing module พร้อม snapshot rate |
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
  // V3 (เปิดใช้ V2 ของระบบ — optional ตาม capability `verticals`):
  listTransferProducts?(cursor?: string): Promise<Page<SupplierTransferProduct>>;
  listRestaurantProducts?(cursor?: string): Promise<Page<SupplierRestaurantProduct>>;
  getContent(refs: ExternalRef[]): Promise<(SupplierProperty | SupplierTourProduct
    | SupplierTransferProduct | SupplierRestaurantProduct)[]>;

  // -- Availability & pricing (hot path — timeout budget A4) --
  searchHotelAvail(q: { propertyIds?: string[]; destinationCode?: string;
    checkIn: ISODate; checkOut: ISODate; rooms: OccupancyReq[] }): Promise<HotelAvailResult[]>;
  searchTourAvail(q: { productIds?: string[]; destinationCode?: string;
    dateFrom: ISODate; dateTo: ISODate; pax: PaxCount }): Promise<TourAvailResult[]>;
  // V3: transfer = quote ตาม route+เวลา · restaurant = session availability (pattern tour)
  searchTransferAvail?(q: { productIds?: string[]; route?: GeoPair;
    at: ISODateTime; pax: PaxCount }): Promise<TransferAvailResult[]>;
  searchRestaurantAvail?(q: { productIds?: string[]; destinationCode?: string;
    date: ISODate; pax: PaxCount }): Promise<RestaurantAvailResult[]>;

  // -- Booking funnel (เหมือนเดิมทุก vertical — canonical) --
  createQuote(req: { items: QuoteItem[] }): Promise<QuoteResult>;          // = revalidation สด
  createHold?(req: { quoteRef: string }): Promise<{ holdRef: string; expiresAt: ISODateTime }>;
  confirmBooking(req: {
    idempotencyKey: string;                    // บังคับ — invariant #3 (ADR-03)
    quoteRef: string; holdRef?: string;
    guests: GuestName[];                       // ชื่อโรมัน (C-LOC-05)
    specialRequests?: string;
    contact: { phone: string; email: string };
  }): Promise<ConfirmResult>;
  getBookingStatus(supplierBookingRef: string): Promise<BookingStatusResult>;
  getCancellationQuote(supplierBookingRef: string): Promise<CancellationQuote>;
  cancelBooking(req: { idempotencyKey: string; supplierBookingRef: string;
    reason?: string }): Promise<{ status: 'cancelled' | 'pending' | 'failed' }>;

  healthCheck(): Promise<{ ok: boolean; latencyMs: number }>;              // F-ADM-02
}
```

**สัญญาเชิงพฤติกรรม (ทุก adapter ต้องรักษา):**
1. `createQuote` คือการเช็คสด — ห้ามตอบจาก cache ภายใน adapter
2. `confirmBooking` ด้วย `idempotencyKey` เดิม = ผลเดิม (ห้ามจองซ้ำ)
3. ทุก operation โยน `SupplierError` ตาม taxonomy A4 เท่านั้น
4. ทุก request/response ดิบ log ลง `supplier_requests` (JSONB)

## A3. Capability Flags

| Flag | ความหมาย | ผลต่อ booking flow |
|------|-----------|---------------------|
| `verticals: ('hotel'\|'tour'\|'transfer'\|'dining')[]` | ขายอะไรได้ (V3 ขยาย enum) | กำหนด module ที่เรียกใช้ |
| `liveAvailability: boolean` | เช็คห้องว่างสดได้ | false = sync รายวัน + เสี่ยง sold-out สูงขึ้น |
| `supportsHold: boolean` (+`holdMinutes`) | ล็อกห้องก่อนจ่ายได้ | true = hold ระหว่าง checkout (BR-ALT-03) |
| `instantConfirm: boolean` | ยืนยันได้ทันที | false = on-request flow + SLA watchdog |
| `supportsWebhooks: boolean` | push สถานะ/availability | false = poll ตาม schedule |
| `cancellationViaApi: boolean` | ยกเลิกผ่าน API ได้ | false = ops task ใน F-ADM-03 |
| `ratesAreNet: boolean` | ราคาเป็น Net Rate | false = pricing คิด markup จากส่วนลด commission แทน |
| `contentLanguages: string[]` | ภาษา content ที่มี | ขาด th/en → คิวแปล F-ADM-06 |
| `maxLeadDays`, `maxLOS` | จองล่วงหน้า/พักได้สูงสุด | validate ที่ search form |

## A4. Error Taxonomy + Timeout/Retry Budget

**Error codes (adapter โยนได้แค่นี้ — FE map เป็น microcopy ตาม UX §5):**

| Code | ความหมาย | Retry? | พฤติกรรม booking flow |
|------|-----------|--------|------------------------|
| `SOLD_OUT` | ห้อง/รอบหมด | ❌ | Sold-out recovery (F-CORE-17) |
| `PRICE_CHANGED` | ราคา quote ≠ ตอนค้น | ❌ | Consent screen (F-CORE-06) |
| `RATE_NOT_AVAILABLE` | rate plan หาย/ปิดขาย | ❌ | เสนอ rate อื่นของห้องเดิม |
| `INVALID_REQUEST` | payload ผิด (บั๊กเรา) | ❌ | 500 + Sentry |
| `SUPPLIER_TIMEOUT` | เกิน timeout budget | ✅ (idempotent ops) | retry → degrade |
| `SUPPLIER_ERROR` | 5xx/พังฝั่งโน้น | ✅ | เหมือน timeout + circuit breaker |
| `SUPPLIER_MAINTENANCE` | ปิดปรับปรุงประกาศ | ❌ | ตัดออกจากผลค้นหาชั่วคราว |
| `DUPLICATE_REQUEST` | idempotency key ชน payload ต่าง | ❌ | บั๊กเรา — alert ทันที |
| `CANCELLATION_NOT_ALLOWED` | เกินเงื่อนไข | ❌ | แสดงเงื่อนไข + เส้นทาง F-ADM-04 |
| `AUTH_FAILED` | credentials หมดอายุ | ❌ | circuit เปิด + alert P0 |
| `RATE_LIMITED` | โดนจำกัดโควต้าเรียก | ✅ backoff | ลด fan-out + เพิ่ม cache TTL ชั่วคราว |

**Budget ต่อ operation (เริ่มต้น — tune จากข้อมูลจริง):**

| Operation | Timeout | Retries (backoff) | Idempotent? |
|-----------|---------|--------------------|-------------|
| searchAvail | 5s | 1 (ทันที) | ✓ |
| getContent / list* | 15s | 2 | ✓ |
| createQuote | 8s | 1 | ✓ (อ่านสด) |
| createHold | 10s | 0 — พังถือว่าไม่มี hold | ✗ |
| **confirmBooking** | **30s** | **3 (5s/30s/120s — BullMQ)** | **✓ ด้วย key** |
| getBookingStatus | 10s | 3 | ✓ |
| cancelBooking | 30s | 3 | ✓ ด้วย key |

## A5. Content & Availability Sync

- **Static content**: sync รายคืน (upsert ตาม `externalId`) → diff → invalidate CDN + reindex Meilisearch · content ที่ขาด th/en เข้าคิวแปล
- **Availability**: `liveAvailability` → เช็คสดตาม ADR-02 · ไม่ใช่ → sync รายวัน + ป้ายความสด
- **Webhook** (เมื่อมี): availability change → invalidate ตรงเป้า · booking status → state machine ทันที
- Property ที่หายจาก feed: soft-delete — ห้าม hard delete

## A6. Mock Supplier Adapter (implement ตัวแรก — บังคับ)

**เหตุ:** supply ภายนอกยังไม่มีใน MVP — Mock คือเครื่องมือทดสอบ failure scenarios ที่ DirectInventory ทำให้เกิดไม่ได้ ใช้ใน staging + e2e ถาวร

- **Dataset กำหนดตายตัว:** โรงแรม ~25 แห่ง + ทัวร์ ~15 โปรแกรม (คละ instant/on-request, pax tiers) — ราคาผันตามวัน (สูตร deterministic) · **V3 (V2 ระบบ): + transfer ~5 routes + ร้านอาหาร ~8 แห่ง สำหรับทดสอบ Trip Plan หลาย vertical**
- **Fault injection ผ่าน external ID พิเศษ:**

| ID | พฤติกรรม | ใช้ทดสอบ |
|----|-----------|-----------|
| `MOCK-TIMEOUT` | ทุก op ค้างเกิน timeout | budget + circuit breaker |
| `MOCK-SLOW` | ตอบช้า 4-7s สุ่ม | skeleton UX (NFR-02) |
| `MOCK-PRICE-DRIFT` | quote คืนราคา +10% | F-CORE-06 consent |
| `MOCK-SOLDOUT-ON-QUOTE` | ค้นเจอ แต่ quote = SOLD_OUT | sold-out recovery + **Trip Plan partial sold-out (BR-TRP-02)** |
| `MOCK-FAIL-CONFIRM-2X` | confirm พัง 2 ครั้งแรก | retry/backoff + idempotency |
| `MOCK-FAIL-CONFIRM-ALWAYS` | confirm พังตลอด | saga → OPS_REVIEW → auto-refund + **Trip Plan partial refund (BR-TRP-03)** |
| `MOCK-ONREQ-{n}H` | on-request ยืนยันหลัง n ชม. | SLA watchdog |
| `MOCK-CANCEL-FAIL` | cancelBooking พัง | BR-CXL-05 ops path |

- ENV `MOCK_GLOBAL_LATENCY_MS`, `MOCK_ERROR_RATE` สำหรับ chaos เบาๆ
- Mock ต้องผ่าน conformance A7 ครบ 100% — เป็น reference implementation

## A7. Adapter Conformance Checklist (ทุก adapter ใหม่ต้องผ่านก่อนขึ้น prod)

1. ☐ Quote สดเสมอ
2. ☐ Confirm ด้วย key เดิมซ้ำ 3 ครั้ง = booking เดียว
3. ☐ Confirm timeout แล้ว retry → ไม่เกิด booking ซ้ำ
4. ☐ ทุก error ออกเป็น taxonomy code ถูกตัว
5. ☐ Cancellation tiers แปลงถูก (เทียบ render ภาษาคนกับเอกสาร supplier)
6. ☐ ชื่อโรมัน + special requests ไปถึง supplier ครบ
7. ☐ `hotelConfirmationNo` ได้ค่าจริงและโชว์บน voucher
8. ☐ Timezone ของ property ถูก
9. ☐ Raw payload ลง `supplier_requests` ทุก call
10. ☐ Circuit breaker เปิด/ปิดถูกตาม error rate
11. ☐ Content sync รายคืน idempotent
12. ☐ Load: 50 quote พร้อมกันไม่เกิน budget

---

# Part B — Direct Supply Onboarding + Supplier Engagement (V2)

## B1. Direct Hotel/Operator Fast-Track Onboarding ("ขึ้นระบบใน 48 ชม.")

**Supply หลักของ Asiavoy (D-12):** สัญญาตรงกับโรงแรม/operator — เป้านำร่อง 20 โรงแรม + 10 ทัวร์ ใน 3 จังหวัด (OQ-11, A-02) · จุดขายกับ supplier: **take rate ต่ำกว่า OTA เจ้าตลาด (8–15% vs 15–25%) + ไม่บังคับ rate parity + เข้าถึงนักท่องเที่ยวหลายภาษา + จ่ายตรงเวลา + (V3) เครื่องมือ AI ช่วยขาย (Listing Assistant + Voy ตอบลูกค้าหลายภาษาแทนโรงแรม)**

**SOP 48 ชั่วโมง (วัดเป็น M-15):**

| ขั้น | งาน | ใคร | เวลา |
|------|------|------|------|
| 1 | BD ปิดดีล: เงื่อนไข net rate, ประเภทห้อง/ทัวร์, นโยบายยกเลิก, เครดิตเทอม, **(V3.1) เงื่อนไข settle-on-check-in** (Asiavoy Guarantee — D-21): เราจ่าย net rate เมื่อแขกเช็คอินจริง แลกกับการการันตีจ่ายเมื่อแขกมาถึง (โรงแรมเสี่ยง no-show น้อยลง) · ถ้าโรงแรมยืนยันต้องรับล่วงหน้า → บันทึก exception ในสัญญา (A-11) — สัญญามาตรฐาน | BD | วันที่ 0 |
| 2 | เก็บข้อมูล: รูป (≥ 10 รูป/property), ข้อมูลห้อง/รอบ, facility, นโยบาย, เลขใบอนุญาต (operator — C-LIC-05), ข้อมูลธนาคาร | BD + supplier | วันที่ 0–1 |
| 3 | Key เข้าระบบผ่าน F-ADM-07 (โครงสร้าง canonical ตาม A1) — **V3: Listing Assistant (F-AI-04) gen draft คำบรรยายทุกภาษาที่เปิดจาก structured facts + รูป → ทีม content ตรวจ/แก้ → คิว review F-ADM-06 (C-AI-05)** — เวลางานเขียน content ลดจากชั่วโมงเหลือนาที | ทีม content (+AI) | วันที่ 1 |
| 4 | QA: ตรวจราคา/นโยบาย render ถูกทุกภาษา, test booking + ยกเลิก, เช็คเบอร์โรงแรมรับสายจริง · **V3: เช็คว่า Voy ตอบคำถามนโยบายของ property นี้ตรงกับข้อมูลที่ key (sample 5 คำถาม)** | ทีม ops | วันที่ 2 |
| 5 | เปิดขาย + welcome kit (วิธีรับ booking, ช่องทาง ops, กำหนดการเชิญเข้า Extranet-lite) | ops | วันที่ 2 |

**หลัง V1:** supplier ที่ active ได้รับเชิญเข้า **Extranet-lite (F-EXT)** — แก้ราคา/ห้องว่าง/ปิดขายเอง + **ใช้ Listing Assistant เองผ่าน F-EXT-05** (persona คุณนิด) · ทุก product อ่านผ่าน `DirectInventoryAdapter`

<details><summary>📜 บันทึกประวัติศาสตร์: Xcaliber (ตัดออกจาก scope — D-12, 2026-06-12)</summary>

V1 ของเอกสารนี้วาง Xcaliber (The Direct Booking Company) เป็น supplier candidate หลัก แต่ brochure 25 หน้าไม่มีเนื้อหา distribution API สำหรับ OTA และดีลไม่มีความคืบหน้า — จึงตัดออก · ถ้าดีลฟื้น: ใช้ B2 checklist ประเมินเหมือน supplier ภายนอกรายอื่น ไฟล์ `Xcaliber_2026.pdf` เก็บไว้ที่ root เป็นข้อมูลอ้างอิง

</details>

## B2. Supplier Engagement Checklist (ใช้กับ supplier ภายนอก**ทุกราย**)

**Technical**
- [ ] มี Distribution API สำหรับดึง availability + จองไหม? สถานะ: production / beta / ต้องสร้างใหม่?
- [ ] เอกสาร API + Postman collection / OpenAPI spec?
- [ ] Sandbox + test credentials?
- [ ] Auth แบบไหน? Rate limits?
- [ ] เช็คห้องว่าง real-time ได้ไหม? (capability: `liveAvailability`)
- [ ] รองรับ hold ก่อนจ่ายไหม? (capability: `supportsHold`)
- [ ] Confirm เป็น instant หรือ on-request? (capability: `instantConfirm`)
- [ ] Webhook แจ้งสถานะ? (capability: `supportsWebhooks`)
- [ ] ยกเลิกผ่าน API ได้ไหม? (capability: `cancellationViaApi`)
- [ ] SLA uptime + ช่องทาง escalate?

**Commercial**
- [ ] โมเดลราคา: Net rate หรือ commission? (กระทบ `ratesAreNet` + OQ-05)
- [ ] เงื่อนไขชำระ: prepay / credit line? รอบ settlement? **(V3.1) ยอมรับ settle-on-check-in ไหม (D-21/ADR-22)** — ถ้าไม่ ต้องบันทึก exception + ประเมินความเสี่ยงเงินทุนหมุนเวียน (A-11)
- [ ] Rate parity บังคับไหม? (→ BR-MKP-04)
- [ ] Allotment เฉพาะของเราได้ไหม?
- [ ] โรงแรม opt-in รายแห่ง หรือเปิดทั้ง network?
- [ ] ค่าธรรมเนียม integration / minimum volume?

**Content & Legal**
- [ ] License รูป/คำบรรยาย ใช้บนแพลตฟอร์ม+โฆษณาเราได้? มี TH/EN?
- [ ] PDPA: DPA สำหรับข้อมูลผู้เข้าพัก (C-PDPA-05)
- [ ] ใครรับผิดชอบ overbooking/relocation?
- [ ] กระบวนการแก้ไข booking ทำผ่านไหน?

## B3. ทางเลือก Supply เสริม (เมื่อ demand โตเกิน direct contract — V1+)

| ทางเลือก | รูปแบบ | ข้อดี/ข้อเสีย |
|-----------|--------|----------------|
| **Direct contract + Extranet-lite (หลัก)** | key ผ่าน F-ADM-07 → จัดการเองผ่าน F-EXT | ✓ ไม่พึ่งใคร, margin ดีสุด · ✗ scale ด้วย BD — Extranet-lite + AI ช่วยลด marginal cost |
| Bedbank สากล | API มาตรฐาน, net rate | ✓ เติม inventory เร็ว · ✗ แข่งราคายาก — ใช้เป็น filler |
| Channel manager ecosystem | ต่อผ่าน distribution program | ✓ เข้าถึงโรงแรมอิสระมาก · ✗ approve ต่อราย + content แกว่ง |
| Bedbank ภูมิภาค SEA | rate ไทยลึกกว่า | ✓ ราคาแข่งได้ · ✗ คุณภาพ API แกว่ง — conformance A7 คัด |

**กลยุทธ์:** DirectInventoryAdapter + Mock ใน MVP → V1 ประเมิน supplier ภายนอกรายแรกเมื่อ demand ชนเพดาน — ทุกรายผ่าน A7 ก่อน prod ไม่มีข้อยกเว้น

---

# Part C — Tours Supply (จุดยืน MVP)

**ตัวเลือกที่ประเมิน:**

| | A. Direct contract + จัดการเองใน admin | B. Tour aggregator API | C. Hybrid |
|---|---|---|---|
| Time to market | ✓ เร็วสุด | ✗ ต่อ API + ดีล | กลาง |
| Margin | ✓ ดีสุด | ✗ บาง | กลาง |
| ความลึก local | ✓ คัดเองได้คุณภาพ | ✗ catalog เน้น attraction สากล | ✓ |
| Scale | ✗ โตช้า ต้องทีม BD | ✓ เปิดสวิตช์ได้เป็นพัน | ✓ |
| ตรงกับ positioning | ✓✓ | ✗ | ✓ |

**🎯 จุดยืน: เริ่มด้วย A** — สัญญาตรงกับ operator ที่มีใบอนุญาต (เก็บ `operatorLicenseNo` — C-LIC-05) ใน 3 พื้นที่นำร่อง เป้า ≥ 10 โปรแกรมคุณภาพก่อน launch (A-02) → B พิจารณาเมื่อ demand ชัด (V1+)

**สถาปัตยกรรมที่ทำให้ A สวย:** inventory ที่ key ผ่าน F-ADM-07 ถูกห่อด้วย `DirectInventoryAdapter` ที่ implement `SupplierAdapter` interface เดียวกัน (A2) ทุกประการ — booking module เดินเส้นเดียวกัน 100%

**On-request flow ของ direct tours:** ลูกค้าจ่าย → แจ้ง operator (LINE Notify/email) → operator ตอบใน F-ADM-03 (V1: ผ่าน Extranet-lite เอง) → SLA default 4 ชม. → เกิน = auto-refund (F-TUR-04)

---

# Part D — Transfer & Restaurant Supply (V3 ใหม่ — เปิดใช้ V2 ของระบบ, D-18)

> **หลักการ:** vertical ใหม่ทั้งสองเข้าระบบใน*ฐานะชิ้นส่วนของ Trip Plan* (F-TRP-03/04) — ไม่ใช่ vertical เดี่ยวที่ต้องสร้าง demand เอง · ใช้ canonical model (A1) + DirectInventoryAdapter + F-ADM-07 ชุดเดิมทั้งหมด (ADR-21) — งานหลักคือ BD + compliance ไม่ใช่ engineering

## D1. Private Transfer

- **Supply:** operator รถตู้/รถรับส่งพร้อมคนขับ สัญญาตรง ในจังหวัดนำร่อง — **เงื่อนไขบังคับก่อนขึ้นระบบ: ใบอนุญาตประกอบการขนส่งถูกประเภท + ประกันภัยผู้โดยสาร (C-TRN-01, OQ-15)** เก็บ `operatorTransportLicenseNo` + `insuranceRef` ใน canonical model
- **หน่วยขาย:** เที่ยวต่อคัน (route + vehicle class + จำนวนคน/กระเป๋า) — ไม่ใช่ที่นั่งรายคน, ไม่ใช่เช่ารถขับเอง (non-goal)
- **Confirm:** on-request SLA สั้น (default 2 ชม. — operator ยืนยันผ่าน LINE/Extranet-lite) → เกิน SLA = auto-refund เฉพาะ item (BR-TRP-03)
- **Onboarding:** SOP B1 เดิม + ตรวจเอกสาร license/ประกันเป็นขั้นบังคับใน QA

## D2. Restaurant / Dining

- **Supply:** ร้านพันธมิตรในจังหวัดนำร่อง — 2 รูปแบบ: **จองโต๊ะ** (Session ภายใน — pattern เดียวกับ tour_sessions: รอบ+ความจุ+cutoff) หรือ **dining voucher** (มูลค่า/เซ็ตเมนู — redeem ด้วย QR แบบ F-TUR-05)
- **Confirm:** instant (allotment ภายในเราถือเอง) — ร้านเห็น booking ผ่าน Extranet-lite + แจ้ง LINE
- **ข้อมูลที่ขาดไม่ได้:** `dietAttributes` (halal/vegetarian — AP-7), เวลารอบ, นโยบายยกเลิก structured
- **ไม่ทำ:** delivery, คิวหน้าร้าน real-time, การจองที่ต้อง integrate POS ของร้าน (V3+ ถ้ามี demand)

## D3. เกณฑ์เปิด vertical (gate ก่อนลงแรง BD จริง)

1. Trip Plan (F-TRP-01) มี attach rate วัดได้ — ผู้ใช้ประกอบทริป > 1 ชิ้นจริง
2. OQ-15 ได้คำตอบ (transport licensing + ความรับผิดแพลตฟอร์ม)
3. นำร่อง: transfer 5 routes (สนามบิน↔เมือง ในภูเก็ต/เชียงใหม่) + ร้านอาหาร 8-10 แห่ง — เล็กพอที่ ops คุมคุณภาพได้

---

# Part D2 — Travel Essentials & Wellness Supply (V3.1 — จากงานวิจัยคู่แข่ง)

> เพิ่ม supply 2 กลุ่มที่งานวิจัยชี้เป็น hook product มาร์จิ้นสูง — เข้าระบบผ่าน canonical model + F-ADM-07 เดิม (ADR-21)

## D2-1. Travel Essentials (eSIM + Transit card — F-TRP-05)

- **eSIM:** partner ผู้ให้บริการ eSIM ไทย (AIS/dtac หรือ aggregator) — ขายเป็น voucher QR ที่ลูกค้าสแกนเปิดใช้เอง · ไม่มี allotment (digital fulfillment) · instant
- **บัตรคมนาคม (BTS Rabbit/MRT):** รับบัตรจริงที่จุดรับ (สนามบิน) หรือ voucher แลก · canonical = product type "utility" (instant, มี fulfillment instruction)
- **จุดขาย:** add-on opt-in ใน Trip Plan/หลังจอง (F-TRP-05) — ไม่ pre-tick · มาร์จิ้นสูง + ดึงลูกค้าเข้า ecosystem ตั้งแต่ก่อนเดินทาง · ราคา THB (ไม่มี FX)
- **Onboarding:** เบากว่า hotel/tour — เป็นสัญญา distribution กับ partner รายเดียวต่อประเภท (ไม่ใช่ direct ทีละราย)

## D2-2. Wellness/Medical (KF-5 — backlog V2/V3)

- **Supply:** สปาการแพทย์/คลินิก/รพ. ที่**มีใบอนุญาตสถานพยาบาลถูกต้อง** (C-MED-01) — เราเป็นช่องทางจอง partner รับรองเท่านั้น ไม่ให้คำแนะนำทางการแพทย์
- **หน่วยขาย:** appointment/แพ็กเกจ (Session pattern + allotment ภายใน เหมือน tour/restaurant)
- **gate ก่อน BD จริง:** OQ-20 (กฎหมายตัวกลางบริการการแพทย์ + เกณฑ์รับรอง partner) · ข้อมูลสุขภาพ = sensitive PDPA (consent แยก)
- **เหตุผล:** วิจัยชี้ margin สูง (CAGR 19%) + ตรงนโยบาย Value-over-Volume + วีซ่า DTV long-stay — แต่ scope/compliance หนัก จึงเป็น backlog ไม่ใช่ MVP
