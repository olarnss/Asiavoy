---
version: 2.0.0
status: Draft
last_updated: 2026-06-12
depends_on: [README.md, 01-PRD.md, 02-UX-STRATEGY.md, 05-THAI-MARKET-COMPLIANCE.md]
---

# 03 — System Architecture — Asiavoy

> HOW ของแพลตฟอร์ม — ทุกการตัดสินใจสำคัญเขียนเป็น ADR (§16) · Adapter contract ฉบับเต็มอยู่ [doc 04](04-SUPPLIER-INTEGRATION.md) · คุณภาพที่ขับการออกแบบ: **supplier-agnostic, money-safe, cost-conscious, AI-implementable** + (V2) **multi-language-by-data, channel-ready**
>
> **V2 (2026-06-12):** ADR-06 ยกเครื่องเป็น multi-language (D-14) · เพิ่ม `channel` module + ADR-16 (D-13) · เพิ่ม `apps/extranet` (F-EXT) · ตัด Xcaliber ออกจากทุกจุด (D-12)

---

## 1. ภาพรวมระบบ (C4 — Container Level)

```mermaid
flowchart TB
    subgraph Clients
        WEB["🌐 Web (Next.js SSR)<br/>ลูกค้า — multi-language (D-14)"]
        ADM["🛠️ Admin Web (Refine)<br/>ทีม ops/marketing"]
        EXTW["🏨 Extranet-lite Web (V1)<br/>โรงแรม/operator สัญญาตรง"]
        CHP["🔗 Channel Partners (V1)<br/>ผ่าน Channel API"]
    end
    subgraph Backend["Backend API (NestJS Modular Monolith)"]
        GW["REST API /v1<br/>OpenAPI 3.1"]
        SRCH[search module]
        CAT[catalog module]
        PRC["pricing module<br/>(markup engine)"]
        BKG["booking module<br/>(state machine)"]
        PAYM[payment module]
        SUP["supplier-gateway<br/>(adapters)"]
        NOTI[notification module]
        IDEN[identity module]
        ADMM[admin module]
        AFF[affiliate module]
        CHN["channel module (V1)"]
    end
    subgraph Data
        PG[("PostgreSQL 16<br/>source of truth")]
        RD[("Redis<br/>cache + BullMQ")]
        MS[("Meilisearch<br/>search index")]
        S3[("S3 + CDN<br/>รูป/voucher PDF")]
    end
    subgraph External
        SUPP["Suppliers<br/>direct hotels/operators · Mock · adapter ภายนอก"]
        PSP["PSP (Opn)<br/>card·PromptPay·Alipay+/UnionPay (V1)"]
        GMAP[Google Maps]
        LINE[LINE Platform]
        MAIL[Email/SMS]
        MT["MT Provider<br/>(แปลภาษา — V1)"]
    end
    WEB --> GW
    ADM --> GW
    EXTW --> GW
    CHP --> GW
    GW --> SRCH & CAT & PRC & BKG & PAYM & IDEN & ADMM & AFF & CHN
    CAT --> MT
    BKG --> SUP
    SRCH --> MS
    BKG & PAYM & NOTI --> RD
    Backend --> PG
    SUP <--> SUPP
    PAYM <--> PSP
    NOTI --> LINE & MAIL
    WEB --> GMAP
```

**ตัดสินใจหลัก:** Backend เดียวแบบ **modular monolith** (ADR-14 ใน §3) — module คุยกันผ่าน interface ภายใน ห้าม import ข้าม module ตรงๆ → แตกเป็น service ภายหลังได้โดย boundary ไม่พัง

## 2. Tech Stack — Trade-off Analysis (ADR-10)

เกณฑ์ถ่วงน้ำหนักตามบริบทจริง: ทีม 2-4 คน + AI coding agents (A-03), I/O-bound workload (รอ supplier/PSP), หาคนในไทยได้

| เกณฑ์ (น้ำหนัก) | NestJS/TypeScript | Go (chi/echo) | FastAPI (Python) |
|------------------|-------------------|----------------|-------------------|
| AI-codegen คุณภาพ/ecosystem ตัวอย่าง (×3) | ★★★ เยอะสุด ทั้ง pattern และ SDK | ★★ | ★★★ |
| ภาษาเดียวกับ Frontend — shared types (×3) | ★★★ (TS ทั้ง stack + OpenAPI gen) | ★ | ★ |
| SDK ไทย: Omise/2C2P, LINE (×2) | ★★★ official/community ครบ | ★★ ต้องเขียนเองบางตัว | ★★ |
| ตลาดแรงงาน dev ไทย (×2) | ★★★ ใหญ่สุด | ★★ เล็กแต่คุณภาพสูง | ★★★ |
| Performance / resource (×1) | ★★ พอเหลือเฟือสำหรับ I/O-bound | ★★★ | ★★ |
| Type safety + DX โครงสร้างใหญ่ (×2) | ★★★ (decorator/DI ของ Nest บังคับระเบียบ) | ★★★ | ★★ |
| **คะแนนถ่วงน้ำหนัก** | **37/39** | **27/39** | **29/39** |

**คำตัดสิน:** **NestJS + TypeScript** · Frontend **Next.js 15 (App Router, SSR)** · Admin **Refine + Vite** · Monorepo **pnpm workspaces + Turborepo** (`apps/web`, `apps/admin`, `apps/api`, **`apps/extranet` (V1 — F-EXT)**, `packages/contracts`, `packages/ui`)

