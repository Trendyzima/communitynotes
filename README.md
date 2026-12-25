# TESTAGRAM-COMMUNITY-NOTES — contextual annotations and evaluation

## Purpose in the Testagram ecosystem

The community-context research component: methodology for adding contextual notes, contribution quality, consensus and helpfulness scoring, abuse resistance and offline evaluation. Main owns the actual Testagram notes product and moderation workflow.

**Boundary:** It is not a separate notes backend. Review Apache-2.0 and all THIRD_PARTY_LICENSES/model/data terms before reusing implementation or assets.

**Media-reference boundary:** Blogger media binaries remain on each member's own Blogger blog. Cloudflare D1 own authorization and media metadata. This repository does not fetch, store, proxy or transform media bytes; it handles only attributed references, evidence metadata and offline evaluation.


## Testagram's ten integrated repositories (nine product-source repositories plus one supporting conformance node)

This current contract supersedes older README references to six, seven or eight repositories and any conflicting historical deployment topology.

| Repository | Responsibility | Runtime boundary |
|---|---|---|
| blogger-and-GitHub- | Main webapp, sole production API, identity, authorization, D1 video catalogue, feeds, Blogger integration and releases | Sole product runtime |
| testagram-flutter-client- | Android/mobile UX, device media selection, native playback and client state | Client only; consumes Main APIs |
| testagram-api | Versioned API contracts, event schemas, OpenAPI, SDKs and compatibility rules | Contract authority; no runtime |
| actions-rank | Cross-repository CI, immutable metadata-only event ledger and receiver acknowledgments, resource-policy checks and offline evaluation; no production ingestion authority | GitHub Actions control plane only |
| federation | ActivityPub/WebFinger protocol primitives and serialization | Library; Main owns execution and identity |
| cdn- | Media-origin compatibility, HTTP range, cache and playback conformance tests | Compatibility tooling; no canonical media store |
| the-algorithm | Deterministic ranking logic, research and offline evaluation | No independent public ranking runtime |
| communitynotes | Community context/notes methodology, scoring research and offline evaluation | Main owns notes and moderation state |
| Testagram-backend- | Isolated temporary InstaBox metadata-only video-discovery/validation worker | Optional bounded worker; not a second product backend |
| Testagram-data-centre- | Historical source inventory and offline lifecycle, retention, deletion, recovery, privacy and resource-boundary conformance | Supporting CI/conformance only; no production runtime |

### Unified video ingestion and delivery

The temporary InstaBox worker scans only public `blogspot.com` Atom feeds; custom-domain Blogger blogs remain supported through Main's normal synchronization path.

1. Main is authoritative for member identity, Google/Blogger grants, connected blog IDs, ownership, public visibility, the durable D1 video catalogue, feed APIs and deployment.
2. Main authorizes and schedules bounded jobs for the optional InstaBox worker in Testagram-backend-. The worker fetches public Blogger post metadata only and returns untrusted candidates for Main to revalidate; Actions Rank performs CI and offline evaluation, not production ingestion.
3. Worker results use a versioned Testagram API contract. Main independently revalidates the member/blog/post relationship, visibility, canonical source and idempotency before upserting metadata.
4. Blogger remains the canonical binary host for public Blogger videos. D1 stores durable metadata and stable pagination keys, not video bytes. No temporary worker URL may enter a public feed.
5. The webapp and Flutter consume Main's public video/feed APIs. CDN and Flutter tests verify byte-range playback, seeking, buffering and Blogger's native video.g player.
6. Federation carries eligible public activity references without copying media. Ranking can reorder only Main-authorized candidate IDs. Community Notes adds separately attributed context and never silently edits source posts.
7. When InstaBox is idle or unavailable, previously indexed feed entries remain available. New discovery waits for the next successful run. Playback still depends on the canonical Blogger source being reachable.

### InstaBox resource and lifecycle policy

- Run only a dedicated video-ingestion workload, not the retired general-purpose Go API/PostgreSQL/MinIO stack.
- Wake only for real bounded jobs; no artificial keepalive probes or endless resume loops.
- Enforce job deadlines, concurrency limits, download byte caps, CPU/memory limits, disk watermarks, per-job scratch directories, log rotation and cleanup on success, failure, timeout and restart.
- Persist checkpoints and accepted metadata outside the worker before deleting scratch data. Never delete persistent databases, volumes or user media during cleanup.
- Allow provider auto-pause after each bounded batch. The orchestration runs hourly so even the default 30-minute idle policy can suspend the machine between jobs; it never wakes an operator-stopped machine. Disposable-machine deletion is allowed only after proving no durable state is stored on that machine.
- Keep secrets in approved GitHub Actions/Worker secret stores. Never put InstaBox credentials, Google grants or service tokens in client code, logs or committed files.
- Existing authentication, member-owned Blogger ownership and canonical production domains remain unchanged.

### Integration acceptance

Prove duplicate-safe discovery; Main-side ownership and visibility enforcement; durable feed availability while InstaBox is stopped; stable pagination; transient-fetch recovery; cleanup after success and crash; resource-limit enforcement; Blogger-native playback and HTTP range behavior; and no authentication regression. A green repository build alone is not system acceptance.

