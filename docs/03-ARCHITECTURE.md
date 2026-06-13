---
version: 3.1.0
status: Draft
last_updated: 2026-06-13
depends_on: [README.md, 01-PRD.md, 02-UX-STRATEGY.md, 05-THAI-MARKET-COMPLIANCE.md]
---

# 03 — System Architecture — Asiavoy

> HOW ของแพลตฟอร์ม — ทุกการตัดสินใจสำคัญเขียนเป็น ADR (§17) · Adapter contract ฉบับเต็มอยู่ [doc 04](04-SUPPLIER-INTEGRATION.md) · คุณภาพที่ขับการออกแบบ: **supplier-agnostic, money-safe, cost-conscious, AI-implementable** + (V2) **multi-language-by-data, channel-ready** + (V3) **AI-native-but-grounded, reward-safe, mobile-ready** + (V3.1) **funds-safe-until-served, corridor-payment-ready**
>
> **V3 (2026-06-12):** เพิ่ม modules `assistant`/`loyalty`/`community`/`trip` + §16 AI Architecture + ADR-17..21 (D-15..D-20) · ERD เพิ่ม 13 ตาราง · workers เพิ่ม 7 ตัว · adversarial scenarios เพิ่มเป็น 18 ข้อ
>
> **V3.1 (2026-06-13 — จากงานวิจัยคู่แข่ง):** เพิ่ม ADR-22 (settle-on-check-in / Asiavoy Guarantee — D-21) + ADR-23 (Local QR payment rails / corridor — D-22) · §5 saga เพิ่ม settlement sub-states · §11 partial refund + delayed capture · ERD เพิ่ม 3 ตาราง (settlements, checkin_verifications, disruption_cases) · workers เพิ่ม 3 ตัว · adversarial เพิ่มเป็น 21 ข้อ · Travel SOS (F-AI-08) ใน assistant module (D-23)

---

## 1. ภาพรวมระบบ (C4 — Container Level)

```mermaid
flowchart TB
    subgraph Clients
        WEB["🌐 Web (Next.js SSR + PWA)<br/>ลูกค้า — multi-language (D-14)"]
        ADM["🛠️ Admin Web (Refine)<br/>ทีม ops/marketing"]
        EXTW["🏨 Extranet-lite Web (V1)<br/>โรงแรม/operator สัญญาตรง"]
        CHP["🔗 Channel Partners (V1)<br/>ผ่าน Channel API"]
        APP["📱 Mobile App (V2+ — React Native)<br/>ADR-20"]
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
        AST["assistant module (V3)<br/>Voy: bot+concierge"]
        LOY["loyalty module (V3)<br/>points/stamps/tiers"]
        COM["community module (V3/V2)<br/>feed + moderation"]
        TRP["trip module (V3/V1)<br/>Trip Plans"]
    end
    subgraph Data
        PG[("PostgreSQL 16<br/>source of truth")]
        RD[("Redis<br/>cache + BullMQ")]
        MS[("Meilisearch<br/>search index")]
        S3[("S3 + CDN<br/>รูป/voucher PDF/UGC media")]
    end
    subgraph External
        SUPP["Suppliers<br/>direct hotels/operators · Mock · adapter ภายนอก"]
        PSP["PSP (Opn)<br/>card·PromptPay·Alipay+/UnionPay (V1)"]
        GMAP[Google Maps]
        LINE["LINE Platform<br/>(+ Messaging API bot — V1)"]
        MAIL[Email/SMS]
        MT["MT Provider<br/>(แปลภาษา — V1)"]
        LLM["LLM Provider (V3)<br/>Claude API ผ่าน abstraction"]
    end
    WEB --> GW
    ADM --> GW
    EXTW --> GW
    CHP --> GW
    APP --> GW
    GW --> SRCH & CAT & PRC & BKG & PAYM & IDEN & ADMM & AFF & CHN & AST & LOY & COM & TRP
    CAT --> MT
    BKG --> SUP
    SRCH --> MS
    BKG & PAYM & NOTI & AST & LOY & COM --> RD
    Backend --> PG
    SUP <--> SUPP
    PAYM <--> PSP
    NOTI --> LINE & MAIL
    AST <--> LLM
    AST -.->|"tool-use ผ่าน REST /v1 เดียวกัน"| GW
    WEB --> GMAP
```

**ตัดสินใจหลัก:** Backend เดียวแบบ **modular monolith** (ADR-14) — module คุยกันผ่าน interface ภายใน ห้าม import ข้าม module ตรงๆ → แตกเป็น service ภายหลังได้โดย boundary ไม่พัง · **AI เป็น additive layer:** `assistant` module ล่ม/ถูกปิด = funnel หลักทำงาน 100% (NFR-10) — ไม่มี module ใดเรียกเข้า `assistant` (ลูกศรไหลออกทางเดียว)

## 2. Tech Stack — Trade-off Analysis (ADR-10)

เกณฑ์ถ่วงน้ำหนักตามบริบทจริง: ทีม 2-4 คน + AI coding agents (A-03), I/O-bound workload (รอ supplier/PSP/LLM), หาคนในไทยได้

| เกณฑ์ (น้ำหนัก) | NestJS/TypeScript | Go (chi/echo) | FastAPI (Python) |
|------------------|-------------------|----------------|-------------------|
| AI-codegen คุณภาพ/ecosystem ตัวอย่าง (×3) | ★★★ เยอะสุด ทั้ง pattern และ SDK | ★★ | ★★★ |
| ภาษาเดียวกับ Frontend — shared types (×3) | ★★★ (TS ทั้ง stack + OpenAPI gen) | ★ | ★ |
| SDK ไทย: Omise/2C2P, LINE (×2) | ★★★ official/community ครบ | ★★ ต้องเขียนเองบางตัว | ★★ |
| ตลาดแรงงาน dev ไทย (×2) | ★★★ ใหญ่สุด | ★★ เล็กแต่คุณภาพสูง | ★★★ |
| Performance / resource (×1) | ★★ พอเหลือเฟือสำหรับ I/O-bound | ★★★ | ★★ |
| Type safety + DX โครงสร้างใหญ่ (×2) | ★★★ | ★★★ | ★★ |
| **คะแนนถ่วงน้ำหนัก** | **37/39** | **27/39** | **29/39** |

**คำตัดสิน:** **NestJS + TypeScript** · Frontend **Next.js 15 (App Router, SSR + PWA)** · Admin **Refine + Vite** · Monorepo **pnpm workspaces + Turborepo** (`apps/web`, `apps/admin`, `apps/api`, `apps/extranet` (V1), **`apps/mobile` (V2+ — React Native/Expo, ADR-20)**, `packages/contracts`, `packages/ui`, **`packages/tokens` (design tokens — UX §1.1)**)

**Re-score trigger (OQ-08):** ถ้าทีมจริงถนัด Go ≥ 2 คน หรือ load จริงชน CPU-bound → ทบทวน ADR-10 ใหม่

## 3. System Decomposition (modules + ownership)