**Re-score trigger (บันทึกใน OQ-08):** ถ้าทีมจริงถนัด Go ≥ 2 คน หรือ load จริงชน CPU-bound (ไม่น่าเกิดใน 2 ปีแรก) → ทบทวน ADR-10 ใหม่ — และ Go ยังเป็นตัวเลือกสำหรับ hot path เฉพาะจุดในอนาคต (เช่น price aggregation fan-out)

## 3. System Decomposition (modules + ownership)

| Module | หน้าที่ | เป็นเจ้าของตาราง | Feature IDs |
|--------|---------|-------------------|-------------|
| `search` | autocomplete, ผลค้นหา, sync Meilisearch | (อ่านอย่างเดียว + index) | F-CORE-01..03 |
| `catalog` | content โรงแรม/ทัวร์/destination, override, **translation pipeline (V2: structured render + MT + review queue)**, SEO pages | properties, room_types, rate_plans, tour_products, tour_sessions, destinations, content_overrides, **content_translations, locale_aliases** | F-HTL-01, F-TUR-01, F-CORE-13/16, F-ADM-06/07 |
| `pricing` | markup engine, season, VAT mode, quote pricing, all-in sell price | markup_rules, seasons, rate_snapshots | F-CORE-04, BR-MKP, F-ADM-01 |
| `booking` | state machine, saga, quotes, allotment, reviews gate | bookings, booking_items, booking_guests, booking_state_transitions, quotes, allotments, allotment_holds, reviews | F-CORE-05/06/08/09/14/17, BR-ALT, BR-CXL |
| `payment` | PSP abstraction, webhook, refunds, recon | payments, refunds, psp_webhook_events | F-CORE-07, C-PAY |
| `supplier-gateway` | adapter ทุกตัว + circuit breaker + health | suppliers, supplier_requests(log) | doc 04 ทั้งฉบับ, F-ADM-02 |
| `identity` | ลูกค้า auth (OTP/LINE/Google), admin auth+RBAC, **supplier auth (Extranet-lite — realm ที่ 3, V1)**, consent | users, admin_users, **supplier_users**, auth_identities, otp_challenges, consent_logs | F-CORE-10/15, F-ADM-09, F-EXT-01 |
| `notification` | email/SMS/LINE templates + ส่ง + log | notifications | F-CORE-08/11 |
| `promotion` | coupon engine | coupons, coupon_redemptions | F-CORE-18, BR-CPN, F-ADM-05 |
| `compliance` | tax invoice fields, DSR, audit | tax_invoice_profiles, audit_log | F-CORE-12, F-ADM-11 |
| `admin` | ops console backend: คิว CONFIRM_FAILED/refund, reports, orchestrate module อื่น | (อ่าน/สั่งผ่าน service ของ module อื่น — ไม่มีตารางของตัวเอง) | F-ADM-03/04/08 |
| `affiliate` | attribution (click→cookie→booking), Affiliate Commission ledger, payout batch, fraud flags | affiliates, affiliate_links, affiliate_clicks, affiliate_commissions, affiliate_payouts | F-AFF-01..05, BR-AFF, F-ADM-12 |
| `channel` (V1) | Channel Partner: API keys + scoped rate limit, channel attribution, ส่วนแบ่งบน ledger แบบเดียวกับ affiliate, webhook dispatch, settlement | channel_partners, channel_api_keys, channel_settlements (+ ledger รูปแบบเดียวกับ affiliate_commissions) | F-CHN-01..05, BR-CHN |

**กฎ boundary (lint บังคับ):** module อื่นเรียกผ่าน exported service interface เท่านั้น · ห้าม query ตารางข้าม module · event ภายในใช้ outbox pattern (ตาราง `outbox_events` → BullMQ)

## 4. Supplier Adapter Layer (สรุป — สเปกเต็ม doc 04)

ทุก supplier implement interface เดียว: `search → quote → hold? → confirm(idempotencyKey) → cancel` + capability flags — booking module **ไม่รู้จัก supplier รายใดเป็นการเฉพาะ** รู้จักแค่ canonical model (ADR-01) · **V2: supply หลักของ MVP คือ direct contract (internal adapter อ่านจากตารางเราเอง — D-12) ซึ่ง implement interface เดียวกันนี้** ทำให้ direct/mock/ภายนอก สลับกันได้โดย booking module ไม่รู้ความต่าง

- **Anti-corruption:** payload ดิบของ supplier เก็บใน `supplier_requests.raw_response` (JSONB) เพื่อ debug — **ห้าม**โครงสร้าง supplier รั่วเข้า domain model
- **Resilience ต่อ adapter:** timeout budget ต่อ operation (search 5s, quote 8s, confirm 30s), retry เฉพาะ idempotent ops, **circuit breaker** ต่อ supplier (เปิด = ตัดไป cache/ตัวเลือกอื่น + alert), health metrics → F-ADM-02
- **ลำดับ adapter (V2):** ① Mock Supplier (deterministic + fault injection — เครื่องมือ dev/test ถาวร) ② **DirectInventoryAdapter** (อ่าน rate/availability จากตารางเราที่ทีม/Extranet-lite จัดการ — supply จริงของ MVP, D-12) ③ adapter ภายนอกรายแรกเมื่อมีดีล (conformance test doc 04 A7 บังคับก่อนขึ้น prod)

## 5. Booking State Machine & Saga (ADR-03)

