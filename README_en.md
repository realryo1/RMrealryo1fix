# RedMagic 11 Pro (NX809J) EvolutionX fixes

[日本語 (README.md)](./README.md)

Notes and fixes for running EvolutionX A17 on the RedMagic 11 Pro (`NX809J`).

## Status (2026-12-14, EvolutionX build 2026-12-08)

The GPS, low-latency audio output (`raw_out`) and reverse wireless charging fixes from this repository **are now part of the ROM, starting with the 2026-12-08 build**. On 12/08 and later, the `gps_incamera_audio_reversecharge_fix` module is not needed. Remove it if it is installed: it would overwrite the ROM's audio config with an older copy.

| Issue | Status |
|---|---|
| GPS never gets a fix (duplicate `xtra-daemon`) | Fixed in the ROM |
| Rhythm-game audio lag (no `raw_out`) | Fixed in the ROM. The HDMI route has it too (not measured yet) |
| Reverse wireless charging unavailable | Fixed in the ROM (PowerShare tile) |
| Front-camera photos tinted green | **Open.** Not in the ROM |
| WebView renders blank (kernel baseband_guard) | Worked around with a NOBBG kernel. Comes back after a ROM update |
| Chrome stuck on a grey loading screen | Fixed by setting `umount_modules=false` in Chrome's KernelSU profile |
| KernelSU manager reports "outdated" | Fixed by switching to the CI build (uapi 6) |

What happened during the update to the 12/08 build is written up (in Japanese) in [`docs/rom_20261208.md`](./docs/rom_20261208.md).

## Open issues

- **Front-camera green tint:** `com.qti.feature2.gs.sm8850.so` in the 12/08 build is identical to the 10/10 build and unpatched. The v4.0 module's patch ([`archive/module/apply.sh`](./archive/module/apply.sh)) still applies. Cause and fix: [`docs/frontcam_handoff.md`](./docs/frontcam_handoff.md).
- **WebView (baseband_guard):** the next ROM update rewrites `boot_a`, and WebView goes blank again. Until the kernel ships with `bbg:false`, check after every update.
- **HDMI output latency:** the 12/08 build adds `raw_out` to the `hdmi_out` route. Latency over HDMI has not been measured yet. Measurement scripts are in [`scripts/audio/`](./scripts/audio/).

## Contents

- `docs/` … current notes: the 12/08 update and the front camera
- `scripts/` … `super.img` diffing, camera and audio measurement. ROM images are not included
- `archive/` … resolved work: the v4.0 module source and ZIP, the READMEs from that time, the GPS / camera / reverse-charging / audio logs, and the config files extracted during the GPS investigation. Index: [`archive/README.md`](./archive/README.md)

## License

Scripts and documents are under the [MIT License](./LICENSE). The config files in `archive/module/izat.conf`, `archive/module/audio_module_config_primary.xml`, `archive/docs/audio/experiments/`, `archive/device_etc/` and `archive/stock_extracted/` come from EvolutionX / Qualcomm / Nubia, as is or modified.
