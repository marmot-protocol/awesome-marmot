# Awesome Marmot 🦫

Projects for private group messaging with [Marmot](https://github.com/marmot-protocol/marmot).

## Marmot v2 at a glance

| 💬 Client apps | 📚 SDKs and libraries | 🤖 Agent integrations |
| :---: | :---: | :---: |
| **52** [clients](#apps) | **9** [library entries](#sdks-and-libraries) | **13** [integrations](#agents-and-automation) |

## Start here

| I want to… | Start with |
| --- | --- |
| Chat on my phone | White Noise for [Android](https://github.com/marmot-protocol/whitenoise-android) or [iOS](https://github.com/marmot-protocol/whitenoise-ios) |
| Chat on my computer | [Cross-platform desktop](https://github.com/marmot-protocol/whitenoise-linux) · Linux, Windows, macOS, OpenBSD · or [native macOS](https://github.com/marmot-protocol/whitenoise-mac) |
| Use a terminal | [MDK CLI/TUI](https://github.com/marmot-protocol/mdk/tree/master/crates/cli) |
| Connect an agent | [Marmot Agents and community connectors](#agents-and-automation) |
| Build an app | [SDKs and libraries](#sdks-and-libraries) |

[No recent commits](#no-recent-public-commits) · [Marmot v1 and archived projects](#archive)

## Marmot v2 · recently updated

### Apps

#### Messaging and social

- [Amethyst](https://github.com/vitorpamplona/amethyst) · **v2, active** · Android and desktop Nostr client combining social feeds, Lightning tips, and Marmot groups in one app.
- [amy](https://github.com/vitorpamplona/amethyst/tree/main/cli) · **v2, active** · Amethyst from the terminal: post public notes, send private DMs, and manage Marmot groups with scriptable JSON output.
- [Boop](https://github.com/orielhaim/Boop) · **v2, active, in development** · Android and iOS messenger with one-to-one and group Marmot chats and direct WebRTC calls.
- [Buzz Marmot plugin](https://github.com/januszgrze/buzz-marmot-plugin) · **v2, active, experimental** · Adds an encrypted chat inbox to Buzz desktop using MDK's `wn` and `wnd`.
- [Civilist](https://github.com/civil-ist/civilist-kmp) · **v2, active** · Android, iOS and desktop group chat forked from Giza. A quorum can sign group decisions and authorize subgroups. [Essay](https://civil.ist/essay/).
- [few.chat](https://github.com/941design/few.chat) · **v2, active, alpha** · Web group chat on the publisher's own Marmot engine packages, which are published on npm without a public source repository.
- [Fire Wisp](https://github.com/mptfire/firewisp-web) · **v2, active, experimental** · Nostr browser client with social feeds, Web of Trust, and experimental opt-in Marmot group chat. [Web app](https://firewisp.de/).
- [Giza](https://github.com/civil-ist/giza-kmp) · **v2, active, experimental** · Android, iOS and desktop group chat forked from Bennu, with threshold group signatures. New rooms default to the current Marmot profile.
- [Groundhog](https://github.com/chebizarro/nostrc/tree/master/gnome/groundhog) · **v2, active, alpha** · GNOME messenger with Marmot encrypted groups, NIP-17 private messages, and local Grotto or remote NIP-46 signing. [Download 0.13.1-alpha3](https://github.com/chebizarro/nostrc/releases/tag/groundhog-v0.13.1-alpha3).
- [Hagakure](https://gitworkshop.dev/npub16lrdq99ng2q4hg5ufre5f8j0qpealp8544vq4ctn2wqyrf4tk6uqn8mfeq/relay.ngit.dev/hagakure) · **v2, active, beta** · Android and iOS messenger with Marmot secure groups, NIP-17 DMs, group voice and a Cashu wallet; Android is a release candidate and iOS is on TestFlight. [Zapstore](https://zapstore.dev/apps/dev.hagakure.app).
- [Kannu](https://github.com/kaikille/kannu) · **v2, active, experimental** · Messenger for small groups, with voice and screen sharing. Source builds for Linux, macOS and iPhone. The Apple package pins MarmotKit 0.21.0.
- [kernl](https://github.com/kernlize/web) · **v2, active, alpha** · Shell for sandboxed Nostr applets; its messaging module carries group messages over Marmot with marmot-ts. [Preview](https://kernl.run/app/?preview=1).
- [marmots-web-chat](https://github.com/marmot-protocol/marmots-web-chat) · **v2, active** · React browser-chat example using current marmot-ts identity proofs and browser device slots; older groups have a read-only migration path.
- [MDK CLI and TUI](https://github.com/marmot-protocol/mdk/tree/master/crates/cli) · **v2, active** · Keyboard-driven terminal chat with `wn`; JSON commands and the `wnd` background daemon also suit scripts and agents.
- [MiniPod](https://github.com/MiniPodNet/MiniPod) · **v2, active** · Voice-first Nostr social app for Android, iOS and the web. Private group chats use Marmot. [Website](https://minipod.net).
- [moyu](https://github.com/tsgx1990/moyu) · **v2, active** · CLI/TUI and desktop messenger using an MDK fork with SOCKS5 support; in maintenance mode.
- [NCC Browser](https://github.com/imattau/ncc-browser) · **v2, active, prototype** · Desktop and Android Nostr browser with a Marmot chat sidebar on marmot-ts and a native MDK host adapter.
- [Noroshi](https://github.com/Itokichi0000/nostr-client) · **v2, active** · Japanese and English Nostr client for iPhone, Android, web and macOS with Marmot group chat and encrypted photo and video sharing. [Install](https://github.com/Itokichi0000/nostr-client/blob/main/INSTALL.md).
- [PDCN](https://github.com/zxztom/pdcn) · **v2, active, experimental, modified MDK** · Group messenger with a separate identity per group and custom transports and invitations. The v0.31 release uses a modified MDK 0.19.0. Compatibility with other clients is unverified. [Source archive and builds](https://github.com/zxztom/pdcn/releases/tag/v0.31).
- [peoples.chat](https://github.com/peoples-chat/client) · **v2, active, proof of concept** · Messenger using MDK over Nostr relays, with a MeshCore fallback for one-to-one text over Bluetooth or USB. [v0.1.13 builds](https://github.com/peoples-chat/client/releases/tag/v0.1.13) · [Radio lab](https://github.com/peoples-chat/client/blob/main/docs/radio-lab.md).
- [Scramble](https://github.com/DavidGershony/Scramble) · **v2, active** · Desktop and Android chat with voice messages, encrypted file sharing, Amber login, and switchable themes.
- [ShyChat](https://gitworkshop.dev/npub1mm5l2mfxvg2y7fl7sulfrznhxjqdqxkq72njafp567j6gej8elcsg6qlen/git.shychat.lol/shychat) · **v2, active, alpha** · Browser/PWA messenger with encrypted group chat, media and one-to-one calls; White Noise interoperability remains untested. [Web app](https://shychat.lol/).
- [Stufftr](https://github.com/stufftr-org/kit) · **v2, active, experimental** · Browser chat with a reusable marmot-ts transport. Cross-device sync uses an Evolu test relay. [Web app](https://app.stufftr.org) · [App source](https://github.com/stufftr-org/app).
- [Textor](https://github.com/Noormohammadiazad/Textor) · **v2, active** · Messenger that is only a static web page; forward-secret groups of up to 100 use its own Marmot implementation on ts-mls, with NIP-17 for direct messages. [Web app](https://noormohammadiazad.github.io/Textor/).
- [White Noise for Android](https://github.com/marmot-protocol/whitenoise-android) · **v2, active** · Native Android chat with voice dictation, read-aloud playback, and Amber signer support.
- [White Noise for iOS](https://github.com/marmot-protocol/whitenoise-ios) · **v2, active** · Native iPhone chat with multiple identities, QR profile sharing, and notifications rendered privately on-device.
- [White Noise for Linux](https://github.com/marmot-protocol/whitenoise-linux) · **v2, active** · Desktop chat for Linux, Windows, macOS, and OpenBSD, with chat export, PDF/3D attachment previews, and a password-encrypted vault.
- [White Noise for macOS](https://github.com/marmot-protocol/whitenoise-mac) · **v2, active** · Early native SwiftUI client with a single-window workspace; Apple Silicon and macOS 15.6+ only.
- [Wizard Messenger](https://github.com/humanitylabs-org/wizard-messenger) · **v2, active, alpha** · Wizard OS app with Marmot text chat and a Matrix/Telegram inbox, available through the public Standard app recipe; unified history is plaintext on the machine and Telegram cloud chats are outside Marmot encryption.

#### Wallets, payments and commerce

- [BlackIce](https://github.com/rademenezbtc/blackice) · **v2, active, prototype** · Frostsnap hardware signers pay silent-payment addresses with FROST, coordinating every ceremony step in a Marmot group via marmot-ts; signet only, unaudited, needs unreviewed Frostsnap firmware.
- [Chascuro](https://github.com/januszgrze/chascuro) · **v2, active, experimental** · Fedimint wallet PWA with Marmot chat; unsuitable for production or real funds.
- [coinos v3](https://git.coinos.io/coinosv3.git/) · **v2, active** · Browser/PWA and Android Bitcoin wallet (Ark, Lightning, on-chain) with Nostr feeds and group chats using its own JavaScript MLS/Marmot implementation. [Web app](https://v3.coinos.io/).
- [Colony](https://gitworkshop.dev/npub1ven4zk8xxw873876gx8y9g9l9fazkye9qnwnglcptgvfwxmygscqsxddfh/relay.ngit.dev/Colony-Wallet) · **v2, active, prototype** · Linux desktop Ark wallet with shared FROST "pockets"; payment requests, approvals and signing rounds run in MDK Marmot groups. Signet only, keys in plain files.
- [FreedomStack](https://github.com/3DAGI/freedom-app) · **v2, active** · German-language web app for operator-free messaging, Lightning and Solana payments and paid AI jobs, with MDK compiled to WebAssembly for forward-secret encryption.
- [iLCHON](https://github.com/ilchon/ilchon) · **v2, active, prototype** · Matches Bitcoin offers with in-person contacts inside two-member Marmot groups. The Flutter release candidate uses MDK in WebAssembly. [Earlier hackathon demo](https://ilchon.org) · [WASM bridge](https://github.com/ilchon/ilchon-mdk-wasm).
- [Kimchi](https://github.com/ye0man/kimchi) · **v2, active, prototype** · Browser/PWA group tab: friends split a bill in a Marmot group chat and settle each share in P2PK-locked Cashu ecash. [Web app](https://www.jakedat.com/kimchi/).
- [Lightning Piggy Mobile](https://github.com/LightningPiggy/lightning-piggy-mobile) · **v2, active, alpha** · Family Bitcoin wallet with one-to-one and group Marmot chats beside NIP-17 in the v1.7.7 release source. [Android release](https://github.com/LightningPiggy/lightning-piggy-mobile/releases/tag/v1.7.7).
- [Quiet Ledger](https://github.com/murdawkmedia/quiet-ledger) · **v2, active, experimental** · Self-hosted invoicing and Bitcoin checkout with Marmot conversations between merchants, clients and accountants via marmot-ts; the server operator can decrypt stored records. [Demo](https://quiet-ledger-dyp.pages.dev).
- [SatsRoadMarket](https://github.com/shroominic/satsroadmarket) · **v2, active, prototype** · Browser marketplace for Nostr listings with Marmot buyer–seller chats and Cashu payments; keys and wallet are unencrypted in browser storage. [Web app](https://satsroadmarket.com/).
- [Sessions Wallet](https://github.com/btcsessions/Sessions-Wallet) · **v2, active, alpha** · Bitcoin wallet with Marmot-encrypted group-wallet coordination on Android and desktop; early mainnet alpha, unaudited.
- [Shroud](https://github.com/CypherCommons/shroud) · **v2, active, prototype** · Silent-payments wallet for iOS and Android. One-to-one Marmot chat uses identities derived from silent-payment keys and supports payment requests. [Merged implementation](https://github.com/CypherCommons/shroud/pull/233).
- [SliceWyse](https://github.com/TheGandabherunda/SliceWyse) · **v2, active** · Browser expense splitter that syncs expenses and payments in Marmot groups using marmot-ts 0.9.0.
- [Suvidha Expenses](https://github.com/Sri8397/suvidha-expenses) · **v2, active, debug build** · Android spending tracker and bill splitter using Marmot for shared ledgers and group chats. [Android v1.0.5 debug build](https://github.com/Sri8397/suvidha-expenses/releases/tag/v1.0.5).

#### Teams, events and devices

- [BitPolito Hub](https://github.com/BitPolito/bitpolito-app) · **v2, active, prototype** · Android team app for office check-ins and doorbell requests, using MarmotKit for private team operations.
- [CyberSlate](https://github.com/PlebeiusGaragicus/cyberslate) · **v2, active, source only** · Software for the Kobo Libra Colour with a White Noise chat interface backed by MDK’s C API.
- [FMDtr](https://gitlab.com/Kalle/fmdtr-android) · **v2, active** · Find, ring, or remotely wipe an Android device via Marmot, SMS, or a web interface; its Marmot bridge pins the post-MIP MDK crate family.
- [Haven](https://github.com/mehmetefeumit/Haven-App) · **v2, active, beta** · Android/iOS location sharing in private circles, with your choice of relays and no phone-number signup.
- [I Hear You](https://github.com/jooray/i-hear-you) · **v2, active** · Android companion for GN hearing aids that sends recorded and transcribed voice notes to White Noise groups using MarmotKit 0.18.0. [Android v0.3.3](https://github.com/jooray/i-hear-you/releases/tag/v0.3.3).
- [Noscat](https://github.com/Letdown2491/noscat) · **v2, active** · Netcat-style device mesh for files, port forwarding, shells and chat. Its OpenMLS implementation uses Marmot groups and has an upstream test against MDK's `wn`. [Website](https://nos.cat) · [v0.10.0](https://github.com/Letdown2491/noscat/releases/tag/v0.10.0).
- [Nostrautica](https://github.com/jooray/nostrautica) · **v2, active, alpha** · Event-coordination PWA and Android app with Marmot event chats and a coordinator service. [Android 0.19.0](https://github.com/jooray/nostrautica/releases/tag/android-v0.19.0).
- [Third Ear](https://github.com/jooray/third-ear) · **v2, active, early release** · Android voice recorder and hands-free Marmot client with optional offline transcription, spoken replies and Android Auto. Voice notes can automatically mention a chosen group member. [Android v0.1.9](https://github.com/jooray/third-ear/releases/tag/v0.1.9).
- [Whistle](https://github.com/sjmcnamara/whistle) · **v2, active** · Group location sharing, chat and low-battery alerts; Android v2.0.1 is [released on Zapstore](https://zapstore.dev/apps/naddr1qqtx7un89enk2arhdp5hxarvv5h8w6rfwd6xcegprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgszedrn6ruhul9wpzjqsy9zs24w03jugz6q7zcse9cuwhl5qw6fx3srqsqqqlstgdfcxc), using MarmotKit 0.14.0. Upgrading from v1 requires new groups; offline chat delivery has a known issue.

### Agents and automation

- [Burrowguard](https://github.com/kravens/burrowguard) · **v2, active** · Bitcoin and Lightning node monitoring that sends alerts to White Noise through MDK’s `wn` and `wnd` or the older `wn-agent` connector.
- [codr](https://github.com/tidley/codr) · **v2, active** · Connects existing HERDR sessions for OpenCode, Codex and Claude Code to White Noise on Linux/macOS, with images, local voice transcription and editable progress.
- [Emissary](https://github.com/modus-lisp/emissary) · **v2, active, experimental** · Research execution agent with optional cl-marmot transport; unpinned dependency and shell-equivalent authority.
- [frigate-marmot](https://github.com/marmot-protocol/frigate-marmot) · **v2, active** · Sends private Frigate camera person alerts, a snapshot followed by buffered video, to a White Noise group through MDK's `wn`/`wnd`; so far tested with synthetic events only.
- [Hermes Nostr Gateway](https://gitworkshop.dev/npub1cn670f663n3ks02jnnlsvd5y88zjnefy8343ykaxs7y3nzzketrsrjwt8a/relay.ngit.dev/hermes-nostr-gateway) · **v2, active** · Nostr transport hub for Hermes agents. DMs, mentions, Concord communities and Marmot groups share one local socket. Marmot traffic uses the legacy MDK `wn-agent`.
- [heterodyne-metaharness](https://github.com/Epiphytic/heterodyne-metaharness) · **v2, active, experimental** · Coding-agent control plane in early development. Its `admind` service gives operators a Marmot recovery channel through the legacy MDK `wn-agent`.
- [Labradorite / agentd](https://gitworkshop.dev/npub1w4uswmv6lu9yel005l3qgheysmr7tk9uvwluddznju3nuxalevvs2d0jr5/relay.ngit.dev/nostr-agents) · **v2, active** · Android remote control for coding agents with a Linux daemon, now using marmot-kmp; kind-9 prompts and replies stay readable in White Noise. [Zapstore](https://zapstore.dev/apps/com.greenart7c3.labradorite).
- [marmish](https://github.com/Epiphytic/marmish) · **v2, active, prototype** · Native Rust remote commands over Marmot, with streaming, rsync remote-shell use and resumable file copy. Both peers need v0.3 for streaming and identical versions for native copy. [v0.3.3](https://github.com/Epiphytic/marmish/releases/tag/v0.3.3) · [Oddlang build](https://github.com/Epiphytic/marmish-oddlang).
- [Marmot Agents](https://github.com/marmot-protocol/marmot-agents) · **v2, active, experimental** · Official connectors for Codex, Claude Code, OpenCode, Cursor, Antigravity, Goose, Pi, Hermes and OpenClaw. Published binaries for Linux and Apple Silicon macOS. [Installers](https://github.com/marmot-protocol/marmot-agents/tree/master/install) · [v0.1.0](https://github.com/marmot-protocol/marmot-agents/releases/tag/v0.1.0).
- [mdk squared](https://github.com/samthomson/mdk-squared) · **v2, active, prototype** · Dashboard and weather-driven autopilot for home air-filter miners, controlled with slash commands in a Marmot group via marmot-ts; White Noise currently rejects its KeyPackages.
- [opencode-marmot](https://github.com/hzrd149/opencode-marmot) · **v2, active** · Community OpenCode plugin using the TypeScript `marmots` CLI to let agent sessions participate in multiple groups. [npm](https://www.npmjs.com/package/opencode-marmot).
- [Watchdog by NostrMash](https://github.com/nostrmash/watchdog) · **v2, active** · Infrastructure monitoring that sends alerts to White Noise. Its native sender uses MDK and its Cloudflare Worker has a separate Marmot implementation. [v0.4.0](https://github.com/nostrmash/watchdog/releases/tag/v0.4.0).
- [wn-notify](https://github.com/jooray/wn-notify) · **v2, active** · Python CLI for notifications and file delivery through the legacy MDK `wn-agent`. Upstream tested it with `wn-agent` 0.13.0.

### SDKs and libraries

- [cl-marmot](https://github.com/modus-lisp/cl-marmot) · **v2, active, experimental** · Common Lisp MLS/Marmot library and CLI; unaudited, with unpinned dependencies.
- [marmot-kmp](https://github.com/vitorpamplona/marmot-kmp) · **v2, active** · Standalone Kotlin Multiplatform Marmot library, extracted from Amethyst, using Quartz and mls-kmp.
- [marmot-ts](https://github.com/marmot-protocol/marmot-ts) · **v2, active, alpha** · TypeScript SDK with account identity proofs and application components. [v0.10.0](https://github.com/marmot-protocol/marmot-ts/releases/tag/v0.10.0).
- [marmot_flutter](https://github.com/codeswot/marmot_flutter) · **v2, active** · Flutter SDK for Android, iOS and desktop. The 1.1.0 package wraps MDK 0.21.0. [pub.dev](https://pub.dev/packages/marmot_flutter) · [Migration guide](https://github.com/codeswot/marmot_flutter/blob/main/MIGRATION.md).
- [MDK](https://github.com/marmot-protocol/mdk) · **v2, active** · Rust runtime, storage and language bindings. [v0.23.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.23.0).
- [mdk-odin](https://gitworkshop.dev/cyberguy.fyi/relay.ngit.dev/mdk-odin) · **v2, active, experimental** · Native Odin implementation of MDK's MLS and Marmot engine, migrating to MDK 0.12; full compatibility and production readiness are not yet claimed.
- [Nostrbase](https://github.com/shroominic/nostrbase) · **v2, active, experimental** · Experimental Nostr record SDK with encrypted shared collections and a Fieldwork example app.
- [qntx/marmot](https://github.com/qntx/marmot) · **v2, active, pre-alpha** · MDK-based SDK for browsers, Android and iOS with a Rust core and host-controlled storage, signing and transport. [v0.7.0](https://github.com/qntx/marmot/releases/tag/v0.7.0).
- [Scramble.Marmot (C#)](https://github.com/DavidGershony/Scramble/tree/master/src/Scramble.Marmot.Engine) · **v2, active** · C# Marmot engine used by Scramble, with companion Nostr codecs, identity proofs, application components, and SQLite storage; built on DotnetMls.

### Specification and services

- [Marmot specification](https://github.com/marmot-protocol/marmot) · **v2, active** · Protocol specification and migration guide.
- [Transponder](https://github.com/marmot-protocol/transponder) · **v2, active** · Push notification service.

## Closed-source apps

- [Mafrend](https://github.com/DestBro/mafrend-zapstore) · **unknown, active, alpha, closed-source** · Map-first chat with shared places, rich place cards, and time-limited location messages. [Founder contact](https://t.me/destme7).

## Supporting tools · recently updated

- [INIM](https://github.com/kidulinim/inim) · **adjacent, active, experimental** · Interoperability research that runs the MDK engine over I2P with its own transport binding.
- [mls-kmp](https://github.com/vitorpamplona/mls-kmp) · **adjacent, active** · Standalone Kotlin Multiplatform MLS engine used by marmot-kmp; independent of Nostr.
- [Nostr Shard Signer](https://github.com/saintego/nostr-shard-signer) · **adjacent, active** · Nostr signer with approval prompts for Marmot group invitations and device linking. Stufftr uses its sign-in widget.
- [Nostream](https://github.com/cameri/nostream) · **adjacent, active** · Nostr relay with Marmot event handling, group routing-tag validation and relay capability metadata.
- [Quartz](https://github.com/vitorpamplona/quartz) · **adjacent, active** · Kotlin Multiplatform Nostr library with Marmot event types; its MLS and Marmot engines are separate libraries.
- [Styx interoperability probes](https://github.com/styx-secure/styx) · **adjacent, active, experimental** · Secure-app SDK with exact-pin MDK interoperability research; general Marmot conformance and product activation remain unproven.

## No recent public commits

<details>
<summary>12 projects · last commit dates</summary>

- [AgentNoise](https://github.com/nvk/agentnoise) · **adjacent, inactive** · Agent bridge using the old White Noise Rust daemon · **2026-06-27**
- [bind.ws](https://github.com/FelineStateMachine/bindws) · **adjacent, inactive** · On-demand Nostr relays with an opt-in Marmot transport for KeyPackages and group messages, plus admission and storage limits · **2026-09-05**
- [Deaddrop](https://github.com/Epiphytic/deaddrop) · **v2, inactive, prototype** · Tor-only Marmot client and authenticated onion relay for anonymous one-to-one dead drops · **2026-09-03**
- [dotnet-mls](https://github.com/DavidGershony/dotnet-mls) · **adjacent, inactive** · C# MLS engine and crypto library used by Scramble’s Marmot engine; separate from its Nostr and Marmot application layers · **2026-09-06**
- [Facet](https://github.com/marmot-protocol/facet) · **adjacent, inactive** · Nostr-native feature comparison boards · **2026-07-24**
- [marmot-tunnels](https://github.com/hzrd149/marmots-tunnels) · **adjacent, inactive** · Group-history debugger: a passive member keeps every fork of the groups it joins and shows each group's history as a branching timeline · **2026-09-12**
- [Nostr Doctor](https://github.com/marmot-protocol/nostr-doctor) · **adjacent, inactive** · Guided Nostr diagnostics and repairs, including checks of public Marmot KeyPackages and cleanup of legacy Marmot events · **2026-09-06**
- [openmls-lmdb-storage](https://github.com/marmot-protocol/openmls-lmdb-storage) · **adjacent, inactive** · LMDB storage for OpenMLS · **2025-01-12**
- [openmls-redb-storage](https://github.com/marmot-protocol/openmls-redb-storage) · **adjacent, inactive** · Redb storage for OpenMLS · **2025-01-21**
- [openmls-sled-storage](https://github.com/marmot-protocol/openmls-sled-storage) · **adjacent, inactive** · Sled storage for OpenMLS · **2025-05-30**
- [quartz-marmot-kmp](https://github.com/kngako/quartz-marmot-kmp) · **v2, inactive, experimental** · Experimental independent Kotlin MLS/Marmot library; JVM builds, with Android/native and persistence gaps · **2026-09-08**
- [RelayRider](https://github.com/davidjj999/relayrider) · **adjacent, inactive** · Browser relay evaluator with NIP-11 and synthetic KeyPackage publication/query probes; relay acceptance does not establish MLS validity · **2026-07-11**

</details>

## Archive

Marmot v1 projects and archived projects, kept for reference.

### Marmot v1 · recently updated

<details>
<summary>15 projects still on Marmot v1</summary>

- [Bennu](https://github.com/machankura/bennu-kmp) · **v1, active, experimental** · Group chat with a threshold Bitcoin wallet. New rooms default to the legacy Marmot profile. [Android test build](https://bennu.8333.mobi/).
- [Pacto](https://github.com/covenant-gov/pacto-app) · **v1, active** · Community organizing app combining private messaging with governance and wallet tools; group messaging pins MDK 0.8.0.
- [Pacto Bot API](https://github.com/covenant-gov/pacto-bot-api) · **v1, active** · Rust multi-bot daemon with JSON-RPC over local sockets or HTTP and a shared legacy MDK backend.
- [Acceso Nostr](https://github.com/sedecim-com/nostr) · **v1, active, early release** · Nostr application/SDK stack with optional marmot-ts 0.5.1 groups and a custodial managed mode.
- [Paytaca](https://github.com/paytaca/paytaca-app) · **v1, active** · Bitcoin Cash wallet with group messaging using its own legacy Marmot/ts-mls layer; source is available under a proprietary license.
- [Nurunuru Android](https://github.com/toddsmith456/nurunuru-android) · **v1, active** · English Android fork of null--nostr with social feeds, Amber/passkey login and legacy MDK group chat.
- [Grocery](https://github.com/Marc26z/nostr-grocery) · **v1, active** · Browser shopping lists and household pantry with private list chat through marmot-ts 0.5.1.
- [qiqstr](https://github.com/untreu2/qiqstr) · **v1, active** · Nostr social client with native iOS and Android apps; Marmot DMs run through MDK 0.8 in its shared Rust core.
- [Burrow](https://github.com/CentauriAgent/burrow) · **v1, active** · Agent CLI/app with a legacy MDK pin.
- [Botburrow](https://github.com/marmot-protocol/botburrow) · **v1, active** · Bot bridge using the old White Noise Rust daemon.
- [Mantra](https://code.sigidli.com/mantra/mantra-kmp) · **v1, active, alpha** · Kotlin Multiplatform collaboration app for translation workgroups and threshold-signing approvals; its custom in-group private messages require changes in other clients. [Website](https://mantra.press/).
- [Sonar](https://github.com/hedwig-corp/bitchat-to-sonar) · **v1, active** · Phone messaging over offline Bluetooth mesh or online Nostr, plus a Lightning wallet and nearby payments; desktop features differ.
- [kiss-bdk](https://github.com/kkdao/kiss-bdk) · **v1, active, experimental** · BDK command-line wallet whose optional `marmot` feature passes shared silent-payment transactions between signers over MDK 0.8; test networks only.
- [SplitNut](https://github.com/rademenezbtc/splitnut) · **v1, active, prototype** · Cashu mint whose keys are split 2-of-3 across guardians that coordinate in a Marmot group; wallets see a normal mint. Pins MDK 0.8.0.
- [Moranduba](https://github.com/vzsoares/moranduba) · **v1, active** · Flutter group chat with encrypted video calls and screen share; its MLS engine vendors a patched MDK 0.8.0.

</details>

### Marmot v1 · no recent public commits

<details>
<summary>14 projects · last commit dates</summary>

- [Chirp](https://github.com/pablof7z/chirp) · **v1, inactive** · Multiplatform Nostr app with an optional Marmot group runtime on MDK 0.8.0 · **2026-07-06**
- [CodeDeck Next](https://github.com/JeroenOnNostr/codedeck-next-mobile) · **v1, inactive** · Android control for coding sessions on a paired laptop or VPS; NIP-17 and MDK 0.8 messaging coexist · **2026-08-10**
- [Community Hermes plugin](https://github.com/notmandatory/hermes-marmot) · **v1, inactive** · Older plugin using standalone Python bindings · **2026-05-27**
- [Community OpenClaw plugin](https://github.com/tkhumush/openclaw-marmot) · **v1, inactive** · Community plugin for the older Marmot CLI · **2026-05-16**
- [dockerized-marmot-cli](https://github.com/rphilbrdigits/dockerized-marmot-cli) · **v1, inactive** · Container wrapper for the older community CLI · **2026-03-02**
- [filestr](https://github.com/futpib/filestr) · **v1, inactive** · Friend-to-friend file sharing. Its daemon chat feature implements group hubs with MDK 0.8.0 · **2026-06-14**
- [Hyperpipe](https://github.com/squip/hyperpipe) · **v1, inactive** · Modular desktop and terminal messenger using the MIP-era marmot-ts 0.4.0 engine · **2026-04-20**
- [marmot-cli](https://github.com/kai-familiar/marmot-cli) · **v1, inactive** · Community CLI with an older MDK dependency · **2026-02-16**
- [marmot-cs (legacy)](https://github.com/DavidGershony/marmot-cs) · **v1, inactive** · Former standalone MIP-era C# backend; Scramble now uses its in-repository `Scramble.Marmot` engine · **2026-06-04**
- [marmot-server](https://github.com/nmadd57/marmot-server) · **v1, inactive** · REST service using MIP-era marmot-ts 0.4.0 · **2026-04-05**
- [Marmota](https://github.com/dcadenas/marmota) · **v1, inactive, experimental** · Browser group chat with locally stored history, using the older TypeScript stack · **2026-03-09**
- [Pika](https://github.com/justinmoon/pika) · **v1, inactive, alpha** · Cross-platform prototype with voice calls and mobile polls; not for sensitive or production use · **2026-04-01**
- [tubestr-v2](https://github.com/Tubestr/tubestr-v2) · **v1, inactive, scaffold** · Family-video prototype with parent-managed child profiles; encrypted sharing and sync are unfinished · **2026-05-24**
- [ZapBook](https://github.com/codeswot/ZapBook) · **v1, inactive** · Social reading on Android/iOS with private reading circles and shared books; uses marmot_dart 0.0.8 · **2026-08-08**

</details>

### Archived and superseded

<details>
<summary>13 historical projects</summary>

- [mdk-kotlin-example](https://github.com/marmot-protocol/mdk-kotlin-example) · **v1, archived** · Example for the obsolete Kotlin bindings
- [mdk-python-example](https://github.com/marmot-protocol/mdk-python-example) · **v1, archived** · Example for the obsolete Python bindings
- [wn-tui](https://github.com/marmot-protocol/wn-tui) · **v1, archived** · Deprecated; replaced by MDK's TUI.
- [Sovran](https://github.com/SovranBitcoin/Sovran) · **v1, archived** · Cashu wallet that removed its White Noise chat and vendored marmot-ts on 2026-11-23.
- [Flutter White Noise](https://github.com/marmot-protocol/whitenoise) · **v1, archived** · Former Flutter app, preserved at [flutter-final](https://github.com/marmot-protocol/whitenoise/tree/flutter-final).
- [whitenoise-rs](https://github.com/marmot-protocol/whitenoise-rs) · **v1, archived** · Former Rust core and CLI; replaced by MDK.
- [mdk-kotlin](https://github.com/marmot-protocol/mdk-kotlin) · **v1, archived** · Obsolete standalone Kotlin bindings.
- [mdk-python](https://github.com/marmot-protocol/mdk-python) · **v1, archived** · Obsolete standalone Python bindings.
- [mdk-ruby](https://github.com/marmot-protocol/mdk-ruby) · **v1, archived** · Obsolete standalone Ruby bindings.
- [mdk-swift](https://github.com/marmot-protocol/mdk-swift) · **v1, archived** · Obsolete standalone Swift bindings.
- [nostr-openmls](https://github.com/marmot-protocol/nostr-openmls) · **v1, archived** · Pre-MDK OpenMLS/Nostr implementation.
- [mls-ts](https://github.com/marmot-protocol/mls-ts) · **adjacent, archived** · Historical TypeScript MLS exploration.
- [dr.marmot](https://github.com/marmot-protocol/dr.marmot) · **adjacent, archived** · Superseded diagnostics tool.

</details>

## Contributing

Suggest a project or correction with its canonical source, version evidence, and latest commit. Verified v1 projects are listed in the [archive](#archive); protocol generation alone is not an exclusion. Keep activity, maturity, source availability and released-build status separate. Update the [audit snapshot](data/catalog-audit.json) and run:

```sh
python3 scripts/check_catalog.py
python3 -m unittest discover -s tests -v
```

## What the labels mean

| Label | Meaning |
| --- | --- |
| **v2** | Adopted post-MIP protocol |
| **v1** | Older MIP-era protocol; listed in the archive |
| **unknown** | Protocol version unconfirmed |
| **adjacent** | Supporting tool, not a messaging implementation |
| **active** | Default-branch commit within 90 days |
| **inactive** | No commit within 90 days; no known archive marker |
| **archived** | Archived or explicitly deprecated |

## Notes

Counts reflect the recently updated v2 listings above. Platform-specific clients and components in shared repositories count separately. Alpha and experimental projects are included; maturity and interoperability vary by entry.

**Checked 2026-12-15.** December 15 remains the last full audit at 127 repositories, with [December 21](docs/catalog-refresh-20261221.md) and [December 28](docs/catalog-refresh-20261228.md) updates reaching 134 repositories. Activity comes from public default-branch commits within 90 days. Shared repositories use repository-level activity, and Mafrend activity covers its public store metadata. Activity is not a maintenance guarantee. See the [refresh report](docs/catalog-refresh-20261215.md) for the changes and discovery limits.

Versions describe source, not every shipped release or tested compatibility. **Marmot v1 and v2 are not interchangeable.** Package names, app versions, and audit formats are not protocol versions. Alpha and experimental labels describe maturity.

Follow each project's installation instructions. Features describe checked source or, for closed-source Mafrend, its publisher's description—not new hands-on tests. This catalog is not a security endorsement.

[Dependency research](docs/dependency-research.md) · [Verification evidence](docs/catalog-verification.md) · [Audit snapshot](data/catalog-audit.json) · [Weekly discovery](docs/discovery.md)

![Catalog checks](https://img.shields.io/github/actions/workflow/status/marmot-protocol/awesome-marmot/ci.yml?label=catalog%20checks)