```mermaid
stateDiagram-v2
    [*] --> DRAFT: เริ่ม checkout
    DRAFT --> QUOTED: live re-quote สำเร็จ (F-CORE-06)
    QUOTED --> EXPIRED: เกิน TTL 20 นาที
    QUOTED --> PENDING_PAYMENT: ลูกค้ายืนยัน + กดจ่าย
    PENDING_PAYMENT --> PAID: เงิน secured*
    PENDING_PAYMENT --> PAYMENT_FAILED: จ่ายไม่ผ่าน/timeout
    PAYMENT_FAILED --> PENDING_PAYMENT: ลองใหม่ (quote ยังไม่หมดอายุ)
    PAID --> CONFIRMING: ส่ง confirm → supplier
    CONFIRMING --> CONFIRMED: supplier ตอบสำเร็จ (instant หรือ on-request ภายใน SLA)
    CONFIRMING --> CONFIRM_FAILED: error/timeout/SLA breach
    CONFIRM_FAILED --> CONFIRMING: auto-retry (สูงสุด 3 ครั้ง backoff)
    CONFIRM_FAILED --> OPS_REVIEW: retry หมด → คิว F-ADM-03
    OPS_REVIEW --> CONFIRMED: manual confirm (โทรหาโรงแรม)
    OPS_REVIEW --> REFUND_PENDING: ops สั่งคืน / เกิน SLA 30 นาที auto
    CONFIRMED --> VOUCHERED: ออก voucher + ส่ง (p95 ≤ 60s)
    VOUCHERED --> COMPLETED: เลยวันเช็คเอาท์/วันทัวร์
    VOUCHERED --> CANCEL_PENDING: ลูกค้า/ops กดยกเลิก
    CANCEL_PENDING --> CANCELLED: supplier cancel สำเร็จ (BR-CXL-05)
    CANCELLED --> REFUND_PENDING: มียอดต้องคืนตาม tier
    REFUND_PENDING --> REFUNDED: PSP ยืนยัน refund สำเร็จ
    EXPIRED --> [*]
    REFUNDED --> [*]
    COMPLETED --> [*]
```

**\*"เงิน secured" ต่างกันตามช่องทาง (หัวใจของ ADR-03):**

| | บัตร (มี auth/capture) | PromptPay (push, เพิกถอนไม่ได้) |
|---|---|---|
| PENDING_PAYMENT → PAID | **Authorize** (กันวงเงิน ยังไม่ตัด) | **Capture ทันที** (เงินเข้าแล้ว) |
| CONFIRMED แล้ว | **Capture** | — (จบแล้ว) |
| CONFIRM ล้มเหลวถาวร | **Void auth** — ลูกค้าไม่เสียอะไรเลย | **Compensation: auto-refund** ผ่าน PSP refund API (OQ-07) |

**Invariants (ทุกตัวมี test):**
1. ห้ามมี booking ที่เงินถูก capture แต่ไม่มีทั้ง supplier confirmation และ refund record (ตรวจโดย recon job ทุกชั่วโมง — แตก = business alert ทันที)
2. ทุก transition เขียน `booking_state_transitions` (actor, เหตุผล, payload) — append-only (NFR-08)
3. `confirm` ส่ง idempotency key เสมอ — retry แล้วเกิด booking ซ้ำที่ supplier = บั๊กระดับ P0
4. Transition ทำใน DB transaction เดียวกับ side-effect ผ่าน outbox (ห้ามส่ง event แล้วค่อย commit)
5. Voucher ออกได้จากสถานะ CONFIRMED ขึ้นไปเท่านั้น (กัน P-15: voucher ปลอมก่อนยืนยันจริง)

**Worker (BullMQ):** `confirm-booking` (retry/backoff), `confirm-sla-watchdog` (on-request SLA + 30-นาที auto-refund), `issue-voucher`, `send-notification`, `process-psp-webhook`, `release-expired-holds`, `sync-search-index`, `reconciliation`, `accrue-affiliate-commission` (ฟัง booking COMPLETED/CANCELLED ผ่าน outbox → accrue/clawback), `affiliate-payout-batch` (รายเดือน), **(V1) `translate-content`** (MT → คิว review F-ADM-06), **(V1) `channel-webhook-dispatch`** (signature + retry/backoff ต่อ partner), **(V1) `channel-settlement-batch`** (รายเดือน — BR-CHN-03)

## 6. Rate Caching & Revalidation (ADR-02)

| Layer | Cache | TTL | หมายเหตุ |
|-------|-------|-----|----------|
| ผลค้นหา (list ราคา "เริ่มต้น") | Redis | 10 นาที (config/supplier) | key: dest+dates+occupancy+supplier · single-flight กัน stampede |
| Availability calendar | Redis | 15 นาที | สำหรับปฏิทินราคา/รอบทัวร์ |
| Content (รูป/คำบรรยาย) | Redis + CDN | 24 ชม. | sync รายคืน + webhook invalidate ถ้ามี |
| **Quote (ก่อนจ่าย)** | **ไม่ cache — live เสมอ** | persist ใน DB, อายุ 20 นาที | กฎเหล็ก: **confirm ได้เฉพาะราคาใน quote ที่ยัง valid — ห้าม confirm จากราคา cache** |

ราคาใน cache ทุกจุดติด timestamp → UI แสดง "อัปเดต {x} นาทีที่แล้ว" เมื่อ degrade (UX §3.5)

## 7. Data Architecture & ERD (ADR-07)

PostgreSQL 16 — เงินเก็บ **integer สตางค์** (C-LOC-03) · เวลาเก็บ **UTC timestamptz** + คอลัมน์ `local_tz` ของ property (C-LOC-01, P-16) · JSONB เฉพาะ payload supplier และ field ยืดหยุ่นที่ไม่ query