**This repository owns:** adapted note-quality methodology, scoring research, synthetic/public evaluation fixtures and documentation for contextual notes. Main owns contributor identity, note records, ratings, moderation, visibility, appeals, audit history and persistence.

**Video integration:** support attributed, evidence-linked contextual notes on eligible video posts without silently rewriting the original caption or media. Preserve provenance and edit history, expose status/reversal explanations through Main, and guard against coordinated ratings and contributor concentration. Keep evaluation privacy-minimized and offline.

---

# Community Notes

![](/documentation/images/help-rate-this-note-expanded.png)

## Welcome to Community Notes's public repository

This repository is a place for us to transparently host our content, algorithms, and share updates about the program.

The folder `/scoring/src` holds the [open-source code](https://github.com/twitter/communitynotes/tree/main/scoring/src) powering the Community Notes scoring algorithm under the hood.

The folder `/template-api-note-writer` holds a [template note writer](https://github.com/twitter/communitynotes/tree/main/template-api-note-writer) for getting started with the [Community Notes AI Note Writer API](https://communitynotes.x.com/guide/en/api/note-writer).

The folder `/documentation` holds the [Markdown content](https://github.com/twitter/communitynotes/tree/main/documentation) that is used to generate our [documentation website](https://communitynotes.x.com/guide).

Here you can also find our [research paper](https://github.com/twitter/communitynotes/blob/main/birdwatch_paper_2022_10_27.pdf).

## About Community Notes

Community Notes aims to create a better informed world, by empowering people on X to add helpful notes to posts that might be misleading.

We're building it in the open, with the public’s input, and we’re taking significant steps to make Community Notes transparent.

## Sign up and become a Community Notes contributor

Our goal is to expand Community Notes globally. We want anyone to be able to participate and know that having contributors with different points of view is essential to Community Notes helpfully addressing misinformation.

As there are important nuances in each market, we’ll expand the contributor base country-by-country. We’ll add contributors from a first new country soon.

[Sign up here](https://x.com/i/flow/join-birdwatch)

## How to contribute to this repo

Thank you for your interest in contributing to Community Notes! Currently, we will consider pull requests that contribute to the following areas:
* Downstream analyses of scoring model output
* Alternate scoring algorithm ideas (outside the core algorithm)
* Documentation (in the documentation directory, not the scoring/src directory)
* Open issues

Note that we aren’t currently accepting changes that alter existing APIs, as there is other utility and production infrastructure code at X that depends on these APIs remaining stable.

Also note that we are unlikely to merge any minor documentation/typo/comment cleanup pull requests that touch the scoring/src directory due to our heavyweight deployment process (this code is developed in a separate internal repo and exported to Github whenever we deploy an update to the scorer). We are more likely to merge changes that edit the documentation directory only, and don't edit latex (since the documntation website described below parses latex differently than Github).

We are also exploring ways to make it easier for people to contribute directly to the core algorithm. For example, by making available testing and evaluation frameworks that would allow open source contributors to evaluate the impact of their PRs on note quality.

---

### Documentation website

The markdown files in this repo are the source of truth for the content in our documentation website (aka "Community Notes Guide"). They are always updated here first, then ingested by X's internal tools, translated, and published in [communitynotes.x.com/guide](https://communitynotes.x.com/guide).

### Community Notes open-source code

The algorithm that powers Community Notes can be found in the [scoring/src folder](https://github.com/twitter/communitynotes/tree/main/scoring/src), and instructions on how to use it can be found in the [Guide](https://twitter.github.io/communitynotes/note-ranking-code/).

While your normal Python install may "just work" if you're lucky, if you run into any issues and want to install the exact versions of Python packages that we've tested the code with, please create a new virtual environment and install the packages from requirements.txt:

```
$ cd scoring
$ python -m venv communitynotes_env
$ source communitynotes_env/bin/activate
$ pip install -r requirements.txt
```

Then after downloading the data files (see next section) into /scoring/src/, you will be able to run:

```
$ cd scoring/src
$ python main.py
```

Multiple versions of Python3 should work, but we have tested the code with Python 3.10.

### Community Notes data

All notes, ratings, and contributor data are [publicly available and published daily here](https://x.com/i/communitynotes/download-data). Instructions on how to use them can be found in the [Community Notes Guide](https://communitynotes.x.com/guide/under-the-hood/download-data/).

### Community Notes paper

We've published a paper that details the research, analysis and outcomes that informed the program's development and helped us understand its performance. You can find it [here](https://github.com/twitter/communitynotes/blob/main/birdwatch_paper_2022_10_27.pdf).


### Blogger binary and Cloudflare metadata authority

Community Notes works with Main-authorized post IDs, note records, attribution, evidence references and scoring metadata. Blogger media binaries remain on each creator's own blog; Community Notes does not fetch, store, proxy or transform those bytes. Each creator's own Blogger blog stores public media binaries; Main Worker and Cloudflare D1 own authorization and media metadata/verified references. The Data Centre repository contributes historical/offline conformance only and its B2/R2/MinIO media designs are not active product dependencies.
