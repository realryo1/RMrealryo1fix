# RedMagic 11 Pro (NX809J) EvolutionX 修正

[English (README_en.md)](./README_en.md)

RedMagic 11 Pro（`NX809J`）で EvolutionX A17 を使うときの不具合の調査と修正の記録です。

## 現状（2026-12-14、EvolutionX 2026-12-08 ビルド）

このリポジトリで直した GPS、音声の低遅延出力（`raw_out`）、ワイヤレス逆充電は、**2026-12-08 ビルドの ROM に取り込まれました**。12/08 以降のビルドでは、モジュール `gps_incamera_audio_reversecharge_fix` は不要です。入っていれば外してください。音声の設定ファイルを古い内容で上書きしてしまいます。

| 項目 | 状態 |
|---|---|
| GPS が測位しない（`xtra-daemon` の二重起動） | ROM で修正済み |
| 音ゲーの音の遅れ（`raw_out` が無い） | スピーカー、有線、USB は ROM で修正済み。HDMI 出力はモジュールで修正 |
| ワイヤレス逆充電が使えない | ROM で修正済み（PowerShare タイル）。ただしクイック設定タイルに問題あり（このリポジトリの対応範囲外） |
| インカメラ写真の緑被り | ROM には入っていない。モジュールで修正 |

## モジュール

[Releases](https://github.com/realryo1/RMrealryo1fix/releases) から `RM_EvoX_realryo1Module_YYMMDD.zip` の最新版を取ってください。ファイル名の数字は版（年月日）です。

| 項目 | 内容 |
|---|---|
| 端末 | RedMagic 11 Pro（`NX809J`） |
| ROM | EvolutionX A17 / 2026-12-08 ビルド + NOBBG カーネル（baseband_guard を外したもの）で動作確認 |
| root | KernelSU（確認済み）。Magisk / APatch は未確認 |

入れ方:

1. `hdmi_raw_out_fix`、`gps_incamera_audio_reversecharge_fix`（v4.0 以前）が入っていれば、先に外して再起動する。同じファイルを差し替えるので、一緒には使えない。
2. KernelSU で ZIP を入れ、再起動する。

モジュールがすること:

- **HDMI 出力の低遅延化:** `/vendor/etc/audio/sku_canoe/audio_module_config_primary.xml` の `hdmi_out` のルートに `raw_out`（FAST|RAW）を足す。起動のたびに ROM の XML から作り直し、ROM に `raw_out` の mixPort が無いとき、`hdmi_out` に既に入っているときは何もしない。HDMI での遅延はまだ測っていない。計測スクリプトは [`scripts/audio/`](./scripts/audio/) にある。
- **インカメラ写真の緑被り:** `/vendor/lib64/com.qti.feature2.gs.sm8850.so` の `GetNZSLSnapshotFlag` を 1 バイト直し、bind mount する。サイズ 1545632 かつ命令 `eb 03 17 2a` の so だけに当て、違うビルドは素通りする。写真は 2304×1728 で現像してから 4608×3456 に拡大するので、細かい模様はフル読み出しより柔らかくなる。パッチは全カメラ共通のグラフ選択なので、同じフラグを使うアウトカメラの高解像度モードも 4MP 側に落ちうる（未確認）。原因と調査は [`docs/frontcam_handoff.md`](./docs/frontcam_handoff.md)。

ログは `/data/local/tmp/rm_evox_realryo1.log` に出る。

### ビルド

`module/` を変えて master に push すると、GitHub Actions が ZIP を作って成果物に置きます。公開するときは `module/module.prop` の `version` と `versionCode` を YYMMDD にそろえ、`docs/release/YYMMDD.md` にリリースノートを書いて、同じ名前のタグ（例 `261214`）を push します。Actions がタグと版の一致を確かめ、Release を作ります。手元では `python scripts/build_module.py` で `dist/` に同じ ZIP ができます。

## 中身

- `module/` … モジュール本体
- `docs/` … 現在の記録。`docs/release/` はリリースノート
- `scripts/` … ZIP のビルド（`build_module.py`）、`super.img` の差分、カメラと音声の計測スクリプト。ROM イメージはリポジトリに含まれない
- `archive/` … 解決済みの記録。v4.0 モジュールのソースと ZIP、当時の README、GPS・カメラ・逆充電・音声の作業ログ、GPS 調査で取り出した設定ファイル。目次は [`archive/README.md`](./archive/README.md)

## ライセンス

スクリプトと文書は [MIT License](./LICENSE) です。`archive/module/izat.conf`、`archive/module/audio_module_config_primary.xml`、`archive/docs/audio/experiments/`、`archive/device_etc/`、`archive/stock_extracted/` の設定ファイルは、EvolutionX / Qualcomm / Nubia 由来のものか、それを改変したものです。
