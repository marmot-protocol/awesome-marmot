# Catalog refresh · December 15, 2026

The snapshot covers 127 repositories. Forty of the existing repositories had new default-branch heads, and six crossed the 90-day activity cutoff. White Noise for Linux now defaults to `develop`. BitPolito Hub and iLCHON moved to organization repositories.

## Additions

- **Messaging.** Giza, Kannu, PDCN and Stufftr. Giza defaults new rooms to the current Marmot profile. PDCN's release includes the source ZIP for its modified MDK, verified against the published SHA-256 checksum. Kannu has public source builds.
- **Other apps.** I Hear You sends voice notes from an Android hearing-aid companion to White Noise groups. SliceWyse synchronizes shared expenses using Marmot groups.
- **Agents and SDKs.** Watchdog by NostrMash sends monitoring alerts, opencode-marmot connects community OpenCode sessions, and marmot_flutter wraps MDK 0.21.0. The Flutter SDK replaces the earlier `marmot_dart` package for new integrations.
- **Supporting tools.** INIM explores an I2P transport with the MDK engine. Nostr Shard Signer handles approval prompts for Marmot invitations and device linking.
- **Legacy archive.** Hyperpipe, Chirp and filestr use MIP-era engines. All three are outside the 90-day window.

The [audit snapshot](../data/catalog-audit.json) links the source evidence for each entry. Application installs, live relay behavior and cross-client compatibility were outside this check.

## Corrections

- Seven first-party connector links now lead through a single [Marmot Agents entry](https://github.com/marmot-protocol/marmot-agents/tree/master/install). The `wn` CLI and `wnd` daemon remain in MDK. [Connector removal](https://github.com/marmot-protocol/mdk/commit/3cf6c64675cd95ba19f049b8801f8a298a54ceda)
- The iLCHON entry links its WASM bridge, and marmish links its Oddlang build. The nosbot RSS bot shows how an app can use the Pi connector. Its installer pins the older `wn-agent-v0.10.4` release. [nosbot example](https://github.com/PlebeiusGaragicus/nosbot/blob/8b2edf7a9dcf3fd3b4097542da5ca024bf1068a5/scripts/install-marmot.sh)
- Shroud's Marmot chat merged, and peoples.chat released public builds. The catalog points to the current radio lab documentation. [Shroud PR](https://github.com/CypherCommons/shroud/pull/233) · [peoples.chat v0.1.13](https://github.com/peoples-chat/client/releases/tag/v0.1.13)
- Apps are grouped by use and alphabetized within each group. The overview counts the visible listings, including one entry for the shared first-party agent project.

## Discovery coverage

The search covered GitHub repositories, issues and manifests, GitLab, five NIP-34 relays, NIP-50 keyword search, Zapstore, npm, pub.dev and community coverage. Separate queries recovered the signed SkateSpots repository announcement and found a Cordn dependency in its crew chat. Bramba and mimid describe proposed integrations. Codeberg rate-limited the API search.

The [weekly workflow](https://github.com/marmot-protocol/awesome-marmot/actions/workflows/discover.yml) is manually disabled. The local 16-day run timed out at 11 minutes while processing Nostr events. The manifest search and bounded relay queries completed separately. The manifest search returned 51 matches across 33 repositories.