```mermaid
erDiagram
    suppliers ||--o{ properties : supplies
    suppliers ||--o{ tour_products : supplies
    properties ||--o{ room_types : has
    room_types ||--o{ rate_plans : has
    tour_products ||--o{ tour_sessions : has
    destinations ||--o{ properties : contains
    destinations ||--o{ tour_products : contains
    users ||--o{ bookings : places
    quotes ||--|| bookings : becomes
    bookings ||--o{ booking_items : contains
    bookings ||--o{ booking_guests : names
    bookings ||--o{ booking_state_transitions : logs
    bookings ||--o{ payments : paid_by
    payments ||--o{ refunds : refunded_by
    bookings ||--o{ notifications : triggers
    markup_rules }o--|| seasons : scoped_by
    booking_items }o--|| rate_plans : books
    booking_items }o--|| tour_sessions : books
    allotments ||--o{ allotment_holds : holds
    coupons ||--o{ coupon_redemptions : redeemed
    bookings ||--o| coupon_redemptions : uses
    users ||--o{ consent_logs : gives
    bookings ||--o| tax_invoice_profiles : bills_to
    bookings ||--o{ reviews : reviewed_by
    affiliates ||--o{ affiliate_links : owns
    affiliate_links ||--o{ affiliate_clicks : tracks
    affiliates ||--o{ affiliate_commissions : earns
    bookings ||--o| affiliate_commissions : attributes
    affiliates ||--o{ affiliate_payouts : receives
    channel_partners ||--o{ channel_api_keys : authenticates
    channel_partners ||--o{ bookings : sources
    channel_partners ||--o{ channel_settlements : settles
    properties ||--o{ content_translations : localized_in
    tour_products ||--o{ content_translations : localized_in
```

**ตารางหลัก + คอลัมน์ชี้ขาด (รายละเอียดเต็ม = งาน scaffold Phase 1):**

| ตาราง | คอลัมน์ที่ห้ามพลาด |
|--------|----------------------|
| `bookings` | `ref` (human-readable เช่น BK-2026-XXXXXX), `state`, `vertical`, `total_satang`, `currency='THB'`, `idempotency_key` UNIQUE, `guest_token_hash` (guest access), `price_snapshot` JSONB (BR-MKP-06) |
| `quotes` | `net_satang`, `markup_rule_id`, `sell_satang`, `vat_mode` (BR-MKP-07), `expires_at`, `supplier_quote_ref`, `price_changed_consent_at` (P-01) |
| `payments` | `psp`, `psp_charge_id` UNIQUE, `method`, `state` (authorized/captured/voided/failed), `amount_satang`, `idempotency_key` |
| `refunds` | `payment_id`, `amount_satang`, `reason`, `state`, `sla_due_at` (M-06), `psp_refund_id` |
| `booking_state_transitions` | `from_state`, `to_state`, `actor` (system/user/admin:{id}/supplier), `reason`, `metadata` JSONB — **append-only, ห้ามมี UPDATE/DELETE grant** |
| `markup_rules` | `scope_type` (global/destination/supplier/property/rate_plan), `scope_id`, `customer_group`, `season_id`, `type` (pct/fixed), `value`, `floor_satang`, `priority` (BR-MKP-01) |
| `rate_plans` | `cancellation_tiers` JSONB (BR-CXL-01 — โครงสร้าง ไม่ใช่ free text), `breakfast`, `refundable`, `pay_type` |
| `tour_sessions` | `starts_at_local` + `tz`, `capacity`, `booked_count`, `cutoff_hours`, `status` |
| `allotment_holds` | `expires_at` + index — worker `release-expired-holds` กวาดทุกนาที (BR-ALT-03) |
| `suppliers` | `adapter_key`, `capabilities` JSONB (flags doc 04 A3), `settings` (encrypted credentials ref), `status` |
| `audit_log` | ทุก admin mutation: `admin_id`, `action`, `entity`, `before/after` JSONB — append-only (F-ADM-09) |
| `bookings` (เพิ่มเติม affiliate) | `affiliate_id?` + `affiliate_attributed_at?` — snapshot ตอนสร้าง booking จาก cookie/ref (**มีตั้งแต่ MVP** ตาม D-10 แม้โปรแกรมยังไม่เปิด) |
| `affiliate_commissions` | `affiliate_id`, `booking_id`, `entry_type` (accrue/clawback/adjust/payout), `amount_satang` (+/-), `markup_base_satang`, `rate_pct`, `status` (pending/confirmed/paid), `reason?` — **append-only ledger** (BR-AFF-06); ยอดสะสม = SUM ไม่ใช่ field |
| `affiliate_payouts` | `affiliate_id`, `period`, `gross_satang`, `wht_satang` (หัก ณ ที่จ่าย — OQ-09), `net_satang`, `transfer_ref`, `wht_cert_url` (50 ทวิ) |
| `bookings` (เพิ่มเติม channel — V1) | `channel_id?` — booking ที่มาจาก Channel API ผูกตรง (BR-CHN-02: channel ชนะ affiliate ถ้าซ้อน) |
| `channel_partners` | `name`, `share_pct_of_markup` (BR-CHN-01), `status`, `webhook_url`, `webhook_secret_ref`, `settlement_terms` |
| `channel_api_keys` | `key_hash`, `scopes`, `rate_limit_tier`, `expires_at`, `last_used_at` — หมุนเวียนได้โดยไม่ดับ partner |
| `channel_settlements` | `channel_id`, `period`, `bookings_count`, `gmv_satang`, `share_satang`, `wht_satang`, `report_url` (BR-CHN-03) |
| `content_translations` | `entity_type`, `entity_id`, `locale`, `field`, `value`, `source` (structured/mt/human), `review_status` (machine/reviewed), `version` — **โครงสร้างที่ทำให้ภาษาที่ N มีต้นทุนเกือบศูนย์ (ADR-06 V2)** |
| `locale_aliases` | `locale`, `alias` ("清迈"), `entity_type`, `entity_id` (เชียงใหม่) — data ไม่ใช่โค้ด เติมทีหลังได้เรื่อยๆ (sync เข้า Meilisearch synonyms) |

