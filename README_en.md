# RedMagic 11 Pro (NX809J) EvolutionX fixes

[日本語 (README.md)](./README.md)

Notes and fixes for running EvolutionX A17 on the RedMagic 11 Pro (`NX809J`).

## Status (2026-12-14, EvolutionX build 2026-12-08)

The GPS, low-latency audio output (`raw_out`) and reverse wireless charging fixes from this repository **are now part of the ROM, starting with the 2026-12-08 build**. On 12/08 and later, the `gps_incamera_audio_reversecharge_fix` module is not needed. Remove it if it is installed: it would overwrite the ROM's audio config with an older copy.

| Issue | Status |
|---|---|
| GPS never gets a fix (duplicate `xtra-daemon`) | Fixed in the ROM |
| Rhythm-game audio lag (no `raw_out`) | Fixed in the ROM for speaker, wired and USB. **Not for HDMI output** |
| Reverse wireless charging unavailable | Fixed in the ROM (PowerShare tile). The quick-settings tile has issues (out of scope for this repository) |
| Front-camera photos tinted green | **Open.** Not in the ROM |

## Open issues

- **Front-camera green tint:** `com.qti.feature2.gs.sm8850.so` in the 12/08 build is identical to the 10/10 build and unpatched. The v4.0 module's patch ([`archive/module/apply.sh`](./archive/module/apply.sh)) still applies. Cause and fix: [`docs/frontcam_handoff.md`](./docs/frontcam_handoff.md).
- **HDMI output latency:** in the 12/08 ROM the `hdmi_out` route still has no `raw_out`. A separate module, `hdmi_raw_out_fix` v1.0, adds it: on every boot it reads the ROM's XML and, only if `hdmi_out` lacks `raw_out`, adds it and bind-mounts the result. It does nothing once the ROM has it. Latency over HDMI has not been measured yet. Measurement scripts are in [`scripts/audio/`](./scripts/audio/).

## Contents

- `docs/` … current notes
- `scripts/` … `super.img` diffing, camera and audio measurement. ROM images are not included
- `archive/` … resolved work: the v4.0 module source and ZIP, the READMEs from that time, the GPS / camera / reverse-charging / audio logs, and the config files extracted during the GPS investigation. Index: [`archive/README.md`](./archive/README.md)

## License

Scripts and documents are under the [MIT License](./LICENSE). The config files in `archive/module/izat.conf`, `archive/module/audio_module_config_primary.xml`, `archive/docs/audio/experiments/`, `archive/device_etc/` and `archive/stock_extracted/` come from EvolutionX / Qualcomm / Nubia, as is or modified.
