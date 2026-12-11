```
        .--.
       |o_o |      ::  T R E N C H   C O A T  ::
       |:_/ |
      //   \ \
     (|     | )     "In the velvet rain, the only
    /'\_   _/`\      honest face is a missing one."
    \___)=(___/
```

# TRENCH COAT

### *The shadows are your ally.*

[![live](https://img.shields.io/badge/live-trenchcoat.jonbailey.xyz-c9a227?style=for-the-badge&labelColor=0a0b14)](https://trenchcoat.jonbailey.xyz/)
[![license](https://img.shields.io/badge/license-AGPL--3.0-c9a227?style=for-the-badge&labelColor=0a0b14)](LICENSE)
[![python](https://img.shields.io/badge/python-3.11+-6b8f7a?style=for-the-badge&labelColor=0a0b14)](https://python.org)
[![status](https://img.shields.io/badge/status-1.3.4%20Circuit%20Desk-6b8f7a?style=for-the-badge&labelColor=0a0b14)](#development-roadmap)
[![opsec](https://img.shields.io/badge/opsec-legal--first-c9a227?style=for-the-badge&labelColor=0a0b14)](#legal-notice)
[![landing](https://img.shields.io/badge/site-trenchcoat.jonbailey.xyz-6b8f7a?style=for-the-badge&labelColor=0a0b14)](https://trenchcoat.jonbailey.xyz/)

<p align="center">
  <img src="assets/marketing/trench-coat-hero-velvet.jpg" alt="Trench Coat - film-noir watercolor privacy cloak in the rain" width="900"/>
</p>

<p align="center"><em>THE SHADOWS ARE YOUR ALLY | v1.3.4 Circuit Desk</em></p>

**Trench Coat** is a **legal-first, Tor-aware privacy cloak**: a desktop CLI plus Command Nexus that runs a **local SOCKS5 entry** and **chains hops you already run** (typically Tor, plus SOCKS5/HTTP proxies or a VPN's local SOCKS port). Defaults are **fail-closed**. Use is **within the law**.

It is **not** a VPN client, **not** Tor Browser, **not** an I2P client, and **not** a crime toolkit.

<p align="center">
  <img src="assets/logos/trench-coat-mark.png" alt="Trench Coat mark" width="120"/>
  &nbsp;&nbsp;
  <img src="assets/logos/trench-coat-logo.jpg" alt="Trench Coat logo" width="360"/>
</p>

<p align="center">
  <img src="assets/screenshots/trench-coat-infographic.png" alt="Trench Coat infographic - how the cloak works" width="720"/>
</p>

> **Not a crime toolkit.** No exploit packs. No "how to scam" modules. Serious privacy engineering for journalists, activists, researchers, and anyone who wants less of their life on a wiretap.

---

## Legal Notice

Trench Coat is for **legitimate privacy** only:

- Bypassing censorship and network discrimination  
- Reducing ISP / network observer tracking  
- Protecting people in high-surveillance environments  
- General operational security and personal privacy  

**Do not** use this software to commit crimes, harass people, facilitate fraud, or evade lawful process. You are solely responsible for complying with the laws that apply to you.

Run `trench legal` any time. First `trench up` requires `--accept-legal`.

---

## Features

| Capability | Status |
|------------|--------|
| Multi-hop chain + concurrent health probes | yes |
| Local SOCKS5 entry with nested proxy chaining | yes |
| Auto-detect Tor on **9050 / 9150**, bind hops | yes |
| Fail-closed refuse-direct + soft kill-switch | yes |
| Profiles: Ghost, Journalist, Whistleblower, Casual Shadow, Paranoid | yes |
| `trench check-ip` - IsTor + egress IP (via check.torproject.org) | yes |
| Session dossiers (JSON + HTML, local) | yes |
| Velvet Collar Command Nexus + Circuit Desk + loopback FastAPI | yes |
| `trench first-run`, `trench doctor`, pid-owned Engage/Disengage | yes |
| Split-tunnel, soft system proxy, DoH helper, IPv6 hints | yes (helpers; soft mode cloaks SOCKS apps only) |
| Managed Shadowsocks / Hysteria2 / WireGuard | yes if you install the client; chain via local SOCKS bridge |
| Tor PT bridges (obfs4 / snowflake / meek) | via Tor + `socks_bridge`, not a built-in PT stack |
| I2P | stub only - run i2pd yourself and point a SOCKS5 hop at it |
| Plugins + optional decoy HTTPS noise | yes (decoy uses existing connectivity-check URLs) |
| TTS (`trench speak`) | yes if an OS speech backend exists |
| Tauri desktop shell | scaffold only (not a shipped installer) |
| Browser companion | optional, separate trust domain; not Tor Browser |
| Optimizer + shipped templates + opt-in **local** telemetry | yes (telemetry is a local file; no upload) |
| Ghost Continuum `trench-cloak` | optional companion repo; not bundled here |
| SEO/AEO landing + FAQ schema | yes (marketing site) |
| Signed WFP callout / auto hard firewall | later |

---

## Quick Start

### Requirements

- Python **3.11+**
- Optional but recommended: [Tor](https://www.torproject.org/) or Tor Browser (`socks5://127.0.0.1:9050` or `:9150`)

### Install (recommended: pipx)

```bash
pipx install git+https://github.com/Pitchfork-and-Torch/trench-coat.git
trench banner
trench first-run --accept-legal
```

### Advanced install (editable clone)

```bash
git clone https://github.com/Pitchfork-and-Torch/trench-coat.git
cd trench-coat
python -m venv .venv

# Windows
.\.venv\Scripts\Activate.ps1

# Linux / macOS
source .venv/bin/activate

pip install -e .
# optional dev tools: pip install -e ".[dev]"
trench banner
trench first-run --accept-legal
```

### Engage with Tor

```bash
# Windows (Tor Browser installed)
.\scripts\start-tor.ps1

# Linux / macOS
./scripts/start-tor.sh   # or: sudo systemctl start tor

trench tor status
trench chain use casual-shadow
trench up --accept-legal --wait-tor 60
trench doctor
```

Point apps at:

```text
socks5://127.0.0.1:1080
```

Verify:

```bash
trench check-ip
# or
curl --socks5-hostname 127.0.0.1:1080 https://check.torproject.org/api/ip
```

Expected when healthy: `"IsTor": true` and an exit IP that is **not** your home address.

### Control Nexus (GUI)

```bash
trench gui
# Open http://127.0.0.1:8742 - Command Nexus 2.0 (status, hop map, profiles, dossiers)
```

---

## CLI

```text
trench --version
trench legal | banner | status | doctor [--json]
trench first-run --accept-legal
trench tor status | newnym
trench check-ip | doh | split | ipv6
trench route soft | revert | scripts
trench killswitch soft | hard | disarm | scripts
trench chain list | show | new | use
trench up --accept-legal [--auto-tor] [--wait-tor 60]
trench optimize | templates list | templates import <id>
trench telemetry status | enable | disable
trench plugins list | speak | speedtest | gui
```

Config (override with `TRENCH_COAT_CONFIG`):

- Windows: `%APPDATA%\trenchcoat\trench-coat\config.yaml` (platformdirs)
- Linux: `~/.config/trench-coat/config.yaml`
- macOS: `~/Library/Application Support/trench-coat/config.yaml`

---

## Architecture

```text
Apps  ->  Trench Coat SOCKS entry (127.0.0.1:1080)
              -> hop-1 -> hop-2 -> ... -> hop-N (often Tor)
                    -> open net
```

- **Core**: Python package `trenchcoat` under `src/`  
- **Engine**: concurrent hop probes, rotator, DNS guard, kill-switch, nested proxy server  
- **Tor-aware**: auto-bind local Tor SOCKS; `check-ip` via check.torproject.org  
- **GUI**: Velvet Collar Command Nexus + Circuit Desk + local FastAPI  
- Docs: [`docs/architecture/OVERVIEW.md`](docs/architecture/OVERVIEW.md) · [`docs/WHAT_THIS_DOES.md`](docs/WHAT_THIS_DOES.md)

---

## Profiles

| Profile | Posture |
|---------|---------|
| **Casual Shadow** | Tor-only - default, best first run |
| **Ghost** | VPN then Tor |
| **Journalist** | Self-hosted then VPN then Tor, decoy traffic |
| **Whistleblower** | 4+ hops, aggressive rotation |
| **Paranoid** | Full stack placeholders + Tor - expect latency |

---

## Security

- Fail-closed when no live hops (refuse clearnet via cloak entry)  
- Control API loopback by default  
- Soft kill-switch always; hard OS rules opt-in with undo-first (no accidental lockout)  
- See [`docs/security/HARDENING.md`](docs/security/HARDENING.md), [`docs/dossiers/THREAT_MODEL.md`](docs/dossiers/THREAT_MODEL.md), and [`docs/security/AUDIT_CHECKLIST.md`](docs/security/AUDIT_CHECKLIST.md)

Report vulnerabilities privately - [SECURITY.md](SECURITY.md).

---

## Development Roadmap

| Phase | Codename | Focus |
|-------|----------|--------|
| **0** | Neon Thread | MVP CLI + chain + GUI |
| **1** | Wet Pavement | Tor UX, identity, concurrent probes - done |
| **1.5** | Ghost Plane | Continuum plane, SEO/AEO - done |
| **2** | Circuit City | Split-tunnel, soft route, DoH, IPv6 - done |
| **3** | Obsidian Collar | Managed hops, bridges, decoy, plugins - done |
| **4** | Jazz for Ghosts | TTS, Tauri, map, companion extension - done |
| **5** | Syndicate | Optimizer, templates, telemetry, audit prep - done |
| **7** | Neon Collar | Fail-closed hardening, first-run, Nexus 2.0 - **v1.0.0** |
| **7.1** | Velvet Collar | Brand + landing + residual KS/doctor polish - **v1.1.0** |
| **7.2** | Circuit Desk | Nexus hop workshop + pid-owned Disengage - **v1.2.0** |
| **7.2.1** | Circuit Desk | Honesty: versions + public copy match shipped code - **v1.2.1** |
| **7.3** | Hop Receipt | `trench receipt --json` (no secrets) - **v1.3.0** |
| **7.3.1** | Status Honesty | Pid fingerprint Disengage + hop probe CONNECT-refused is DEGRADED - **v1.3.1** |
| **7.3.2** | Companion status | Extension popup matches `/api/status`. Pending, stale, and down hops are not Cloaked - **v1.3.2** |
| **7.3.3** | Card refresh | Public stamps and the how-the-cloak infographic print 1.3.3 - **v1.3.3** |
| **7.3.4** | Card honesty | Social card and landing diagram match the package version - **v1.3.4** |

Full plan: [`docs/DEVELOPMENT_PLAN.md`](docs/DEVELOPMENT_PLAN.md) · residual: [`docs/ROADMAP_RESIDUAL.md`](docs/ROADMAP_RESIDUAL.md)

---

## Project Layout

```text
trench-coat/
  src/trenchcoat/     # CLI + engine + hops + API
  gui/web/            # Command Nexus
  landing/            # trenchcoat.jonbailey.xyz
  docs/               # Architecture, threat model, security
  assets/             # Logos, marketing, OG card
  configs/            # Example YAML + templates
  scripts/            # install, start-tor, deploy-landing
  tests/
```

---

## Related tools (Pitchfork-and-Torch)

Trench Coat is **egress privacy** (Tor / multi-hop). Pair with host network tuning and defense when you need the full stack:

| Project | Role |
|---------|------|
| [NetForge](https://github.com/Pitchfork-and-Torch/netforge) ([site](https://netforge.jonbailey.xyz/)) | Local DNS/TCP/metric hardening - not a proxy chain |
| [ghost-continuum](https://github.com/Pitchfork-and-Torch/ghost-continuum) | Defense / deception plane with optional Trench Coat integration |
| [Fl1pp3r69](https://github.com/Pitchfork-and-Torch/Fl1pp3r69) | Authorized RF/NFC field ops (separate domain) |

See also NetForge [SUITE.md](https://github.com/Pitchfork-and-Torch/netforge/blob/main/SUITE.md). The old `netforge-windows` / `linux` / `macos` repos are archived stubs.

---

## FAQ

### Is Trench Coat a VPN?

No. It is a **legal-first, Tor-aware multi-hop privacy cloak**. You can include a VPN's **local SOCKS port** as a hop. Trench Coat does not replace that vendor client.

### What is Trench Coat **not**?

Not a commercial VPN app. Not Tor Browser (no browser isolation). Not an I2P client. Not a signed Windows kernel firewall. Not a guarantee of anonymity. Soft mode only cloaks apps you point at `socks5://127.0.0.1:1080`.

### Does it phone home?

The CLI does not upload telemetry. Optional `trench telemetry enable` writes aggregate latency/health counters to a **local** file (no IPs, hosts, or destinations; no network upload). Control API defaults to loopback. The public landing may load a separate site hit-counter; that is not the product. See [SECURITY.md](SECURITY.md).

### Can I use it with NetForge?

Yes. NetForge hardens the **host** network stack; Trench Coat handles **egress** privacy. They're complementary - see the related tools table above.

### What license is this under?

**AGPL-3.0-or-later** - see [LICENSE](LICENSE).

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Ground rules: legal-first, honest opsec, reliability over chrome.

## Support the work

Trench Coat is **free and open source**. Bug reports and feature requests are welcome via [GitHub Issues](https://github.com/Pitchfork-and-Torch/trench-coat/issues).

## License

**AGPL-3.0-or-later** - see [LICENSE](LICENSE).

---

<p align="center">
  <img src="assets/marketing/trench-coat-hero-upscaled.png" alt="Trench Coat hero" width="720"/>
</p>

```
THE SHADOWS ARE YOUR ALLY
```