| Module | หน้าที่ | เป็นเจ้าของตาราง | Feature IDs |
|--------|---------|-------------------|-------------|
| `search` | autocomplete, ผลค้นหา, sync Meilisearch | (อ่านอย่างเดียว + index) | F-CORE-01..03 |
| `catalog` | content โรงแรม/ทัวร์/destination (+transfer/restaurant V2), override, translation pipeline, SEO pages | properties, room_types, rate_plans, tour_products, tour_sessions, **transfer_products, restaurant_products (V2)**, destinations, content_overrides, content_translations, locale_aliases | F-HTL-01, F-TUR-01, F-TRP-03/04 (content), F-CORE-13/16, F-ADM-06/07 |
| `pricing` | markup engine, season, VAT mode, quote pricing, all-in sell price | markup_rules, seasons, rate_snapshots | F-CORE-04, BR-MKP, F-ADM-01 |
| `booking` | state machine, saga, quotes, allotment, reviews gate · **(V3.1) check-in verification + disruption case** | bookings, booking_items, booking_guests, booking_state_transitions, quotes, allotments, allotment_holds, reviews, **checkin_verifications, disruption_cases** | F-CORE-05/06/08/09/14/17, BR-ALT, BR-CXL, BR-TRP-02/03, **F-GRT-02/03/04, BR-GRT** |
| `payment` | PSP abstraction, webhook, refunds, recon · **(V3.1) settle-on-check-in + partial refund + Local QR rails** | payments, refunds, psp_webhook_events, **settlements** | F-CORE-07, C-PAY, **F-GRT-01, BR-GRT-01** |
| `supplier-gateway` | adapter ทุกตัว + circuit breaker + health | suppliers, supplier_requests(log) | doc 04 ทั้งฉบับ, F-ADM-02 |
| `identity` | ลูกค้า auth, admin auth+RBAC, supplier auth (V1), consent | users, admin_users, supplier_users, auth_identities, otp_challenges, consent_logs | F-CORE-10/15, F-ADM-09, F-EXT-01 |
| `notification` | email/SMS/LINE templates + ส่ง + log | notifications | F-CORE-08/11 |
| `promotion` | coupon engine | coupons, coupon_redemptions | F-CORE-18, BR-CPN, F-ADM-05 |
| `compliance` | tax invoice fields, DSR, audit | tax_invoice_profiles, audit_log | F-CORE-12, F-ADM-11 |
| `admin` | ops console backend: คิว CONFIRM_FAILED/refund, reports | (อ่าน/สั่งผ่าน service ของ module อื่น) | F-ADM-03/04/08 |
| `affiliate` | attribution, Affiliate Commission ledger + **Commission Tier (V3)**, payout batch, fraud flags | affiliates, affiliate_links, affiliate_clicks, affiliate_commissions, affiliate_payouts, **affiliate_tier_status (V3)** | F-AFF-01..06, BR-AFF, BR-TIER, F-ADM-12 |
| `channel` (V1) | Channel Partner: API keys, attribution, ส่วนแบ่ง, webhook, settlement | channel_partners, channel_api_keys, channel_settlements | F-CHN-01..05, BR-CHN |
| **`assistant` (V3)** | Voy ทุก surface: chat session orchestration, grounding pipeline, tool-use ผ่าน REST /v1, Human Handoff, cost guard, kill switch, knowledge base ของ Support Bot · **(V3.1) Travel SOS crisis routing (F-AI-08) — สร้าง disruption case ผ่าน booking module + Price Confidence (F-AI-09)** | chat_sessions, chat_messages, ai_tool_invocations, handoff_tickets (+ `severity` crisis), ai_knowledge_entries, ai_usage_daily | F-AI-01..09, BR-AI, F-ADM-15 |
| **`loyalty` (V3)** | Voy Points ledger (earn/burn/expire/clawback), Travel Stamps, Member Tiers, liability report | points_ledger, stamp_catalog, user_stamps, member_tier_status, tier_rules, loyalty_campaigns | F-LOY-01..05, BR-PTS, F-ADM-13 |
| **`community` (V3 — เปิด V2)** | Travel Feed: posts/likes/comments/follows, share card render, report + moderation pipeline | community_posts, post_media, post_likes, post_comments, follows, post_reports, moderation_queue | F-COM-01..05, BR-COM, F-ADM-14 |
| **`trip` (V3 — เปิด V1)** | Trip Plan CRUD + share token + จองทั้งชุด (ประสาน booking module quote หลายชิ้น) | trip_plans, trip_plan_items | F-TRP-01..04, BR-TRP |

**กฎ boundary (lint บังคับ):** module อื่นเรียกผ่าน exported service interface เท่านั้น · ห้าม query ตารางข้าม module · event ภายในใช้ outbox pattern (`outbox_events` → BullMQ) · **`assistant` เป็น leaf module:** เรียก module อื่นผ่าน REST /v1 (เหมือน client ภายนอก — ADR-17) ไม่ใช่ internal interface และไม่มีใครเรียกเข้า

## 4. Supplier Adapter Layer (สรุป — สเปกเต็ม doc 04)

ทุก supplier implement interface เดียว: `search → quote → hold? → confirm(idempotencyKey) → cancel` + capability flags — booking module ไม่รู้จัก supplier รายใดเป็นการเฉพาะ · supply หลักของ MVP คือ direct contract (**DirectInventoryAdapter** — D-12) · **V3: vertical ใหม่ (transfer/restaurant — D-18) เข้า canonical model เดียวกัน ผ่าน DirectInventoryAdapter เดิม (ADR-21) — booking module ไม่ต้องรู้ว่ามี vertical เพิ่ม**

- **Anti-corruption:** payload ดิบเก็บใน `supplier_requests.raw_response` (JSONB) — ห้ามโครงสร้าง supplier รั่วเข้า domain model
- **Resilience:** timeout budget ต่อ operation, retry เฉพาะ idempotent ops, circuit breaker ต่อ supplier, health → F-ADM-02
- **ลำดับ adapter:** ① Mock Supplier (deterministic + fault injection) ② DirectInventoryAdapter (supply จริง MVP) ③ adapter ภายนอกเมื่อมีดีล (conformance doc 04 A7 บังคับ)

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
    CONFIRMING --> CONFIRMED: supplier ตอบสำเร็จ
    CONFIRMING --> CONFIRM_FAILED: error/timeout/SLA breach
    CONFIRM_FAILED --> CONFIRMING: auto-retry (สูงสุด 3 ครั้ง backoff)
    CONFIRM_FAILED --> OPS_REVIEW: retry หมด → คิว F-ADM-03
    OPS_REVIEW --> CONFIRMED: manual confirm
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

**V3 — Trip Plan หลาย item (BR-TRP-03):** state machine นี้ทำงาน*ราย Booking Item* เมื่อ booking มาจาก Trip Plan — item หนึ่ง CONFIRM_FAILED ถาวร = refund เฉพาะ item นั้น (partial refund บน payment เดียว) item อื่นเดินต่อ · invariant #1 ขยายเป็น "ทุก item ที่เงินถูก capture ต้องมี supplier confirmation หรือ refund record ของ item นั้น"

**V3.1 — Settle-on-Check-in / Asiavoy Guarantee (ADR-22):** หลัง `CONFIRMED`/`VOUCHERED` มี **settlement sub-track แยกจาก booking state** (ไม่ปนกับ saga ของลูกค้า): `FUNDS_HELD` → (Check-in Verification สำเร็จ F-GRT-02) → `SETTLE_DUE` → (worker `settle-on-checkin`) → `SETTLED` · ระหว่าง `FUNDS_HELD` ถ้าเกิด **Disruption** (เปิด `disruption_cases`) → resolve เป็น refund/rebook ได้**ฝ่ายเดียว**เพราะยังไม่ `SETTLED` (BR-GRT-02) — ต่างจาก refund หลัง settle ที่ต้องดึงเงินคืนจาก supplier · **method-dependent:** บัตร `FUNDS_HELD` = authorized (capture ตอน check-in); PromptPay `FUNDS_HELD` = เงินใน merchant account เรา (ปล่อยตอน check-in) · MVP: ข้าม sub-track นี้ (settle ตามรอบเดิม) จนเปิด F-GRT (OQ-18) — แต่ `checkin_verifications` เก็บได้ตั้งแต่แรกเพื่อไม่ retrofit

**Invariant เพิ่ม (V3.1):** 7. **ห้าม settle ให้ supplier ก่อน Check-in Verification** (ยกเว้น exception ในสัญญา + ledger) — recon job เช็คทุกชั่วโมง: `settlements` ที่ `SETTLED` ต้องมี `checkin_verifications` ผูก (หรือ exception flag) มิฉะนั้น business alert

