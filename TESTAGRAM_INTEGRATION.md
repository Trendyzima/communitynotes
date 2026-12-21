# Testagram integration boundary

This repository contributes Community Notes research, scoring concepts and offline evaluation to Testagram's eight-repository architecture. It is not a standalone production platform or authority.

The eight repositories are Main (`blogger-and-GitHub-`), Flutter (`testagram-flutter-client-`), API contracts (`testagram-api`), Actions Rank (`actions-rank`), Federation (`federation`), CDN compatibility (`cdn-`), Algorithm (`the-algorithm`) and Community Notes (this repository).

Main owns user identity, permissions, note records, moderation, appeals, visibility, notifications, D1 and public APIs. Adapt note contribution, ratings, helpfulness scoring, consensus and evaluation to Testagram's product model; do not import upstream deployment assumptions or expose a second API/database. Notes are separate contextual annotations and never silently rewrite source posts. Provide author attribution, edit history, status explanations, appeal/reversal paths and auditability. Guard against brigading, coordinated ratings, contributor concentration and premature consensus. Keep evaluation offline in GitHub Actions using synthetic/public fixtures and privacy-minimized metrics.
