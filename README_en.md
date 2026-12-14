# RedMagic 11 Pro (NX809J) EvolutionX fixes

[日本語 (README.md)](./README.md)

Notes and fixes for running EvolutionX A17 on the RedMagic 11 Pro (`NX809J`).

## Status (2026-12-14, EvolutionX build 2026-12-08)

The GPS, low-latency audio output (`raw_out`) and reverse wireless charging fixes from this repository **are now part of the ROM, starting with the 2026-12-08 build**. On 12/08 and later, the `gps_incamera_audio_reversecharge_fix` module is not needed. Remove it if it is installed: it would overwrite the ROM's audio config with an older copy.

| Issue | Status |
|---|---|
| GPS never gets a fix (duplicate `xtra-daemon`) | Fixed in the ROM |
| Rhythm-game audio lag (no `raw_out`) | Fixed in the ROM for speaker, wired and USB. HDMI output is fixed by the module |
| Reverse wireless charging unavailable | Fixed in the ROM (PowerShare tile). The quick-settings tile has issues (out of scope for this repository) |
| Front-camera photos tinted green | Not in the ROM. Fixed by the module |

## Module

Get the latest `RM_EvoX_realryo1Module_YYMMDD.zip` from [Releases](https://github.com/realryo1/RMrealryo1fix/releases). The number is the version (year, month, day).

| | |
|---|---|
| Device | RedMagic 11 Pro (`NX809J`) |
| ROM | EvolutionX A17, tested on the 2026-12-08 build with a NOBBG kernel (baseband_guard removed) |
| Root | KernelSU (tested). Magisk / APatch untested |

Install:

1. If `hdmi_raw_out_fix` or `gps_incamera_audio_reversecharge_fix` (v4.0 or older) is installed, remove it and reboot first. They replace the same files, so they cannot be used together.
2. Install the ZIP in KernelSU and reboot.

What it does:

- **Low-latency HDMI output:** adds `raw_out` (FAST|RAW) to the `hdmi_out` route in `/vendor/etc/audio/sku_canoe/audio_module_config_primary.xml`. It rebuilds the file from the ROM's XML at every boot, and does nothing if the ROM has no `raw_out` mixPort or `hdmi_out` already has it. HDMI latency has not been measured yet. Measurement scripts are in [`scripts/audio/`](./scripts/audio/).
- **Front-camera green tint:** patches one byte of `GetNZSLSnapshotFlag` in `/vendor/lib64/com.qti.feature2.gs.sm8850.so` and bind-mounts it. It applies only to the library that is 1545632 bytes with the instruction `eb 03 17 2a`, and skips any other build. Photos are processed at 2304×1728 and upscaled to 4608×3456, so fine detail is softer than a full readout. The patch is in graph selection shared by all cameras, so a rear-camera high-resolution mode that uses the same flag may also drop to 4MP (untested). Cause and investigation (Japanese): [`docs/frontcam_handoff.md`](./docs/frontcam_handoff.md).

Log: `/data/local/tmp/rm_evox_realryo1.log`.

### Build

Pushing a change under `module/` to master makes GitHub Actions build the ZIP as an artifact. To publish, set `version` and `versionCode` in `module/module.prop` to YYMMDD, write release notes in `docs/release/YYMMDD.md`, and push a tag with the same name (e.g. `261214`). Actions checks that the tag matches the version and creates the Release. Locally, `python scripts/build_module.py` writes the same ZIP to `dist/`.

## Contents

- `module/` … the module
- `docs/` … current notes. `docs/release/` holds release notes
- `scripts/` … ZIP build (`build_module.py`), `super.img` diffing, camera and audio measurement. ROM images are not included
- `archive/` … resolved work: the v4.0 module source and ZIP, the READMEs from that time, the GPS / camera / reverse-charging / audio logs, and the config files extracted during the GPS investigation. Index: [`archive/README.md`](./archive/README.md)

## License

Scripts and documents are under the [MIT License](./LICENSE). The config files in `archive/module/izat.conf`, `archive/module/audio_module_config_primary.xml`, `archive/docs/audio/experiments/`, `archive/device_etc/` and `archive/stock_extracted/` come from EvolutionX / Qualcomm / Nubia, as is or modified.
