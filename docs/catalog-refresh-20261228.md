# Catalog discovery · December 28, 2026

Fire Wisp and Suvidha Expenses bring Awesome Marmot to 52 active v2 clients and 134 audited repositories. [December 21 report](catalog-refresh-20261221.md) · [Audit snapshot](../data/catalog-audit.json)

| Client | Marmot integration |
| --- | --- |
| [Fire Wisp](https://github.com/mptfire/firewisp-web) | Fire Wisp resolves marmot-ts 0.10.0 for experimental opt-in Marmot group chat in Messages. [Package lock](https://github.com/mptfire/firewisp-web/blob/78a69f6f27837380c991cb0c6e28edce5ac3b817/package-lock.json) · [Group chat](https://github.com/mptfire/firewisp-web/blob/78a69f6f27837380c991cb0c6e28edce5ac3b817/src/components/chat/MarmotGroupPanel.tsx#L56-L69) |
| [Suvidha Expenses](https://github.com/Sri8397/suvidha-expenses) | Suvidha Expenses tracks spending and splits bills, pins marmot-jvm 2.2.1 for shared ledgers and group chats, and publishes v1.0.5 as a debug APK. [Build dependency](https://github.com/Sri8397/suvidha-expenses/blob/ec6e270d12d30cd5ddaaff14069ba02a01d8b181/app/build.gradle.kts#L110) · [Relay sync](https://github.com/Sri8397/suvidha-expenses/blob/ec6e270d12d30cd5ddaaff14069ba02a01d8b181/app/src/main/java/com/just_sri/suvidha/expenses/sync/PeerSplitRelaySync.kt) · [Android debug release](https://github.com/Sri8397/suvidha-expenses/releases/tag/v1.0.5) |

## Leads reviewed

- Twarie plans Marmot support. [Twarie README](https://github.com/ro61zzy/twarie/blob/813b6dc6bd58f982c4ade7812b09d9215e7617a4/README.md)
- Blash lists MLS as pending. [Blash README](https://github.com/hamza2234/Blash/blob/792d2cad2905b4d7afa469c8ebfa05cd9e9499e3/README.md)
- bitcoin-wn packages the White Noise background daemon for Python, and its referenced chat project documents NIP-17 for its default branch. [Daemon wrapper](https://github.com/codaing/bitcoin-wn/blob/61220740c53243c9faabcaf93245e93f55384769/README.md) · [Chat source](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/5b58f54012a7a05cbf2761d9230122bf941496c4/README.md)

## Coverage

Sources span public GitHub repositories and manifests, GitLab, the Nostr Compass archive, and release pages. Codeberg returned HTTP 429. All findings reflect public source and release records. [Discovery procedure](discovery.md)
