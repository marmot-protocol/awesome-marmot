# Catalog discovery · December 21, 2026

Five additions bring the catalog to 132 audited repositories. The [December 15 report](catalog-refresh-20261215.md) covers the last full audit. This sweep updates the records for the new entries.

## Civilist

Civilist is a Giza fork for Android, iOS and desktop. It combines Marmot group chat with a shared signing identity. Members can approve group decisions by quorum and certify subgroups with their own identities. The app and its agent bridge share the Marmot governance module. [App source](https://github.com/civil-ist/civilist-kmp/blob/38e6eb885ba6e8e9cb7ea3fec08bff0170848759/README.md) · [Marmot profile](https://github.com/civil-ist/civilist-kmp/blob/38e6eb885ba6e8e9cb7ea3fec08bff0170848759/civilist-marmot-core/src/commonMain/kotlin/ist/civil/compose/managers/MlsGroupProfile.kt)

In *Beyond Flat Chat and Single Keys*, the Civilist team argues for explicit roles and revocable authority in online organizations. It proposes extending quorum approval to actions such as publishing a software release or issuing a public statement. It also proposes keeping final approval with people when an agent prepares the work. [Essay](https://civil.ist/essay/)

## Other additions

| Project | Marmot integration |
| --- | --- |
| [Burrowguard](https://github.com/kravens/burrowguard) | Sends Bitcoin and Lightning node alerts to White Noise through the MDK command-line tools or the older agent connector. [Transport](https://github.com/kravens/burrowguard/blob/86780a835df92712cd58845dd618db55b9a1f7ec/burrowguard/transport.py) |
| [CyberSlate](https://github.com/PlebeiusGaragicus/cyberslate) | Source-only software for the Kobo Libra Colour with a White Noise chat interface backed by MDK’s C API. [Messages guide](https://github.com/PlebeiusGaragicus/cyberslate/blob/0a34cfac614eded63d732cae4c3f87ce75ce1cf9/docs/guide/messages.md) · [MDK integration](https://github.com/PlebeiusGaragicus/cyberslate/blob/0a34cfac614eded63d732cae4c3f87ce75ce1cf9/device/whitenoise/src/wnkit.c) |
| [MiniPod](https://github.com/MiniPodNet/MiniPod) | Voice-first Nostr app with group chats on MarmotKit 0.23.0 for Android and iOS, and marmot-ts 0.10.0 for the web. [Android build](https://github.com/MiniPodNet/MiniPod/blob/88e27b5b9c9219855f797e1e4cc04c2c3c8bd9d4/android/app/build.gradle.kts) · [iOS version](https://github.com/MiniPodNet/MiniPod/blob/88e27b5b9c9219855f797e1e4cc04c2c3c8bd9d4/ios/scripts/fetch-marmotkit.sh) · [Web adapter](https://github.com/MiniPodNet/MiniPod/blob/88e27b5b9c9219855f797e1e4cc04c2c3c8bd9d4/web/src/mp/core/marmot.ts) |
| [Noroshi](https://github.com/Itokichi0000/nostr-client) | Japanese and English Nostr client with Marmot v2 chat and encrypted photo and video sharing through marmot-ts 0.9.0. [Manifest](https://github.com/Itokichi0000/nostr-client/blob/44174b2543d4147b3d33b5a19754a3344d95b23a/package.json) · [Group chat adapter](https://github.com/Itokichi0000/nostr-client/blob/44174b2543d4147b3d33b5a19754a3344d95b23a/src/nostr/marmot/engine.ts) |

## Leads reviewed

- **LifeLedger** has an MDK-backed experiment for synthetic data. The project keeps it outside its supported app flows. [Implementation status](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/docs/implementation/ist-stand-nostr-marmot.md)
- **Molt Republic** adapts Marmot conventions for its own transport. Its welcome flow omits Marmot’s key-package publication. **RelayChat** has an OpenMLS integration, with its Marmot profile still unconfirmed. [Molt Republic source](https://github.com/otherfren/moltrepublic/blob/535ff53b3ec394331f7d7370832e6213a41bed29/crates/molt-net/src/welcome.rs) · [RelayChat source](https://github.com/huangyingting/relaychat/blob/27c6d1c556c0674ed8e4ea987b02edb658f3d0ff/native/relaychat_nostr/src/mls.rs)
- **Elixir Echo**, **Concord** and **Nostr Double Ratchet** discuss Marmot as a comparison. The GitHub **Hermes Nostr Gateway** result mirrors the existing NIP-34 entry. [Elixir Echo](https://github.com/leag1234/elixirecho/blob/98c13720ff30a9f7979de942dca8aefc148298df/README.md) · [Concord](https://github.com/concord-protocol/concord/blob/7e4eb233e057d32c7a2dce72abfcac05f54e0692/README.md) · [Nostr Double Ratchet](https://github.com/irislib/nostr-double-ratchet/blob/6a0b285ac9b72852c3a6a0ebd02c2e53530061c5/README.md) · [Gateway mirror](https://github.com/dadofsambonzuki/hermes-nostr-gateway)

## Discovery coverage

The sweep used the Marmot GitHub organization inventory, five GitHub repository searches, six configured GitHub code searches, public GitLab project search, npm and pub.dev. Code search returned 53 matches across 35 repositories. Bounded ten-day queries on five NIP-34 relays and Zapstore returned no events. Codeberg returned HTTP 429. The weekly workflow is still disabled. [Discovery procedure](discovery.md) · [Audit snapshot](../data/catalog-audit.json)

The app and integration descriptions come from public source. Device installs and cross-client interoperability remain unverified in this sweep.
