# Testagram ten-node fusion integration boundary

This repository contributes Community Notes methodology, contextual-note concepts, contribution-quality research and offline scoring evaluation. It is not a standalone production platform, API, database or authority.

## Ten integration nodes (nine core repositories plus one supporting node)

1. **Main — `Trendyzima/blogger-and-GitHub-`:** sole production webapp and runtime; Cloudflare Worker/Pages/D1, member identity, authorization, product records, moderation, notifications, feeds and releases.
2. **Flutter — `Trendyzima/testagram-flutter-client-`:** native Android client; consumes Main APIs.
3. **API — `Trendyzima/testagram-api`:** OpenAPI, schemas, SDKs and compatibility contracts; no runtime.
4. **Actions Rank — `Trendyzima/actions-rank`:** GitHub Actions integration, immutable source pins and offline evaluation; no product runtime or production ingestion authority.
5. **Federation — `Trendyzima/federation`:** ActivityPub/WebFinger protocol primitives and conformance; Main owns execution and state.
6. **CDN — `Trendyzima/cdn-`:** Blogger-origin media compatibility and playback/range/cache tests; no canonical media store or byte-serving production plane.
7. **Algorithm — `Trendyzima/the-algorithm`:** deterministic ranking research and offline evaluation; no separate public ranker service.
8. **Community Notes — this repository:** note methodology, scoring research, contribution quality and offline evaluation; Main owns all product records and authorization.
9. **Supporting video worker — `Trendyzima/Testagram-backend-`:** optional, bounded Blogger video-feed metadata ingestion/injection and staging only. It is not a general backend, identity authority, durable database, public API or media origin.
10. **Data Centre — `Trendyzima/Testagram-data-centre-`:** supporting data-lifecycle, retention, expiry, deletion, recovery, privacy and resource-boundary conformance; no production runtime, database or media authority.

## Product ownership and data flow

Main owns user identity, permissions, note records, moderation, appeals, visibility, notifications, D1 and public APIs. Adapt note contribution, ratings, helpfulness scoring, consensus and evaluation to Testagram's product model. Do not import upstream deployment assumptions or expose a second API/database.

Each member publishes through their own connected Blogger blog. Blogger remains the durable binary media origin. The optional Backend worker handles only short-lived metadata manifests for connected public Blogger feeds; it downloads zero video bytes, stores no OAuth credentials, and has a maximum four-hour scratch TTL. Main independently verifies ownership and visibility before admitting metadata into D1. The worker is optional and must not be required for notes, identity, moderation, feeds or playback. No legacy service or data is imported into the new platform.

## Community Notes product contract

- Notes are separately attributed contextual annotations; they never silently rewrite source posts.
- Preserve author attribution, edit history, status explanations, appeal/reversal paths and auditability.
- Guard against brigading, coordinated ratings, contributor concentration and premature consensus.
- Keep scoring evaluation offline in GitHub Actions using synthetic/public fixtures and privacy-minimized metrics.
- Main must enforce access control, moderation, visibility and member privacy for every note and rating operation.
- Do not copy private content into research fixtures, logs or model-training artifacts.

## Runtime boundary

This repository has no production runtime, public API, database, user/session authority, deployment role or direct access to Main's D1. All product reads/writes and authorization remain in Main. Changes here are research, methodology, documentation and offline tests only.

A green Community Notes repository build proves only local checks; it does not establish end-to-end product acceptance in Main.
