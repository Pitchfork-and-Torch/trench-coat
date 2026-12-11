# Residual roadmap - Iron Collar and packaging

*What is still open. Cloak behavior last changed in Companion status **v1.3.2**. Public release **v1.3.4** only refreshes cards and copy.*

## Done in 1.0 (do not re-list as gaps)

- Fail-closed refuse-direct at SOCKS entry  
- No silent first-hop fallback (`allow_partial_chain` default false)  
- Doctor self-test + first-run wizard  
- Command Nexus 2.0 (status, map, profiles, dossiers)  
- Plain-language threat / how-it-works docs  
- Hardening + audit readiness updated  

## Done in 1.1 Velvet Collar

- Brand overhaul + landing rebuild + Command Nexus theme tokens (`docs/BRAND.md`)  
- Velvet marketing assets: Nexus shot recolor, how-the-cloak infographic, OG card  
- Hard KS residual rule detection in doctor (`hard_ks_residual`)  
- Windows Tor egress allow-list guidance + detected `tor.exe` program-allow on hard apply  
- pipx elevated as primary recommended install path in landing/README  

## Residual Phase 6 - Iron Collar

| Item | Priority | Notes |
|------|----------|-------|
| Windows hard KS + Tor egress | **Improved in 1.1** | Auto-detect common Tor paths; still verify non-standard installs manually |
| Hard KS residual rule detection in doctor | **Done in 1.1** | `hard_ks_residual` + disarm remediation |
| Signed WFP / kernel divert | P3 / external | Requires EV signing pipeline; see `packaging/windows-wfp-notes.md` |
| Third-party audit firm engagement | P2 | Materials ready; firm TBD |
| Auto hard KS on hop death | **Won't do by default** | Lockout risk; only via future explicit user policy if ever |

## Packaging / first-run (post-1.1 polish)

| Item | Priority | Notes |
|------|----------|-------|
| pipx one-liner as primary docs path | P1 | Keep git+venv as advanced |
| PyInstaller onedir + checksums | P2 | Expand `packaging/trenchcoat.spec` |
| Signed Windows/macOS installers | P3 | Only when signing pipeline exists |
| Tauri desktop shell | P3 | Scaffold only today |

## Command Nexus / ecosystem

| Item | Priority | Notes |
|------|----------|-------|
| Richer chain builder UI | **Done in 1.2 Circuit Desk** | Templates + reorder + enable/drop |
| Pid-owned Engage / Disengage | **Done in 1.2; fingerprint in 1.3.1** | Stop file + create_time fingerprint; Windows CTRL_BREAK only for breakaway children; Nexus waits for live cloak or honest pending/fail. Do not kill reused PIDs. |
| In-process cloak up without dual engines | P3 / hold | Dual-engine footgun; 1.2 uses pid lock instead |
| Browser extension badge from identity API | P2 | Popup status matches `/api/status` in 1.3.2. Toolbar badge stays unset. Keep a separate trust domain. |
| Deeper Ghost Continuum plane | P3 | Continuum repo owns plane UX |

## Done in 1.3.2 Companion status

- Optional extension popup does not say Cloaked for pending, stale, fail-closed, dead, or degraded status
- Proxy button stays off until a cloak or a degraded listener is up, then uses that listen port on loopback
- Public version stamps set to 1.3.2

## Done in 1.3.1 Status Honesty

- Pid create_time fingerprint on Disengage; reused PIDs are not killed
- SOCKS5/HTTP CONNECT-refused probes report DEGRADED, not HEALTHY
- `/api/status` does not claim CLOAKED from a listening port or a stale bus
- Public version stamps (package, CLI `--version`, Nexus, landing/AEO) set to 1.3.1

## Done in 1.2.1 honesty

- Public version stamps (package, CLI `--version`, Nexus, landing/AEO) set to 1.2.1
- README/AEO state what the cloak is and is **not**; I2P stub vs managed SS/Hy2/WG described honestly
- Telemetry described as local-file only; SECURITY.md supports 1.2.x

## Documentation hygiene

| Item | Priority | Notes |
|------|----------|-------|
| Keep HARDENING / THREAT_MODEL / audit checklist in sync with code | Standing | Every isolation change |
| Release notes: capability **and** responsibility | Standing | Template in CHANGELOG |

## Success criteria mapping

| Criterion | 1.0 status |
|-----------|------------|
| New user guided flow → verify Tor | **Met** (first-run, doctor, check-ip) |
| Nexus feels professional | **Met** (MVP 2.0; polish ongoing) |
| Fail-closed clearly communicated | **Met** (docs + GUI HOLD + status fields) |
| Landing/docs build trust | **Met** (what/how/threat) |
| Legal-first AGPL | **Met** |
| Non-dev packaging | **Partial** (install scripts; pipx/sign later) |
| Iron Collar residual scoped | **Met** (this doc) |