**Index วิกฤต:** `bookings(state, updated_at)` สำหรับ watchdog · `allotment_holds(expires_at)` · `rate_snapshots(property_id, date)` · partial index `bookings WHERE state='CONFIRM_FAILED'`

## 8. Search Infrastructure (ADR-05)

**Meilisearch** — เหตุผลชี้ขาด: ภาษาไทยไม่มีวรรคคำ Meilisearch ตัดคำไทย + typo tolerance ได้ out-of-the-box (F-CORE-01 "เชยีงใหม่" → เชียงใหม่), PG FTS ทำไม่ได้โดยไม่ลงแรงสูง · indexes: `properties`, `tours`, `destinations` (รวม synonyms: "กทม"="กรุงเทพ"="Bangkok") · sync จาก Postgres ผ่าน outbox event + full reindex รายคืน · geo-search รองรับ map view (F-CORE-03) · **V2 multi-locale:** เอกสารใน index เก็บ field ต่อ locale จาก `content_translations` + synonyms เติมจาก `locale_aliases` ("清迈"/"チェンマイ" → เชียงใหม่) — ค้นชื่อสถานที่ไทยด้วยภาษาผู้ใช้ได้ (UX §3.6) · **Fallback ประหยัด** (บันทึกไว้เผื่องบ/ops บีบ): `pg_trgm` + ตาราง synonyms เอง — ยอมรับ UX ค้นหาที่แย่ลงชัดเจน

## 9. API Style (ADR-08)

- **REST + OpenAPI 3.1, contract-first** — spec คือ source of truth ใน `packages/contracts` → gen TS client ให้ web/admin (เหตุที่ไม่เอา tRPC: ผูก FE/BE + ปิดทาง mobile/partner; ไม่เอา GraphQL: overkill + caching ยาก)
- Versioning: path `/v1` · Pagination: cursor-based · Rate limit: Redis sliding window (เข้มพิเศษที่ OTP + search)
- **Error envelope เดียวทั้งระบบ:** `{ "error": { "code": "SOLD_OUT", "message": "...", "details": {}, "traceId": "..." } }` — `code` ตรงกับ taxonomy doc 04 A4 → FE map เป็น microcopy UX §5
- **Idempotency-Key header บังคับ** ที่ `POST /v1/bookings`, `POST /v1/payments`, `POST /v1/refunds` (NFR-07) — เก็บ response ซ้ำใน Redis 24 ชม. แล้วตอบ replay

## 10. AuthN / AuthZ (ADR-09)

| | ลูกค้า | แอดมิน |
|---|---|---|
| วิธี login | OTP email/SMS (passwordless) + LINE Login + Google OAuth | username/password + **TOTP 2FA บังคับ** |
| Session | JWT access 15 นาที + refresh rotation 30 วัน (httpOnly secure cookie) | เหมือนกันแต่ refresh 8 ชม. + re-auth สำหรับ action การเงิน |
| Guest | ไม่ต้อง login — `guest_token` (signed, scope = booking เดียว) ส่งใน SMS/email → claim เข้าบัญชีทีหลัง (F-CORE-09) | — |
| AuthZ | resource owner เท่านั้น | RBAC: SuperAdmin/Ops/Finance/Marketing/Content (F-ADM-09) — enforce ที่ guard กลาง ไม่ใช่ใน controller |
| แยก realm | `users` | `admin_users` คนละตาราง คนละ JWT issuer คนละ subdomain (`admin.{domain}`) — ลด blast radius |

OTP hardening: rate limit 5/ชม./เบอร์, lockout progressive, แจ้ง login ใหม่ทาง email

## 11. Payment Architecture (ADR-04)

Interface ภายใน `PaymentProvider`: `createCharge(method, amountSatang, idempotencyKey)` · `authorize/capture/void` (บัตร) · `refund(chargeId, amountSatang, idempotencyKey)` · `parseWebhook(sig, raw) → PaymentEvent`