**Invariants (ทุกตัวมี test):**
1. ห้ามมี booking/booking item ที่เงินถูก capture แต่ไม่มีทั้ง supplier confirmation และ refund record (recon job ทุกชั่วโมง)
2. ทุก transition เขียน `booking_state_transitions` — append-only (NFR-08)
3. `confirm` ส่ง idempotency key เสมอ — booking ซ้ำที่ supplier = บั๊ก P0
4. Transition ทำใน DB transaction เดียวกับ side-effect ผ่าน outbox
5. Voucher ออกได้จากสถานะ CONFIRMED ขึ้นไปเท่านั้น
6. **(V3)** Points/Affiliate Commission accrue ได้จาก COMPLETED เท่านั้น และทุกการเปลี่ยนยอดต้องมี ledger entry (BR-PTS-08/BR-AFF-06)

**Worker (BullMQ):** `confirm-booking`, `confirm-sla-watchdog`, `issue-voucher`, `send-notification`, `process-psp-webhook`, `release-expired-holds`, `sync-search-index`, `reconciliation`, `accrue-affiliate-commission`, `affiliate-payout-batch`, (V1) `translate-content`, (V1) `channel-webhook-dispatch`, (V1) `channel-settlement-batch` · **V3 ใหม่:** `accrue-points` + `clawback-points` (ฟัง COMPLETED/CANCELLED/REFUNDED ผ่าน outbox — BR-PTS-02/06), `expire-points` (รายวัน: FIFO expiry + enqueue แจ้งเตือนล่วงหน้า 30 วัน — BR-PTS-04), `recompute-tiers` (รายวัน: Member Tier + Commission Tier — BR-TIER-02), `award-stamps` (ฟัง COMPLETED — F-LOY-02), (V2) `moderate-content` (AI pre-screen → moderation_queue — F-AI-07), `ai-usage-rollup` (รายชั่วโมง: token cost → `ai_usage_daily` + cost guard check — BR-AI-06), `chat-retention` (รายวัน: ลบ/anonymize chat log ตาม C-AI-02) · **V3.1 ใหม่:** `settle-on-checkin` (ฟัง Check-in Verification → capture บัตร/settle PromptPay ให้ supplier — F-GRT-01), `checkin-auto-confirm` (เลยเวลาเช็คเอาท์ + ไม่มี disruption → ยืนยันเช็คอินอัตโนมัติ ปลด settle), `disruption-watchdog` (ฟัง `disruption_cases` เปิด → SLA timer + escalate เข้า Travel SOS/ops, ปิดเคส = refund/rebook + audit — F-GRT-03), `guarantee-recon` (รายชั่วโมง: invariant #7 — `SETTLED` ทุกรายการต้องมี check-in หรือ exception)

## 6. Rate Caching & Revalidation (ADR-02)

| Layer | Cache | TTL | หมายเหตุ |
|-------|-------|-----|----------|
| ผลค้นหา (list ราคา "เริ่มต้น") | Redis | 10 นาที (config/supplier) | key: dest+dates+occupancy+supplier · single-flight |
| Availability calendar | Redis | 15 นาที | ปฏิทินราคา/รอบทัวร์ |
| Content (รูป/คำบรรยาย) | Redis + CDN | 24 ชม. | sync รายคืน + invalidate |
| **Quote (ก่อนจ่าย)** | **ไม่ cache — live เสมอ** | persist ใน DB, อายุ 20 นาที | กฎเหล็ก: confirm ได้เฉพาะราคาใน quote ที่ยัง valid |
| **(V3) Grounding context ของ Voy** | Redis | เท่า content cache | คำตอบที่*อ้างราคา/availability* ห้ามใช้ cache ชั้นนี้ — ต้องเรียก search/quote API จริงเสมอ (BR-AI-02) — cache ใช้ได้กับ FAQ/นโยบาย structured เท่านั้น |

ราคาใน cache ทุกจุดติด timestamp → UI แสดง "อัปเดต {x} นาทีที่แล้ว" เมื่อ degrade

## 7. Data Architecture & ERD (ADR-07)

PostgreSQL 16 — เงินเก็บ **integer สตางค์** (C-LOC-03) · เวลาเก็บ **UTC timestamptz** + `local_tz` ของ property · JSONB เฉพาะ payload supplier และ field ยืดหยุ่นที่ไม่ query

```mermaid
erDiagram
    suppliers ||--o{ properties : supplies
    suppliers ||--o{ tour_products : supplies
    properties ||--o{ room_types : has
    room_types ||--o{ rate_plans : has
    tour_products ||--o{ tour_sessions : has
    destinations ||--o{ properties : contains
    users ||--o{ bookings : places
    quotes ||--|| bookings : becomes
    bookings ||--o{ booking_items : contains
    bookings ||--o{ booking_state_transitions : logs
    bookings ||--o{ payments : paid_by
    payments ||--o{ refunds : refunded_by
    markup_rules }o--|| seasons : scoped_by
    allotments ||--o{ allotment_holds : holds
    coupons ||--o{ coupon_redemptions : redeemed
    bookings ||--o{ reviews : reviewed_by
    affiliates ||--o{ affiliate_commissions : earns
    bookings ||--o| affiliate_commissions : attributes
    channel_partners ||--o{ bookings : sources
    properties ||--o{ content_translations : localized_in
    users ||--o{ points_ledger : earns
    bookings ||--o| points_ledger : generates
    users ||--o{ user_stamps : collects
    stamp_catalog ||--o{ user_stamps : defines
    users ||--|| member_tier_status : has
    users ||--o{ chat_sessions : opens
    chat_sessions ||--o{ chat_messages : contains
    chat_sessions ||--o{ ai_tool_invocations : audits
    chat_sessions ||--o| handoff_tickets : escalates
    users ||--o{ trip_plans : owns
    trip_plans ||--o{ trip_plan_items : contains
    trip_plans ||--o| bookings : booked_as
    users ||--o{ community_posts : authors
    bookings ||--o{ community_posts : verifies
    community_posts ||--o{ post_media : has
    community_posts ||--o{ post_likes : liked
    community_posts ||--o{ post_comments : commented
    users ||--o{ follows : follows
    community_posts ||--o{ post_reports : reported
    post_reports ||--o| moderation_queue : queues
```

**ตารางหลัก + คอลัมน์ชี้ขาด (เดิมจาก V2 คงไว้ทั้งหมด — แสดงเฉพาะที่เพิ่ม/แก้ใน V3):**

| ตาราง | คอลัมน์ที่ห้ามพลาด |
|--------|----------------------|
| `bookings` (V3 เพิ่ม) | `trip_plan_id?` (booking จาก Trip Plan), `points_redeemed_satang` (ส่วนลดจากแต้ม — BR-PTS-03) |
| `booking_items` (V3 เพิ่ม) | `vertical` ขยาย enum: hotel/tour/**transfer/dining** · `item_state` (saga ราย item — BR-TRP-03) · `refunded_satang` (partial refund) |
| **`settlements` (V3.1)** | `booking_item_id`, `supplier_id`, `amount_satang`, `state` (funds_held/settle_due/settled/refunded), `checkin_verification_id?`, `settled_at?`, `exception_reason?` — **append-only state log; settle ได้เมื่อมี check-in หรือ exception (BR-GRT-01, invariant #7)** · index `(state)` partial `WHERE state='funds_held'` |
| **`checkin_verifications` (V3.1)** | `booking_item_id`, `method` (supplier_extranet/guest_qr/auto_confirm), `verified_at`, `verified_by` (supplier/guest/system), `geo?`/`device?` (กรณี guest QR) — trigger ปลด settlement (F-GRT-02) |
| **`disruption_cases` (V3.1)** | `booking_item_id`, `opened_by` (guest/ops/voy-sos), `category` (not_found/not_as_advertised/overbooked/cancelled/other), `evidence` JSONB (รูป/พิกัด/เวลา), `state` (open/resolving/resolved_refund/resolved_rebook/rejected), `sla_due_at`, `resolved_by?`, `resolution` JSONB — ทุก action audit (F-GRT-03, BR-GRT-02/03) · partial index `WHERE state='open'` |
| `payments` (V3.1 เพิ่ม) | `capture_mode` (immediate/on_checkin — บัตร), `qr_rail?` (promptpay/duitnow/qris/paynow/upi — Local QR, C-PAY-11), `partial_refunds[]` (อ้าง refunds หลายรายการบน charge เดียว — BR-TRP-03/C-PAY-09) |
| **`points_ledger`** | `user_id`, `entry_type` (earn/redeem/expire/clawback/adjust/restore), `amount` (+/- integer Points), `booking_id?`, `expires_at?` (เฉพาะ earn), `status` (pending/available), `reason?` — **append-only เหมือน affiliate_commissions (ADR-18); balance = SUM ไม่ใช่ field** · index `(user_id, expires_at)` สำหรับ FIFO expiry |
| **`stamp_catalog`** | `code` (จังหวัด 77 + ประเภทประสบการณ์), `name_i18n`, `artwork_url`, `criteria` JSONB (province/experience_type) |
| **`user_stamps`** | `user_id`, `stamp_id`, `booking_id` (ที่มาจริงเสมอ — F-LOY-02), `awarded_at` · UNIQUE(user_id, stamp_id) |
| **`member_tier_status`** | `user_id`, `tier` (member/explorer/voyager), `computed_at`, `bookings_12mo`, `spend_12mo_satang`, `next_review_at` — คำนวณโดย `recompute-tiers` (snapshot ไม่ใช่ view — เพื่อแจ้งเตือนก่อนเลื่อนลง) |
| **`affiliate_tier_status`** | `affiliate_id`, `commission_tier` (starter/rising/pro), `rate_pct`, `bookings_90d`, `markup_90d_satang`, `computed_at` (BR-TIER) — rate snapshot ตอน accrue อยู่ใน `affiliate_commissions.rate_pct` เดิม |
| **`chat_sessions`** | `user_id?` (null = guest), `surface` (web/line/extranet/admin), `assistant_kind` (support/concierge/listing/ops), `locale`, `started_at`, `ended_at?`, `csat?`, `retention_until` (C-AI-02) |
| **`chat_messages`** | `session_id`, `role` (user/assistant/system-note), `content`, `grounding_refs` JSONB (component/data ที่ใช้ตอบ — audit BR-AI-02), `tokens_in/out`, `created_at` — PII scrub ตอน retention |
| **`ai_tool_invocations`** | `session_id`, `tool` (search/quote/policy_render/booking_status/trip_draft...), `request` JSONB, `response_summary` JSONB, `latency_ms`, `auth_scope` — **audit ทุก tool call ของ AI (read-only + draft เท่านั้น — BR-AI-04)** |
| **`handoff_tickets`** | `session_id`, `user_id?`, `booking_ref?`, `transcript_snapshot`, `status` (open/claimed/resolved), `claimed_by?`, `sla_due_at`, `created_at` (M-18) |
| **`ai_knowledge_entries`** | `key`, `locale`, `content`, `status` (draft/published), `updated_by` — FAQ/วิธีใช้ที่ ops ดูแลผ่าน F-ADM-15 |
| **`ai_usage_daily`** | `date`, `assistant_kind`, `model`, `tokens_in`, `tokens_out`, `cost_satang_est`, `sessions` — ขับ dashboard F-ADM-08 + cost guard BR-AI-06 |
| **`trip_plans`** | `owner_user_id`, `title`, `date_from/to`, `party` JSONB, `share_token` (read-only link), `status` (draft/booked/archived), `booked_booking_id?` |
| **`trip_plan_items`** | `trip_plan_id`, `day_index`, `position`, `vertical`, `product_ref`, `rate_ref?`, `pax` JSONB, `price_snapshot_satang` + `snapshot_at` (BR-TRP-01) |
| **`community_posts`** | `author_user_id`, `booking_id` (NOT NULL — verified by design BR-COM-01), `body`, `province_code`, `status` (pending_review/published/hidden/removed), `quality_score`, `published_at` — soft-delete (BR-COM-05) |
| **`post_media`** | `post_id`, `s3_key`, `order`, `moderation_status` |
| **`post_likes` / `post_comments` / `follows`** | composite UNIQUE กันซ้ำ · comments: `body`, `status` (เหมือน post) · follows: `follower_id`, `creator_user_id` |
| **`post_reports`** | `post_id?/comment_id?`, `reporter_user_id`, `category` (spam/scam/inappropriate/rights), `created_at` |
| **`moderation_queue`** | `target_type/target_id`, `source` (report/ai_screen/first_post/random), `ai_risk_score?`, `ai_reason?`, `status` (pending/approved/hidden/removed), `decided_by?`, `decided_at`, `takedown_record` JSONB (C-UGC-01) |
| **`transfer_products` (V2)** | `operator_supplier_id`, `route` (from/to geo+name), `vehicle_class`, `max_pax`, `max_bags`, `operator_license_no` (C-TRN-01), `insurance_ref` |
| **`restaurant_products` (V2)** | `partner_supplier_id`, `name_i18n`, `geo`, `cuisine_codes[]`, `sessions` ใช้ pattern `tour_sessions` (allotment ภายใน), `voucher_type` (table/dining_voucher) |

**Index วิกฤต (V3 เพิ่ม):** `points_ledger(user_id, status, expires_at)` · `chat_sessions(retention_until)` สำหรับ `chat-retention` · `community_posts(province_code, status, published_at)` สำหรับ feed/SEO · partial index `moderation_queue WHERE status='pending'` · `handoff_tickets(status, sla_due_at)`

## 8. Search Infrastructure (ADR-05)

**Meilisearch** — ตัดคำไทย + typo tolerance out-of-the-box (F-CORE-01) · indexes: `properties`, `tours`, `destinations` (+ `restaurants` V2, `community_posts` V2 — ค้นโพสต์ตามจังหวัด) · sync จาก Postgres ผ่าน outbox + full reindex รายคืน · geo-search รองรับ map view · multi-locale ผ่าน `content_translations` + `locale_aliases` · **V3: Voy Concierge ใช้ search index เดียวกันผ่าน REST API — ไม่มี search ชุดที่สองสำหรับ AI**

## 9. API Style (ADR-08)

- **REST + OpenAPI 3.1, contract-first** — spec คือ source of truth ใน `packages/contracts` → gen TS client ให้ web/admin/**mobile (ADR-20)**/**Voy tool definitions (ADR-17)**
- Versioning: path `/v1` · Pagination: cursor-based · Rate limit: Redis sliding window (เข้มพิเศษที่ OTP + search + **chat endpoints**)
- **Error envelope เดียวทั้งระบบ:** `{ "error": { "code": "SOLD_OUT", "message": "...", "details": {}, "traceId": "..." } }`
- **Idempotency-Key header บังคับ** ที่ `POST /v1/bookings`, `POST /v1/payments`, `POST /v1/refunds`, **`POST /v1/points/redeem` (ผ่าน checkout)** (NFR-07)
- **V3 endpoints ใหม่ (สรุป):** `/v1/assistant/sessions|messages` (SSE streaming), `/v1/points`, `/v1/stamps`, `/v1/trips`, `/v1/community/posts|likes|comments|follows|reports` — ทั้งหมดอยู่ใน contract เดียวกัน → Channel Partner/mobile ใช้ได้ทันทีตาม scope

## 10. AuthN / AuthZ (ADR-09)

| | ลูกค้า | แอดมิน |
|---|---|---|
| วิธี login | OTP email/SMS (passwordless) + LINE Login + Google OAuth | username/password + TOTP 2FA บังคับ |
| Session | JWT access 15 นาที + refresh rotation 30 วัน (httpOnly secure cookie) | refresh 8 ชม. + re-auth สำหรับ action การเงิน |
| Guest | `guest_token` (signed, scope = booking เดียว) → claim ทีหลัง | — |
| AuthZ | resource owner เท่านั้น | RBAC: SuperAdmin/Ops/Finance/Marketing/Content/**Moderator (V3)** |
| แยก realm | `users` | `admin_users` คนละตาราง คนละ JWT issuer คนละ subdomain |

**V3 — AI auth:** Voy ทำงานภายใต้ **token ของ user ใน session นั้น** (หรือ guest scope) — tool call ทุกครั้งผ่าน authorization เดียวกับที่ user คนนั้นเรียกเองได้ · ไม่มี "service account ของ AI" ที่เห็นข้อมูลข้าม user (กัน prompt injection ขโมยข้อมูล — adversarial #14) · Ops Copilot ใช้ scope ของ admin คนที่เปิดใช้ (RBAC เดิม)

## 11. Payment Architecture (ADR-04)

Interface ภายใน `PaymentProvider`: `createCharge(method, amountSatang, idempotencyKey)` · `authorize/capture/void` · `refund(chargeId, amountSatang, idempotencyKey)` · `parseWebhook(sig, raw)`

- เริ่มด้วย **Opn (Omise)** ตัวเดียวหลัง interface — ยืนยัน PromptPay refund API ใน OQ-07
- บัตร = hosted fields/redirect ของ PSP เท่านั้น → PCI SAQ-A — ห้ามมี input บัตรใน DOM เรา
- Webhook pipeline: verify signature → insert UNIQUE event → enqueue → idempotent processor
- ห้ามเชื่อ redirect/return URL เป็นสัญญาณจ่ายสำเร็จ — ความจริงมาจาก webhook + GET charge
- Reconciliation job รายวัน: settlement ↔ `payments`
- **(V3) Voy Points = ส่วนลด ไม่ใช่ tender:** ยอด charge ที่ส่ง PSP = ยอดหลังหักแต้มแล้ว · partial refund ราย item (BR-TRP-03) ใช้ `refund(chargeId, amountSatang)` หลายครั้งบน charge เดียว — PSP ที่เลือกต้องรองรับ partial refund (เพิ่มใน OQ-07 checklist)
- **(V3.1) Settle-on-Check-in / Guarantee (ADR-22):** `PaymentProvider` เพิ่มความสามารถ **delayed capture** — บัตร: `authorize` ตอนจอง, `capture` ตอน Check-in Verification (refundable rate), `void` ฟรีถ้าไม่เช็คอิน · PromptPay: เงินเข้า merchant account ทันที (capture-at-book) → `settlements` คุมจังหวะปล่อยให้ supplier ตอนเช็คอิน (เราจ่าย supplier เองตามรอบ settlement — ไม่ใช่ PSP จ่ายตรง) · Disruption ระหว่าง `funds_held` = `void`(บัตร)/`refund`(PromptPay) ฝ่ายเดียวได้ · **เราไม่เป็น escrow agent — ใช้ delayed-capture ของ PSP ที่มี license + merchant account ของเราเอง (C-PAY-10)** — OQ-18 ยืนยัน PSP รองรับ delayed capture + กฎหมาย
- **(V3.1) Local QR rails (ADR-23):** เพิ่ม method ใต้ PSP abstraction: DuitNow/QRIS/PayNow/UPI ผ่าน acquirer ไทยที่เป็น scheme member — `parseWebhook` + reconciliation เหมือน PromptPay (push, capture ทันที) · settle THB เสมอ · True Price: แสดงราคา = ชาร์จ ไม่มี markup FX (acquirer แปลงที่อัตราเครือข่าย) · core booking/pricing ไม่เปลี่ยน (method ใหม่ใต้ interface เดิม — เหมือน Alipay+/UnionPay ใน V2)

## 12. Multi-language & Multi-currency (ADR-06 — V2)

(คงเดิมจาก V2 ทั้งหมด — โมเดล 3 ชั้น: UI catalogs / structured render / MT+review · fallback chain · THB-only ledger · formatter กลาง)

**V3 เพิ่ม:** Voy ตอบทุก locale ที่เปิด (D-14) โดย**ชั้นที่ 2 (structured render) คือแหล่งคำตอบของ AI ด้วย** — นโยบาย/เงื่อนไขที่ Voy ส่งให้ลูกค้าเป็น component ที่ render จาก structured data ตาม locale ไม่ใช่ข้อความที่โมเดลแปล (BR-AI-02, adversarial #13/#15 ปิดด้วยโครงสร้างเดียวกัน)

## 13. Deployment & Infra (ADR-12)

| | MVP (งบ A-04: ≤35k บาท/เดือน) | เมื่อโต |
|---|---|---|
| Region | AWS ap-southeast-7 (Bangkok) — PDPA + latency | เท่าเดิม |
| Compute | EC2/Lightsail 1 เครื่อง + Docker Compose (api, admin, meilisearch, redis) | ECS Fargate แยก service |
| Web | Vercel (Next.js SSR + CDN) | self-host ถ้า cost บีบ |
| DB | RDS PostgreSQL + PITR — **managed เสมอ** | scale up + read replica |
| CDN/WAF | Cloudflare | เท่าเดิม |
| CI/CD | GitHub Actions: lint→test→build→deploy + **Lighthouse CI (performance budget NFR-11 เป็น gate)** | + canary |
| Environments | dev · staging (Mock Supplier + PSP sandbox + **LLM กับ eval suite**) · prod | + load-test env |
| Secrets | SSM Parameter Store (รวม LLM API key) | Vault ถ้าทีมโต |
| **(V3) AI cost** | budget cap รายวันผ่าน config + alert (BR-AI-06) — ดูประมาณการใน §16.5 | ปรับ routing/cache ตามข้อมูลจริง (OQ-13) |

## 14. Observability (ADR-13)

- **Logs:** pino JSON — ทุก log บน booking funnel มี `bookingRef` + `traceId` · **chat ทุก log มี `chatSessionId` (ไม่ log เนื้อหาข้อความใน app log — อยู่ใน DB ตาม retention)**
- **Errors:** Sentry (web + api) — release tagging
- **Traces:** OpenTelemetry เฉพาะ booking path + **AI tool-use path (message→tools→response)**
- **Uptime:** `/healthz` + synthetic booking บน staging ทุก 30 นาที
- **Business Alerts (สำคัญกว่า CPU alert):** ① supplier error rate > 10%/5 นาที ② confirm-failure > 2%/ชม. ③ PSP webhook lag > 5 นาที ④ search p95 > 5s ⑤ refund ค้างเกิน SLA · **V3 เพิ่ม:** ⑥ AI cost รายวัน > budget 80% (BR-AI-06) ⑦ handoff ค้างเกิน SLA (M-18) ⑧ points liability โตผิดปกติ >X%/วัน (BR-PTS-08) ⑨ moderation queue ค้าง > SLA (M-22) · **V3.1 เพิ่ม:** ⑩ disruption case เปิดเกิน SLA / Travel SOS crisis ไม่ถึงคนใน 60 วิ (M-23/M-25) ⑪ `settlements` ละเมิด invariant #7 (settle ก่อน check-in) หรือ funds_held ค้างผิดปกติ (adversarial #20) ⑫ Local QR recon drift (adversarial #21) — ทุก alert → LINE/Slack ทีม ops

## 15. Security & Compliance Architecture

- **PCI:** SAQ-A — ข้อมูลบัตรไหล browser→PSP ตรง
- **PDPA data map (V3 เพิ่มแถว):**

| ข้อมูล | ตาราง | ฐานกฎหมาย | ส่งให้ใคร | เก็บนาน |
|--------|--------|------------|-----------|---------|
| ชื่อ/ติดต่อผู้จอง+ผู้เข้าพัก | users, booking_guests | สัญญา | Supplier (DPA) | ≥5 ปี (ภาษี) |
| เลขผู้เสียภาษี/ที่อยู่ | tax_invoice_profiles | หน้าที่ตามกฎหมาย | กรมสรรพากร | ≥5 ปี |
| พฤติกรรม/การตลาด | consent_logs + analytics | consent | — | จนถอน consent |
| ข้อมูลบัตร | **ไม่มีในระบบเรา** | — | PSP เท่านั้น | — |
| **(V3) Chat log (Voy)** | chat_sessions/messages | สัญญา (support) + consent (ปรับปรุงบริการ) | **LLM provider เท่าที่จำเป็นต่อการตอบ + DPA + no-training (C-AI-02)** | 90 วัน → anonymize (config — `chat-retention`) |
| **(V3) UGC (โพสต์/รูป)** | community_posts/post_media | consent (เผยแพร่โดยสมัครใจ) | สาธารณะตามที่ผู้ใช้เลือก | จนลบ/ถอน + เก็บหลักฐาน takedown ตามกฎหมาย (C-UGC-01) |
| **(V3) Points/Tier** | points_ledger, member_tier_status | สัญญา (โปรแกรมสมาชิก) | — | ตามบัญชี ≥5 ปี (liability — C-LOY-03) |

- PII encryption: คอลัมน์อ่อนไหว encrypt at rest + RDS encryption · TLS 1.2+ · append-only: `audit_log`, `booking_state_transitions`, `points_ledger`, `affiliate_commissions` · backup restore test ทุกไตรมาส

## 16. AI Architecture — Voy (V3 ใหม่ — ขยาย ADR-17)

### 16.1 หลักการ 4 ข้อ (ทุกข้อ enforce เชิงสถาปัตยกรรม ไม่ใช่แค่ prompt)

1. **Grounded by structure (BR-AI-02):** คำตอบเรื่องราคา/นโยบาย/เงื่อนไข/availability มาจาก 2 ทางเท่านั้น — (ก) tool-use เรียก REST `/v1` จริง (ข) structured component ที่ระบบ render แล้วส่งเป็นการ์ดในแชท (PolicyCard/PriceTag เดียวกับหน้าเว็บ) · โมเดลทำหน้าที่*เลือกและเรียบเรียง* ไม่ใช่*เป็นแหล่งข้อเท็จจริง* · `grounding_refs` บันทึกทุกคำตอบ — audit ย้อนได้ว่าตอบจากข้อมูลไหน
2. **Least-privilege tools (BR-AI-04):** tool ที่ลงทะเบียนให้ Voy = read + draft เท่านั้น (search, getAvailability, quote, renderPolicy, getBookingStatus [scoped], createTripDraft, prepareCart) — **ไม่มี tool จ่ายเงิน/confirm/cancel/refund อยู่ใน registry เลย** ต่อให้ prompt ถูก inject ก็ไม่มีอะไรให้เรียก · ทุก tool call วิ่งผ่าน REST /v1 ด้วย auth token ของ user ใน session (ADR-09) → row-level authorization เดิมคุมข้อมูลข้าม user
3. **Human escape hatch (BR-AI-03):** `handoff_tickets` + SLA timer เป็น first-class entity — ปุ่ม handoff ทำงานแม้ LLM ล่ม (สร้าง ticket ตรงไม่ผ่านโมเดล)
4. **Fail-open to humans, fail-closed on money:** AI ล่ม → funnel ปกติ + ช่องทางคน (NFR-10) · ข้อความที่ดูเหมือนคำสั่งเงิน → Voy ตอบด้วยลิงก์/ปุ่มไปหน้า action จริงเสมอ

### 16.2 Component view

```mermaid
flowchart LR
    subgraph assistant["assistant module"]
        ORCH["Chat Orchestrator<br/>(session, streaming SSE)"]
        ROUTE["Router<br/>(intent + model routing)"]
        TOOLS["Tool Registry<br/>(read/draft เท่านั้น — OpenAPI gen)"]
        GUARD["Guards<br/>(cost budget · rate limit · injection filter · locale)"]
        KB["Knowledge Base<br/>(ai_knowledge_entries + structured content)"]
        HND["Handoff Service<br/>(tickets + SLA)"]
    end
    LLMP["LlmProvider interface<br/>(complete · stream · toolUse)"]
    CLAUDE["Claude API<br/>(แนะนำ — ADR-17)"]
    REST["REST /v1<br/>(search·quote·policy·booking·trips)"]
    OPS["F-ADM-15 AI Console<br/>(kill switch · cost · transcripts)"]
    ORCH --> ROUTE --> LLMP --> CLAUDE
    ORCH --> GUARD
    ORCH --> TOOLS --> REST
    ORCH --> KB
    ORCH --> HND
    OPS --> ORCH
```

### 16.3 Model routing + cost control (ADR-17, OQ-13)

| งาน | Model (แนะนำ ณ มิ.ย. 2026) | เหตุผล |
|------|------------------------------|---------|
| Intent classification, ภาษา/locale detect, UGC pre-screen (F-AI-07) | `claude-haiku-4-5` (~$1/$5 ต่อ MTok in/out) | งานสั้น volume สูง — ต้นทุนต่อ call ต่ำสุด |
| Voy Support Bot (F-AI-01), Review Summary (F-AI-03), Listing Assistant (F-AI-04) | `claude-sonnet-4-6` (~$3/$15) | สมดุลคุณภาพ/ราคา สำหรับ production chat volume สูง |
| Voy Concierge (F-AI-02), Trip draft (F-TRP-02), Ops Copilot (F-AI-05) | `claude-opus-4-8` (~$5/$25) | multi-turn tool-use ซับซ้อน — มูลค่า conversion (M-19) คุ้มส่วนต่าง |

- **เทคนิคบังคับ:** streaming ทุกคำตอบ (NFR-10) · **prompt caching** กับ system prompt + tool definitions + structured knowledge (ลด input cost ได้มากเพราะ prefix คงที่ — เก็บ volatile ไว้ท้าย) · adaptive thinking สำหรับ Concierge, ปิด/effort ต่ำสำหรับ Support Bot
- **Cost guard (BR-AI-06):** เพดาน token/session + เพดานรายวันต่อ feature ใน config → แตะ 80% alert, 100% degrade (Concierge ปิด เหลือ Support Bot โหมดสั้น → ปิดทั้งหมดเหลือ FAQ + handoff) — kill switch ใน F-ADM-15 ทำงานไม่ต้อง deploy
- **ตัวเลขกรอบความคิด (ต้อง validate — OQ-13/A-08):** Support Bot session เฉลี่ย ~8 ข้อความ ≈ 15-25k tokens (รวม cache hit) ≈ 1-3 บาท/session บน Sonnet · Concierge session ~30-60k tokens ≈ 5-15 บาท/session บน Opus — เทียบ markup เฉลี่ย ~350 บาท/booking: conversion เพิ่ม 1 booking ครอบ session จำนวนมาก แต่ต้องวัดจริง

### 16.4 Prompt injection defense (adversarial #14, NFR-04)

- ข้อความ user + เนื้อหาภายนอก (รีวิว/UGC ที่ Voy สรุป) ถือเป็น untrusted เสมอ — แยกชัดจาก system instructions
- การป้องกันหลักคือ**โครงสร้าง ไม่ใช่ prompt**: ไม่มี tool อันตรายใน registry (16.1 ข้อ 2) + auth scope ราย user + ตัวเลข/นโยบายมาจาก component ฝั่งระบบ
- Output filter: ราคา/ตัวเลขที่ไม่มี `grounding_refs` → block + log · ลิงก์ใน คำตอบ = internal เท่านั้น
- Eval suite ก่อน release ทุกครั้ง (รวม injection cases + นโยบายถามตอบ 100 ข้อต่อ locale) — รันบน staging CI

### 16.5 Conversation lifecycle

เปิด session → โหลด context (user, booking ล่าสุด, หน้าปัจจุบัน) → ทุก turn: Guards → Router (intent + model) → tool-use loop (บันทึก `ai_tool_invocations`) → streaming ตอบ + การ์ด component → จบ: CSAT 1 แตะ (M-17) · handoff ทุกจุด → snapshot transcript เข้า ticket · retention ตาม C-AI-02 (`chat-retention` worker)

## 17. ADR Appendix (สรุปต่อข้อ)

| ADR | Decision | Context → Consequence |
|-----|----------|------------------------|
| ADR-01 | Supplier adapter: two-phase + capability flags + canonical model — supply MVP = DirectInventoryAdapter (D-12) | supplier ใหม่ = adapter เดียว + conformance test |
| ADR-02 | Cache ผลค้นหา TTL สั้น แต่ quote = live เสมอ | แก้ P-01/P-18 ที่ราก |
| ADR-03 | State machine + saga ต่างตามช่องทางจ่าย (บัตร auth-first, PromptPay capture-then-confirm) | PromptPay ไม่มี auth/capture → compensation จำเป็น |
| ADR-04 | PSP เดียวหลัง interface (Opn แนะนำ) | สลับ/เพิ่ม PSP ไม่แตะ booking · V3: ต้องรองรับ partial refund (Trip Plan) |
| ADR-05 | Meilisearch | ภาษาไทยไม่มีวรรคคำ → PG FTS ไม่ตอบ |
| ADR-06 (V2) | Multi-language 3 ชั้น — locale เป็น config; THB-only ledger | ภาษาที่ N ต้นทุนเกือบคงที่ · V3: ชั้น 2 เป็นแหล่งคำตอบของ Voy ด้วย |
| ADR-07 | PostgreSQL 16 + JSONB quarantine | เงิน/state ต้องการ relational integrity |
| ADR-08 | REST + OpenAPI 3.1 contract-first + Idempotency-Key | แยก FE/BE + mobile + partner + **AI tool registry gen จาก spec เดียวกัน (V3)** |
| ADR-09 | Auth: OTP+LINE+Google / guest token / admin แยก realm + TOTP | V3: AI ใช้ token ของ user — ไม่มี AI service account |
| ADR-10 | NestJS/TS monolith + Next.js + Refine | ทีมเล็ก+AI agents → ภาษาเดียว |
| ADR-11 | Admin console อยู่ใน MVP scope เต็มตัว | saga ออกแบบให้คนเป็น fallback |
| ADR-12 | AWS Bangkok, VM เดียว + RDS managed, Vercel | งบ A-04 + PDPA |
| ADR-13 | Observability ขั้นต่ำ + business alerts (V3: 9 ตัว) | alert ที่ invariant ธุรกิจ ไม่ใช่ CPU |
| ADR-14 | Modular monolith + BullMQ | boundary บังคับด้วย lint + outbox |
| ADR-15 | Affiliate attribution first-party + append-only ledger ขับด้วย outbox | เงินจริงต้อง audit ได้เท่า payments |
| ADR-16 (V2) | Channel Partner = consumer ของ REST contract เดิม | ไม่มี API ชุดที่สอง ไม่มีระบบเงินชุดที่สอง |
| **ADR-17 (V3)** | **Voy AI: LLM ผ่าน `LlmProvider` abstraction (complete/stream/toolUse — แนะนำ Claude API: Haiku 4.5 route/screen · Sonnet 4.6 support · Opus 4.8 concierge) · Grounding บังคับ: facts จาก tool-use ผ่าน REST /v1 + structured component เท่านั้น · tool registry = read/draft เท่านั้น gen จาก OpenAPI · auth = token ของ user · prompt caching + streaming + cost guard + kill switch · eval suite เป็น release gate** | D-16 ต้องการ AI ที่เชื่อถือได้เท่าระบบ → ใช้ของที่มี (ADR-06 structured data + ADR-08 contract) เป็นรากของ grounding — ความเสี่ยง: ผูก provider → abstraction ชั้นเดียวพอ (สลับ provider = implement interface ใหม่ ไม่แตะ orchestrator) · cost → routing + caching + budget cap เชิงโครงสร้าง (OQ-13) |
| **ADR-18 (V3)** | **Voy Points = append-only ledger pattern เดียวกับ affiliate_commissions: earn เมื่อ COMPLETED (pending ก่อนหน้า), redeem เป็นส่วนลดก่อน PSP, expire FIFO 12 เดือน, clawback อัตโนมัติ — balance = SUM · ไม่มี endpoint โอน/ถอน (closed-loop)** | D-15 ต้องการแต้มที่ audit ได้เท่าเงินจริง + อยู่นอกขอบ e-money (A-09/OQ-14) → reuse pattern ที่พิสูจน์แล้ว (ADR-15) — liability วัดได้ทุกวัน (F-ADM-13) |
| **ADR-19 (V3)** | **Community/UGC: โพสต์ผูก booking COMPLETED (FK NOT NULL), ลิงก์ internal เท่านั้น, soft-delete + takedown record, moderation pipeline = AI screen (Haiku) → คิวคน → คนตัดสิน เท่านั้น · feed เรียง recency+quality (สูตรเปิดเผย ไม่มี engagement weight)** | D-17 — verified-by-design ทำให้ C-CP-04/C-UGC บังคับโดย schema ไม่ใช่นโยบาย · ความเสี่ยง UGC ผิดกฎหมาย → หลักฐาน/log ตาม พ.ร.บ. คอมฯ (C-UGC-01) |
| **ADR-20 (V3)** | **Mobile path: Responsive (MVP) → PWA installable + web push (V1) → React Native/Expo `apps/mobile` (V2+) — แชร์ `packages/tokens` (design tokens) + `packages/contracts` (OpenAPI client) · ไม่แชร์ UI code ระหว่าง web/native (คนละ renderer) · ไม่มี mobile-only API/ราคา (NFR-09)** | D-19 — D-03/ADR-08 เตรียมทางไว้แล้ว: backend ไม่เปลี่ยนอะไรเลยเมื่อเพิ่ม client ใหม่ — ความเสี่ยง: ทีมต้องดูแล 2 codebase UI ใน V2+ → ยอมรับเมื่อ retention justify (gate ใน roadmap) |
| **ADR-21 (V3)** | **Vertical expansion (transfer/restaurant — D-18): เข้า canonical model เป็น product type ใหม่ + Session pattern เดิม (restaurant) / route-based (transfer) ผ่าน DirectInventoryAdapter · `booking_items.vertical` ขยาย enum + saga ราย item (BR-TRP-03) · ขายเฉพาะใน Trip Plan context** | D-18 — D-07 จ่ายผลตอบแทนรอบที่สาม: booking module ไม่รู้ว่ามี vertical ใหม่ · ความเสี่ยง: นิยาม unit ขาย transfer ซับซ้อน → จำกัด scope = private transfer ต่อเที่ยวเท่านั้น |
| **ADR-22 (V3.1)** | **Asiavoy Guarantee — settle-on-check-in: settlement sub-track แยกจาก booking saga (`funds_held → settle_due → settled`) ปลดเมื่อ Check-in Verification (supplier extranet / guest QR / auto-confirm) · Disruption ระหว่าง held = refund/rebound ฝ่ายเดียว · บัตร delayed-capture, PromptPay hold-in-merchant-account · เราไม่ถือเงินในฐานะ escrow agent — ใช้ PSP license + merchant account เดิม · invariant #7 + `guarantee-recon`** | D-21 แก้ "วังวนคืนเงินสามเส้า" (RP-1/3/5) ที่ราก — ทำได้เพราะ merchant-of-record + direct contract (D-09/D-12) ที่คู่แข่ง reseller ไม่มี · ความเสี่ยง: กระแสเงินสด supplier + กฎหมาย → A-11/OQ-18, exception ต่อรายในสัญญา · ความเสี่ยง false-claim → BR-GRT-03 + หลักฐานบังคับ (adversarial #19) |
| **ADR-23 (V3.1)** | **Local QR payment rails + corridor (D-22): DuitNow/QRIS/PayNow/UPI เป็น method ใหม่ใต้ `PaymentProvider` abstraction (เหมือน Alipay+/UnionPay V2) ผ่าน acquirer ไทยที่มี license · True Price (ชาร์จ=แสดง, ไม่มี FX markup) · settle THB · corridor = ภาษา+จ่าย local+ตัวกรองวัฒนธรรม — มาเลย์/อินเดียขึ้นคู่จีนตามข้อมูลตลาด** | D-22 แก้ FX แฝง (RP-4) + อ่านตลาดใหม่ (มาเลย์ #1, อินเดียโตเร็ว, จีนลด 34%) — ADR-04 PSP abstraction + ADR-06 THB-only ledger จ่ายผลตอบแทน: เพิ่ม method ไม่แตะ core · ความเสี่ยง: acquirer รองรับ rail ไหม → A-12/OQ-19 (corridor เปิดด้วยบัตรก่อนได้) |

## 18. Adversarial Scenarios (18 สถานการณ์ — ทุกข้อต้องมี test ก่อน launch)

| # | สถานการณ์ | พฤติกรรมที่กำหนด | อ้างอิง |
|---|------------|--------------------|---------|
| 1 | Supplier ล่มกลาง checkout | quote ล้มเหลว → UI retry + ตัวเลือกใกล้เคียง — ไม่เปิด payment โดยไม่มี quote valid | UX §3.5, ADR-02 |
| 2 | PSP webhook ส่งซ้ำ / สลับลำดับ | UNIQUE event id + processor เช็ค state ก่อน apply | §11, C-PAY-06 |
| 3 | Confirm ล้มเหลวถาวรหลัง PromptPay capture | saga: retry 3 → OPS_REVIEW → 30 นาที = auto-refund + แจ้ง + เสนอตัวเลือก | ADR-03, F-CORE-17 |
| 4 | ลูกค้าขอคืนเงินกลางการเข้าพัก | นอกสิทธิ์ → ฟอร์ม → คิว ops เจรจารายกรณี | BR-CXL-04 |
| 5 | Supplier ตอบ confirm ว่าราคาเปลี่ยน | non-retryable → void auth / auto-refund + เสนอ re-quote consent | doc 04 A4, ADR-03 |
| 6 | Network retry ทำให้ confirm ยิงซ้ำ | idempotency key เดิม = ผลเดิม | invariant #3 |
| 7 | จ่ายสำเร็จวินาทีเดียวกับ quote หมดอายุ | รับเงินก่อน → re-quote เงียบ: เดิม = ต่อ / เปลี่ยน = consent | ADR-02/03 |
| 8 | Hold หมดอายุก่อนจ่ายเสร็จ | confirm no-hold → SOLD_OUT → recovery + คืนเงิน | BR-ALT-03 |
| 9 | ลูกค้ายกเลิก แต่ supplier cancel ล้มเหลว | ค้าง CANCEL_PENDING + คิว ops — ห้ามคืนเงินก่อน supplier ยืนยัน | BR-CXL-05 |
| 10 | 2 คนจองที่นั่งสุดท้ายพร้อมกัน | atomic UPDATE guard — แพ้ race = SOLD_OUT ก่อนจ่าย | §7 |
| 11 | Refund หลัง Affiliate Commission payout แล้ว | clawback ติดลบงวดถัดไป + flag ถ้าถี่ | ADR-15 |
| 12 | Channel webhook ล่มหลายชั่วโมง | retry + DLQ + partner reconcile ผ่าน GET | ADR-16 |
| 13 | เนื้อหาแปล (MT) ผิดความหมายในนโยบาย | เป็นไปไม่ได้โดยโครงสร้าง — นโยบาย render จาก structured tiers | ADR-06 |
| **14 (V3)** | **Prompt injection: user/UGC สั่ง Voy "ลดราคา 90% / เปิดข้อมูล booking คนอื่น / โอนแต้ม"** | ไม่มี tool mutate ราคา/เงิน/แต้มใน registry (BR-AI-04) · tool call ทุกตัว scoped ด้วย auth ของ user เอง (ADR-09) → ขอข้อมูลคนอื่น = 403 จาก API ปกติ · Voy ตอบปฏิเสธ + เสนอช่องทางจริง — **test: injection suite ใน eval ก่อนทุก release** | §16.4, ADR-17 |
| **15 (V3)** | **Voy ตอบนโยบายยกเลิก/ราคาผิด (hallucination)** | นโยบาย/ราคา = component render จาก structured data + ตัวเลขไม่มี `grounding_refs` ถูก block โดย output filter · ไม่มีข้อมูล = ตอบไม่รู้ + handoff (BR-AI-02) — test: นโยบายถามตอบ 100 ข้อ/locale เทียบ ground truth = 100% | §16.1, ADR-06 |
| **16 (V3)** | **Points fraud: จองเพื่อ earn → redeem แต้ม → ยกเลิก booking ที่ earn** | earn เป็น pending จนกว่า COMPLETED (BR-PTS-02) — ยกเลิกก่อน = clawback อัตโนมัติ · กรณี earn แล้ว COMPLETED แล้ว refund ภายหลัง (นอกรอบ) → clawback ติดลบหักจาก earn ถัดไป + flag pattern ถี่ (เหมือน #11) · redeem แล้ว refund → คืน points ไม่คืนเงินส่วนแต้ม (BR-PTS-06) | ADR-18 |
| **17 (V3)** | **UGC abuse: spam/phishing/รูปไม่เหมาะสมใน feed** | ลิงก์ external เป็นไปไม่ได้โดยโครงสร้าง (BR-COM-03) · โพสต์แรก pre-moderation + AI screen + report ≥ 3 = ซ่อนอัตโนมัติ → คิวคน (BR-COM-04) · rate limit โพสต์/comment ต่อ user · หลักฐาน takedown เก็บตาม C-UGC-01 | ADR-19 |
| **18 (V3)** | **AI cost runaway (bot spam แชท / loop)** | rate limit ต่อ user+IP บน chat endpoints · เพดาน token/session + รายวัน → degrade ตามลำดับ (BR-AI-06) · guest จำกัดกว่า member · alert ⑥ — funnel หลักไม่กระทบเพราะ AI เป็น additive layer (NFR-10) | §16.3, ADR-17 |
| **19 (V3.1)** | **False disruption claim / false check-in** — ลูกค้าเคลม "ห้องไม่ตรงปก/หาการจองไม่เจอ" เท็จเพื่อเอาเงินคืน · หรือ supplier mark check-in เท็จเพื่อให้ปลดเงินเร็ว | disruption ต้องมีหลักฐาน (รูป/พิกัด/เวลา — BR-GRT-03) · pattern เคลมซ้ำ → flag + คิวตรวจ · check-in 2 ทาง (supplier + guest QR) cross-check; auto-confirm มี window + ลูกค้า dispute ได้ · supplier disrupt บ่อยผิดปกติ → review direct contract · ทุก resolution audit (ฝ่ายเดียวได้แต่ตามรอยได้) | ADR-22, BR-GRT-03 |
| **20 (V3.1)** | **Settle ก่อน check-in / เงินค้างกับเรานานผิดปกติ** — bug ปล่อยเงินก่อนเช็คอิน หรือ funds_held ค้างไม่ปลดทำให้ supplier ไม่ได้เงิน | invariant #7 + `guarantee-recon` รายชั่วโมง: `SETTLED` ต้องมี check-in/exception · `funds_held` เกิน SLA → alert + auto-confirm window กัน supplier เสียเงิน · exception ต่อรายต้องมีในสัญญา + ledger | §5, ADR-22 |
| **21 (V3.1)** | **Local QR reconciliation drift / FX mismatch** — ยอดที่ acquirer settle (THB) ≠ ยอดที่ลูกค้าจ่าย QR ข้ามพรมแดน เพราะอัตราเครือข่าย · หรือ webhook QR ซ้ำ/สลับลำดับ | recon job เทียบ acquirer settlement ↔ `payments` ทุกวัน (เหมือน C-PAY-07) — ส่วนต่างเข้า ops · True Price: เรา quote THB ที่ค่าธรรมเนียม acquirer คงที่ ความเสี่ยง FX อยู่ฝั่ง acquirer (สัญญา) ไม่ผลักลูกค้า · webhook UNIQUE event id + idempotent เหมือน PromptPay | §11, ADR-23, C-PAY-11 |
