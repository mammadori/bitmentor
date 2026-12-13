# Features

What bitmentor does, and how to turn each part on. The longer explanations are in the pages linked from the table.

Five of the features below can be turned off by a community, one by one: see [Turning features off](#turning-features-off).
Two are experimental, and off unless a community turns them on: see [Experimental features](#experimental-features).

| Feature | How to turn it on |
|---|---|
| Sign-in with LNURL-auth, or a link by email | Always on; email needs `EMAIL_HOST` |
| A wallet connected to an account that was opened with an email (or with another wallet) | Always on: «Sign in with a wallet too» under «Your account» in the panel, `/shops/wallet/`. The wallet signs a code and the owner confirms on the page; up to 5. After one is connected or taken away the shops' Lightning address waits `LIGHTNING_CHANGE_DAYS`, as after a new recovery email, and the owner is told by email. Taking one away signs the account out everywhere else. At its first sign-in the wallet's holder is asked whether the account is theirs. A wallet that already opened an account of its own is connected only if that account holds nothing |
| The discounted price rounded down to a whole amount, at the register | The owner's choice in the register's settings, off by default: see [The register's settings](register-settings.md) |
| The register in the browser: it asks the shop's Lightning address for each invoice (LNURL-pay) and checks the payment with LUD-21 `verify`; the sales stay on the phone. One screen like a phone app: the amount, the keypad and one round menu button (history and day closing, settings, practice and training, help, leaving the panel). The page loads only what the keypad needs; the QR code, the Nostr copies and (where it is turned on) on-chain load at their first use, and the copy for when the site does not answer keeps them all. On a PC or a tablet it is a till: the day beside the keypad, the amount typed on the keyboard, the history beside the keypad ([On a PC or a tablet](register-settings.md#on-a-pc-or-a-tablet)) | Always on; `register` in `community.yml` sets the price sources, the `tolerance` and `max_rate_age`. Wallets: [Choosing wallets](../wallets.md) |
| A shop with several branches: one shop and one register, a point on the map for each place | Always on: «The other places of your shop» in the panel, and «More than one place? Add the others» in the shop's form (`/shops/places/<shop>/`), or the shop in `/admin/`; up to 20. The owner says for each whether it is on the map and, if they like, its phone; a new place and a new address wait for the community's approval where new shops do, and a place taken away can be taken back for 30 days: see [A shop with several places](shop-places.md). `/shops.json` gives the ones the public sees as `places` (address, city, latitude, longitude, and the phone when there is one) beside today's fields, only for a shop that has some. Each can be linked to its own element on OpenStreetMap: see [OpenStreetMap](openstreetmap.md#a-shop-with-several-places) |
| Registers for the staff, one per person, paired from the owner's phone with a one-time code | Always on: see [Registers for the staff](staff-registers.md) |
| The practice register: four exercises with a pretend customer (five with on-chain turned on), nothing real | Always on: see [The practice register](practice.md) |
| On-chain at the register, for special cases, set up on the owner's phone | **Experimental, off by default.** `experimental: {onchain: true}` in `community.yml`, then the register's settings; `register.explorers`: see [On-chain at the register](onchain.md) |
| Close the day: history, day closing, CSV and encrypted copy, all on the phone | Always on: see [History and day closing](end-of-day.md) |
| Copies on Nostr: each register keeps an encrypted copy on the community's relays | `register.relays` in `community.yml`: see [Copies on Nostr](nostr-copies.md) |
| The owner changes the shop's Lightning address: same shop, same sign | Always on; `LIGHTNING_CHANGE_DAYS`: see [Changing a shop's Lightning address](address-change.md) |
| The guardian probes each shop's Lightning address and tells the merchant when it stops working | `manage.py check_lightning` with its timer: see [The guardian](lightning-guardian.md) |
| Certified shops: a working address and an owner with the basic pass | The same timer: see [Certified shops](certified-shops.md) |
| Map, search, discounts | Always on. A link can open the map already filtered: `/shops/map/?q=bakery&discount=1&lightning=1` fills the search box (at most 100 characters) and ticks «Only with a discount» and «Only Lightning» (`1` only); each part is optional. The map's script reads them, the page never writes them, and the address bar does not change while one types |
| The shop page behind the sign's QR code | Always on; `shop_page` in `community.yml`: see [The shop page](shop-page.md#the-shop-page) |
| The customer at the till with no wallet: three screens and plain answers | Always on; `shop_page.wallets`: see [The customer at the till](customer-path.md) |
| What customers see of a shop: the owner chooses what is shown | Always on: see [What customers see of a shop](shop-details.md) |
| Closed for a while: holidays or works said kindly, with no alarms | Always on: see [Closed for a while](vacation.md) |
| Historic shop: from the day after its closing day, stays on the map with its own marker | `closed_on` in `/admin/` or in the `import_shops` JSON |
| Suspension from maps and lists, never blocking the register | `/admin/` |
| No shop goes on the map, the lists or the counts until someone approves it (`approved_on`, `approved_by` in `/admin/`); the register works at once, the moderators are told (Telegram, or the community's email or `moderators_emails`), and `/admin/today/` approves with one click. Once a shop is approved (one click, the action of `/admin/`, the volunteers' area) its owner is told, after the commit and without the approver's page waiting: an email to the confirmed recovery address and a message in the shop's own Telegram chats, with the link to the panel and only what is true: «on the map» for a shop the public lists show, otherwise «approved» and what still keeps it off when the owner can act on it (the wallet, the position); the link to its page and word that the sign can be printed only when they serve: until the approval the printable sign waits ([The sign waits for the approval](shop-page.md#the-sign-waits-for-the-approval)), the register never does (an owner with neither hears nothing; shops approved as they are brought hear nothing). A shop that looks like a copy of one already there (the same name nearby, the same website, phone or email) asks for a box ticked first ([What to do today](dashboard.md)). A waiting shop that is not for the map (a trial, a duplicate) can be set aside from `/admin/today/`: still not approved and off the map, no longer asked about, its owner reads why in the panel; it can be put back among the waiting ones or approved later. Shops imported from a list, moved from another site or written in `/admin/` are approved by whoever brings them | On by default; `features: {approval: false}` in `community.yml` turns it off |
| The merchant's training, the «pass» | `training` in `community.yml`: see [The merchant's training](merchant-training.md) |
| The merchant's path in the panel, from a working register to a certified shop | Always on (`shops/journey.py`) |
| The owner's panel by stages: on top, each shop's current stage with one step and one button (the wallet, the trial, the first takings, the basic pass, on the map, the routine, the rest, going further); everything else closed below under «Everything, if you want». Worked out from what the site already knows; the sales are counted only on the owner's phone | On by default; `stages` in `community.yml` for the days and the sales; `features: {stages: false}` turns it off: see [The panel by stages](panel-stages.md) |
| Something wrong?: the merchant asks the community for help with one tap | Always on: see [Something wrong?](help.md) |
| What to do today, the community's list | `/admin/today/`: see [What to do today](dashboard.md) |
| Diagnosis of a shop for whoever answers a merchant's call | `manage.py diagnose_shop`: see [helpdesk.md](../helpdesk.md) |
| Staff and shops kept apart: the staff cannot pass for a merchant | Always on: see [Staff and shops kept apart](staff-and-shops.md) |
| The moderators' group, with only the rights its work needs | `manage.py moderators add <name>`: see [The moderators](../operations.md#the-moderators) |
| Staff groups named by the community, with bundles of rights (moderation, meetups) or single rights of them | `staff_groups` in `community.yml`; without it, the Moderators group: see [The staff groups](staff-groups.md) |
| Meetups of the community, with a calendar feed (`/meetups.ics?city=<name>` for one city) | `meetups` in `community.yml`: see [Meetups](meetups.md) |
| OpenStreetMap: shops linked to the free map, read once a month, with the tags it should have for a person to change by hand | `osm` in `community.yml`: see [OpenStreetMap](openstreetmap.md) |
| Writing to OpenStreetMap: `manage.py osm_upload`, run by a person, sends those tags | **Experimental, off by default.** `experimental: {osm_upload: true}` in `community.yml`: see [Automatic edits](openstreetmap.md#automatic-edits) |
| The map's tiles served by the site, so the visitors' addresses never reach OpenStreetMap | **On by default.** `TILE_PROXY=off` in `.env` goes back to OpenStreetMap directly: see [The map's tiles](map-tiles.md) |
| Public and private parts of a page | `::: private` blocks: see [Public and private parts of a page](private-pages.md) |
| Team access to a site under construction: a person whose address changes signs with a Lightning wallet, and that browser counts as an allowed address | **Optional, off by default.** `TEAM_ACCESS=on` in `.env`, then invites in `/admin/`: see [Team access with a Lightning wallet](team-access.md) |
| The volunteers' area: a moderator's team key opens the day's list, the requests for help, the OpenStreetMap requests, the register of account changes and (when allowed) the approval of new shops on pages of the site, outside `/admin/`, also on an open site | **Optional, off by default.** `TEAM_AREA=on` with `TEAM_ACCESS=on` in `.env`, then an invite with the role moderator: see [The volunteers' area](team-access.md#the-volunteers-area) |
| A second factor for `/admin/`: a passkey or a code from an app after the password | **Optional.** Each staff account adds one for itself; `ADMIN_SECOND_FACTOR=required` or `passkey` in `.env` asks it of everyone: see [`/admin/` and access log](../configuration.md#admin-and-access-log) |
| Sign-in to `/admin/` with a Lightning wallet, the hobby level | **Optional, off by default.** `ADMIN_WALLET_SIGN_IN=on` with `ADMIN_SECOND_FACTOR=optional`: same section |
| The settings watch: the moderators are told when a security setting changes between two starts | On; `settings_watch: {enabled: false}` in `community.yml`: see [The settings watch](../configuration.md#the-settings-watch) |
| Read-only Blossom server for the theme's files | `blossom: true` and `BLOSSOM_HOSTS`: see [Blossom](blossom.md) |
| Shops signed on Nostr, and NIP-05 names | `NOSTR_SECRET_KEY`, `NOSTR_RELAYS`, `manage.py publish_nostr` |
| Onion address | `docker compose --profile tor up -d`; `ONION_LOCATION` in `.env` |
| Telegram notifications | `TELEGRAM_BOT_TOKEN`. A shop's owner writes its chat in «Advanced options»: up to three chat numbers or `@name`s, separated by commas, each one getting its own copy of the shop's notices (not a moderators' chat, not twice the same). `TELEGRAM_MODERATION_CHAT` takes several chats too ([Every variable](../configuration.md#every-variable)) |
| Donations with QR | `donations` in `community.yml` |
| Previews for shared links | `share_image` in `community.yml` |
| Route | `route` in `community.yml` |
| Import of existing shops | `manage.py import_shops file.json` |
| Moving shops to another bitmentor site | `manage.py export_shops`, `import_moved_shops`: see [Moving the shops](moving-shops.md) |
| A training site in one command, with made-up shops in every state | `manage.py demo_data`: see [A training site in five minutes](demo.md) |

## Turning features off

Five parts of the site are optional. A community that writes nothing keeps them all, and sees no change. To turn one
off, write `false` in a `features` block of `community.yml` (the block, commented, is in
`examples/community/community.yml`):

```yaml
features:
  certified: false
  vacation: false
  practice: false
  approval: false
  stages: false
```

A feature that is off goes quiet everywhere: it is not in the merchant's panel, in the public pages, in the maps, in
the messages (Telegram, email, the morning summary), and its addresses answer 404 to everybody, signed in or not. Its
commands end cleanly (exit code 0) and say it is off, and their timers do nothing. **Nothing is deleted:** the data stay
in the database, and turned on again (remove the line, or write `true`, then restart: `docker compose restart web` when
you run from the sources, a new image of the community on a release machine, since the file is read once when the
site starts) everything is back as it was. A name that is not a feature, or a value that is not `true` or `false`, does nothing (the feature stays
on): `manage.py check` warns (`shops.W003`), and `manage.py preflight` lists the features that are off.

| Switch | What goes away | What stays |
|---|---|---|
| `certified` | The "Certified shop" badge and its sentence on the shop page, the list and the map; the `certified` field of `/shops.json` (absent, not `false`); the private part of the pages for the owners of certified shops (`::: private` blocks, [Public and private parts of a page](private-pages.md)); the certificate's milestone in the merchant's path; the "Certified" column, filter and the revoke and allow actions in `/admin/`; the certificate lines of the diagnosis | The icons of how recently the Lightning address answered (they are not the badge), and the certificates already given or revoked: `check_lightning` keeps working them out, in silence, so they are all there when it is turned on |
| `vacation` | The "Closing for a while?" and "Welcome back" cards in the panel; the four addresses `/shops/break/…` (404); "Closed for holidays · back on…" on the shop page, the list and the map card; `break` in `/shops.json` (absent) and the `break` tag of the Nostr event; the welcome back message of `check_lightning`; the "closed for a while" count and the "closed for over three months" line of the dashboard; the closure lines of the diagnosis. The icons and the path stop forgiving the days a shop was closed | The closures written, and the Closures table in `/admin/`, so that the community can shorten or remove one. One that has a day to open again and is running keeps the dashboard and the guardian quiet until that day, and at most 92 days from its first (a shop away on holiday raises no false alarm, a fault never stays quiet for months); if the Lightning address is broken meanwhile, the dashboard has one line to know (`closed_lightning`) and the community is told the day the closure ends, without the welcome back to the merchant. One with no day ("until I say so") counts for nothing at once, because nobody could end it. A shop that sells while closed has its alarms as always. The register is never touched. `manage.py preflight` counts the closures running |
| `practice` | The "Practise without money" buttons and links (panel, the owner's and the staff's register, the first day); `/shops/practice/…` and `/shops/register/p/…/practice/` (404); the practice lines of the diagnosis | The practice register writes nothing: there is nothing to keep |
| `approval` | The wait for an approval: a shop its owner writes on the site is approved as it is saved and goes on the map, the lists and the home's counts at once, and the moderators are not told of it. No owner is told of an approval, not even of a shop that was already waiting | The shops already waiting keep waiting, on `/admin/today/`, until someone approves them. The approval action and the "awaiting approval" filter stay in `/admin/`. The signals of the shops that look like copies go away with it: the box to tick, the "Check before approving" block and messages, the "Check this shop" message after an owner's edit |
| `stages` | The stages on top of the owner's panel, the «Everything, if you want» fold and the panel's script that counts the sales on the phone (`static/stages.js`): the panel is again exactly the one without stages, everything at once | The `stages` block of `community.yml`, unused; nothing is stored for the stages, so there is nothing to keep |

## Experimental features

Two parts of the site are experimental. They are off, and a community that writes nothing never meets them. To turn one
on, write `true` in an `experimental` block of `community.yml` (the block, commented, is in
`examples/community/community.yml`), then restart as for a feature turned off:

```yaml
experimental:
  onchain: true
  osm_upload: true
```

Experimental means this, here: the feature works and has its tests, but it has had less review and less real use than
the rest, it may change or go in a later version, and it is not what a community should start with. Turn one on when you
need it, after reading its page.

Off, an experimental feature is as quiet as a feature turned off: nothing in the panels, the public pages, the maps and
the messages, its addresses answer 404, its commands end cleanly (exit code 0) and say it is off. **Nothing is
deleted**, on the site or on the merchants' phones: turned on, everything is back as it was, with two things to know for
on-chain. A sale that was waiting for an on-chain payment when it went off is no longer looked at: the history says at
once to check it in the wallet, and a cancelled one gets no late look. And a staff register paired while it was off
carries no on-chain: it needs a new code afterwards. Only a YAML `true` (not a text in quotes) turns one on: a name that
is not an experimental feature, or a value that is not true or false, does nothing (the feature stays off):
`manage.py check` warns (`shops.W011`), and `manage.py preflight` lists the experimental features that are on.

| Switch | What it turns on | While it is off |
|---|---|---|
| `onchain` | [On-chain at the register](onchain.md): the on-chain part of the register's settings, "OK, on-chain" under the keypad, the count of the addresses on the site (`ChainCount`) and the owner's own explorer, the explorers in the register's content security policy, the on-chain key in a staff register's pairing code, the tick "I take on-chain payments too" in the new shop form with its sign on the shop page, the map, `/shops.json` and the tags for OpenStreetMap, the on-chain exercise of the practice register, the tick and the own explorer in a shop's form in `/admin/`, and the fake explorer of test sites (`FAKE_EXPLORER`) | The register takes Lightning only. A phone that had on-chain set up keeps its key, its count and its history, and offers no on-chain sale; the on-chain sales already made stay in the history and in the CSV, and one left waiting ends as "to check in the wallet", because no explorer is asked. The count on the site and the ticks of the shops stay in the database |
| `osm_upload` | `manage.py osm_upload`, which sends to OpenStreetMap the tags the monthly reading prepared ([Automatic edits](openstreetmap.md#automatic-edits)), and the lines of `/admin/today/` and of the monthly message that tell the staff to run it | [OpenStreetMap](openstreetmap.md) is still read, and the report still lists the tags OpenStreetMap should have: for a person to change by hand on openstreetmap.org. The merchants' requests are done by hand in the editor. The command says it is off and sends nothing |

In `community.yml`, `timezone` (for dates, UTC otherwise) and `map.featured_city` (limits the featured shops to one
city) are optional.

The look and the links, all in `community.yml` (see `examples/community/community.yml`):

- `theme_color` and `theme_color_dark`: the browser's bar colour, in light and dark mode. Without the dark one, the
  site stays light.
- `menu` and `footer_menu`: the pages in the top menu and in the footer, each a `slug`, an optional `path` and a label
  for each language.
- `links`: the community's profiles (a `label` and a `url`), shown in the footer and given to search engines as
  `sameAs`.