- เริ่มด้วย **Opn (Omise)** ตัวเดียวหลัง interface (สลับ/เพิ่ม 2C2P, K-Payment ได้โดยไม่แตะ booking module) — ยืนยัน PromptPay refund API ใน OQ-07 ก่อน sign
- **บัตร = hosted fields/redirect ของ PSP เท่านั้น** → PCI scope SAQ-A (C-PAY-02) — ห้ามมี input บัตรใน DOM ของเรา
- **Webhook pipeline:** verify signature → insert `psp_webhook_events` (UNIQUE event id — กันซ้ำ) → enqueue → processor idempotent + รองรับ out-of-order (เช็ค state ก่อน apply) (C-PAY-06)
- ห้ามเชื่อ redirect/return URL เป็นสัญญาณจ่ายสำเร็จ — **ความจริงมาจาก webhook + GET charge ยืนยันซ้ำ** เท่านั้น
- **Reconciliation job รายวัน:** settlement report ของ PSP ↔ `payments` — ส่วนต่างทุกบาทเข้า ops queue (C-PAY-07, invariant #1)

## 12. Multi-language & Multi-currency (ADR-06 — **V2 supersedes ฉบับ V1**)

**โมเดล 3 ชั้นของเนื้อหาหลายภาษา (D-14):**

| ชั้น | เนื้อหา | วิธีได้ภาษาใหม่ | ต้นทุนต่อภาษา |
|------|----------|-------------------|------------------|
| 1. UI strings | ปุ่ม, label, error, microcopy | Message catalog ต่อ locale (`next-intl`) — เพิ่มไฟล์ แปลโดยคน ไม่แตะโค้ด | ต่ำ (ครั้งเดียว ~2-3 พันข้อความ) |
| 2. Structured content | นโยบายยกเลิก (BR-CXL-01), facility, pax tier, จุดนัดพบ, badge | **render จากข้อมูลโครงสร้างแบบ deterministic** — template ต่อ locale ไม่ใช่การแปลรายชิ้น | เกือบศูนย์ (เขียน template ครั้งเดียว) |
| 3. Prose | คำบรรยายโรงแรม/itinerary/รีวิว | `translate-content` worker: MT → `content_translations` (source=mt) → คิว human review (F-ADM-06) → reviewed · รีวิวลูกค้า = MT on-the-fly + toggle ต้นฉบับ ไม่เข้าคิว review | ปานกลาง (จ้าง reviewer ต่อ corridor) |

- **Fallback chain ต่อ field:** locale ผู้ใช้ → en → th — ห้ามแสดงหน้าว่าง; field ที่ตกมาจาก fallback + ยังเป็น MT ติด `TranslatedBadge` (UX-PR-08)
- **Locale ที่เปิดใช้เป็น config ไม่ใช่ code:** MVP `th, en` → V1 `+zh-CN` → V2 `+ja, ko` (D-14) — เปิดภาษาใหม่ = เปิด flag + เติม catalog + ตั้งทีม review
- **เก็บเงิน/คิด/ชำระ = THB integer สตางค์ ที่เดียวจบ** — ไม่มี FX ใน ledger เลย · สกุลอื่น = `CurrencyApprox` ฝั่ง FE ดึง rate รายวัน + ป้าย "โดยประมาณ" (CNY/JPY/KRW/USD ตาม locale — P-10, C-PAY-05)
- พ.ศ./ค.ศ., รูปแบบวันที่ต่อ locale, ที่อยู่ไทย → formatter กลางใน `packages/ui` ตาม C-LOC-01/02/04 — **ห้าม format วันที่เองในหน้าใดๆ**
- SEO หลายภาษา: `hreflang` + slug ต่อ locale บน destination pages (F-CORE-16) — ภาษาจีนคือ SEO surface ใหม่ทั้งแผง

## 13. Deployment & Infra (ADR-12)

| | MVP (งบ A-04: ≤30k บาท/เดือน) | เมื่อโต |
|---|---|---|
| Region | **AWS ap-southeast-7 (Bangkok)** — latency + PDPA ตัดประเด็น cross-border (C-PDPA-06) · ถ้า service ไม่ครบ/แพงกว่าชัดเจน → ap-southeast-1 (SG) + มาตรการ มาตรา 28-29 | เท่าเดิม |
| Compute | **EC2/ Lightsail 1 เครื่อง + Docker Compose** (api, admin, meilisearch, redis) — เรียบง่ายสุดที่ ops ไหว | ECS Fargate แยก service |
| Web | Vercel (Next.js SSR + CDN) หรือรวมบน VM ผ่าน standalone — เริ่ม Vercel เพื่อความเร็ว iterate | self-host ถ้า cost บีบ |
| DB | **RDS PostgreSQL** (db.t4g.small Multi-AZ off ก่อน) + PITR backup — **DB เป็น managed เสมอ ห้ามประหยัดผิดที่** | scale up + read replica |
| CDN/WAF | Cloudflare (free→pro) หน้า ทุกอย่าง | เท่าเดิม |
| CI/CD | GitHub Actions: lint→test→build→deploy (staging auto, prod manual approve) | + canary |
| Environments | dev (local docker) · **staging (Mock Supplier + PSP sandbox)** · prod | + load-test env ชั่วคราว |
| Secrets | SSM Parameter Store — ห้ามมี secret ใน repo/env file ที่ commit | Vault ถ้าทีมโต |

## 14. Observability (ADR-13)

- **Logs:** pino JSON ทุก service — ทุก log บน booking funnel ต้องมี `bookingRef` + `traceId` (correlate ปลายทางถึงปลายทาง)
- **Errors:** Sentry (web + api) — release tagging
- **Traces:** OpenTelemetry เฉพาะ booking path (quote→confirm→voucher) — ไม่ trace ทุก endpoint ให้เปลือง
- **Uptime:** ping `/healthz` (รวม dependency check) + synthetic booking บน staging ทุก 30 นาที (Mock Supplier)
- **5 Business Alerts (สำคัญกว่า CPU alert ทั้งหมด):** ① supplier error rate > 10%/5 นาที ② confirm-failure rate > 2%/ชม. (M-07) ③ PSP webhook lag > 5 นาที ④ search p95 > 5s ⑤ refund ค้างเกิน SLA (M-06) — ทุก alert → LINE/Slack ทีม ops

## 15. Security & Compliance Architecture

- **PCI:** SAQ-A — แผนภาพ boundary: ข้อมูลบัตรไหล browser→PSP ตรง ไม่ผ่าน server เรา (C-PAY-02)
- **PDPA data map (สรุป — เต็มใน retention schedule V1):**

| ข้อมูล | ตาราง | ฐานกฎหมาย | ส่งให้ใคร | เก็บนาน |
|--------|--------|------------|-----------|---------|
| ชื่อ/ติดต่อผู้จอง+ผู้เข้าพัก | users, booking_guests | สัญญา | Supplier (เท่าที่จำเป็นต่อการจอง — DPA per C-PDPA-05) | ตามภาษี/บัญชี ≥5 ปี |
| เลขผู้เสียภาษี/ที่อยู่ | tax_invoice_profiles | หน้าที่ตามกฎหมาย | กรมสรรพากร (ผ่าน e-Tax provider) | ≥5 ปี |
| พฤติกรรม/การตลาด | consent_logs + analytics | consent | — | จนถอน consent |
| ข้อมูลบัตร | **ไม่มีในระบบเรา** | — | PSP เท่านั้น | — |

- PII encryption: คอลัมน์อ่อนไหว (เลขผู้เสียภาษี) encrypt at rest ระดับ app + RDS encryption · TLS 1.2+ ทุก hop · `audit_log` + `booking_state_transitions` append-only · backup ทดสอบ restore ทุกไตรมาส

## 16. ADR Appendix (สรุป 5 บรรทัดต่อข้อ)

| ADR | Decision | Context → Consequence |
|-----|----------|------------------------|
| ADR-01 | Supplier adapter: two-phase + capability flags + canonical model — supply MVP = DirectInventoryAdapter (D-12) | ออกแบบจาก pattern กลาง bedbank ไม่ผูก supplier รายใด; direct/mock/ภายนอก implement interface เดียวกัน; supplier ใหม่ = adapter เดียว + conformance test (doc 04 A7) |
| ADR-02 | Cache ผลค้นหา TTL สั้น แต่ quote = live เสมอ | แก้ P-01/P-18 ที่ราก → โหลด supplier สูงขึ้นที่จุด quote — ยอมรับ + จำกัดด้วย single-flight |
| ADR-03 | State machine ชัดเจน + saga ต่างกันตามช่องทางจ่าย (บัตร auth-first, PromptPay capture-then-confirm) | PromptPay ไม่มี auth/capture (C-PAY-03) → compensation จำเป็น; บัตรได้ path ปลอดภัยกว่า (void auth ฟรี) |
| ADR-04 | PSP เดียวหลัง interface (Opn แนะนำ) | MVP ops เรียบง่าย → สลับ/เพิ่ม PSP ไม่แตะ booking; เสี่ยงผูกกับ PSP เจ้าเดียว — ยอมรับช่วงสั้น |
| ADR-05 | Meilisearch | ภาษาไทยไม่มีวรรคคำ → PG FTS ไม่ตอบ F-CORE-01; แลก: service เพิ่ม 1 ตัวที่ต้องดูแล |
| ADR-06 (V2) | Multi-language 3 ชั้น: UI catalogs ต่อ locale · structured content render แบบ deterministic · prose ผ่าน MT+review (`content_translations`) — locale เป็น config; THB-only ledger, FX display-only, พ.ศ. ที่ presentation | "หลายภาษา" ของ D-14 ต้อง scale ที่ต้นทุนเกือบคงที่ → ทำได้เพราะเนื้อหาเราเป็น structured data แต่แรก (จุดที่เจ้าตลาดตามยาก); ตัด FX risk/recon ออกจากระบบเงินเหมือนเดิม |
| ADR-07 | PostgreSQL 16 + JSONB quarantine | เงิน/state ต้องการ relational integrity → JSONB เฉพาะ payload supplier; ห้ามใช้ NoSQL กับ ledger |
| ADR-08 | REST + OpenAPI 3.1 contract-first + Idempotency-Key | แยก FE/BE (D-03) + mobile อนาคต + AI codegen จาก spec → ปฏิเสธ tRPC/GraphQL |
| ADR-09 | Auth: OTP+LINE+Google / guest token / admin แยก realm + TOTP | คนไทยอยู่บน LINE + guest checkout กัน P-14 → ความซับซ้อน claim flow — คุ้ม |
| ADR-10 | NestJS/TS monolith + Next.js + Refine (matrix §2) | ทีมเล็ก+AI agents → ภาษาเดียว ecosystem ใหญ่; re-score ถ้า OQ-08 เปลี่ยน |
| ADR-11 | Admin console อยู่ใน MVP scope เต็มตัว | saga ออกแบบให้คนเป็น fallback (OPS_REVIEW) → ไม่มี console = design เป็นแค่กระดาษ |
| ADR-12 | AWS Bangkok region, VM เดียว + RDS managed, Vercel หน้าเว็บ | งบ A-04 + PDPA → DB managed ห้ามประหยัด; ที่เหลือ scale ทีหลัง |
| ADR-13 | Observability ขั้นต่ำ + 5 business alerts | ความพังที่แพงสุดของ OTA คือเงิน/state เงียบๆ ไม่ตรงกัน → alert ที่ invariant ธุรกิจ ไม่ใช่ CPU |
| ADR-14 | Modular monolith + BullMQ (ไม่ Kafka, ไม่ microservices) | Scale MVP ไม่ justify ops cost → boundary บังคับด้วย lint + outbox เตรียมทางแตก service |
| ADR-15 | Affiliate attribution: `?ref=` + first-party cookie 30 วัน last-click, snapshot ลง booking ตอนสร้าง; Affiliate Commission เป็น append-only ledger ขับด้วย outbox event (COMPLETED→accrue, CANCELLED/REFUNDED→clawback) | third-party cookie ตายแล้ว + ลูกค้าไทยมาจาก LINE in-app browser → first-party เท่านั้นที่รอด; ledger append-only เพราะเป็นเงินจริงที่ต้อง audit ได้เท่า payments; capture ตั้งแต่ MVP เพราะข้อมูลย้อนหลังสร้างไม่ได้ (D-10) |
| ADR-16 (V2) | Channel Partner = consumer ของ REST contract เดิม (ADR-08): API key + scope + rate-limit tier ต่อ partner, booking ผูก `channel_id` ตรง (ไม่ใช้ cookie), ส่วนแบ่งบน ledger รูปแบบเดียวกับ ADR-15, webhook ออกพร้อม signature+retry, settlement รายเดือน | D-13 ต้องการ B2B2C โดย effort ต่ำ → contract-first จ่ายผลตอบแทน: ไม่มี API ชุดที่สอง ไม่มีระบบเงินชุดที่สอง; ความเสี่ยง partner เดียวกิน capacity → rate-limit tier + SLA ในสัญญา (BR-CHN-04) |

## 17. Adversarial Scenarios (13 สถานการณ์ — ทุกข้อต้องมี test ก่อน launch)

| # | สถานการณ์ | พฤติกรรมที่กำหนด | อ้างอิง |
|---|------------|--------------------|---------|
| 1 | Supplier ล่มกลาง checkout (หลังเลือกห้อง ก่อนจ่าย) | quote ล้มเหลว → UI "ตอบช้าผิดปกติ" + retry + ตัวเลือกใกล้เคียง — ไม่เปิด payment โดยไม่มี quote valid | UX §3.5, ADR-02 |
| 2 | PSP webhook ส่งซ้ำ / สลับลำดับ | `psp_webhook_events` UNIQUE event id กันซ้ำ + processor เช็ค state ปัจจุบันก่อน apply (out-of-order ปลอดภัย) | §11, C-PAY-06 |
| 3 | Confirm ล้มเหลวถาวรหลัง PromptPay capture | saga: retry 3 → OPS_REVIEW → 30 นาทีไม่จบ = auto-refund + แจ้งลูกค้า + เสนอตัวเลือก | ADR-03, F-CORE-17 |
| 4 | ลูกค้าขอคืนเงินกลางการเข้าพัก (early checkout) | นอกสิทธิ์ self-service → ฟอร์ม → คิว ops เจรจากับ supplier รายกรณี — ระบบไม่สัญญาอัตโนมัติ | BR-CXL-04, F-ADM-04 |
| 5 | Supplier ตอบ confirm ว่าราคาเปลี่ยน (drift หลัง quote) | treat เป็น confirm ล้มเหลวแบบ non-retryable → บัตร: void auth + เสนอ re-quote consent / PromptPay: auto-refund + เสนอ re-quote | A4 (doc 04), ADR-03 |
| 6 | Network retry ทำให้ confirm ยิงซ้ำ | idempotency key เดิม = ผลเดิม — ทดสอบใน conformance #2/#3 | invariant #3, doc 04 A7 |
| 7 | ลูกค้าจ่ายสำเร็จวินาทีเดียวกับ quote หมดอายุ | ยอมรับเงินก่อน แล้ว re-quote เงียบๆ: ราคาเดิม → confirm ต่อ / เปลี่ยน → หยุด + consent (ไม่ confirm บนราคาที่ลูกค้าไม่เคยเห็น) | ADR-02/03 |
| 8 | Hold หมดอายุก่อนจ่ายเสร็จ | confirm แบบไม่มี hold → ถ้า SOLD_OUT → recovery + คืนเงินตามช่องทาง | BR-ALT-03, F-CORE-17 |
| 9 | ลูกค้ากดยกเลิก แต่ supplier cancel ล้มเหลว | สถานะค้าง CANCEL_PENDING + คิว ops — **ห้าม mark CANCELLED/คืนเงินก่อน supplier ยืนยัน** (กันที่นั่งถูกถือไว้ฟรี) | BR-CXL-05 |
| 10 | 2 คนจองที่นั่งสุดท้ายของ tour session พร้อมกัน | atomic `UPDATE ... SET booked_count = booked_count + n WHERE booked_count + n <= capacity` — แพ้ race = SOLD_OUT ก่อนจ่าย ไม่ใช่หลังจ่าย | §7 (tour_sessions) |
| 11 | Booking ถูก refund **หลัง** Affiliate Commission ถูก payout ไปแล้ว | clawback entry ติดลบในงวดถัดไป — ยอดงวดติดลบ = ยกยอดหักต่อ ไม่เรียกเงินคืนตรงจาก Affiliate (ลด friction) + flag ถ้าเกิดถี่ (BR-AFF-04) | ADR-15, BR-AFF-03 |
| 12 | Webhook ของ Channel Partner ล่มหลายชั่วโมง (V1) | `channel-webhook-dispatch` retry + backoff + DLQ · partner มี endpoint `GET /v1/bookings?updated_since=` ไว้ reconcile เอง — webhook คือ optimization ไม่ใช่ source of truth | ADR-16, F-CHN-04 |
| 13 | เนื้อหาแปล (MT) ผิดความหมายในนโยบายยกเลิก (V1) | เป็นไปไม่ได้โดยโครงสร้าง: นโยบาย render จาก structured tiers ไม่ผ่าน MT (ADR-06 ชั้น 2) — MT ใช้กับ prose เท่านั้นและติดป้ายจนกว่า review | ADR-06 V2, UX-PR-08 |
