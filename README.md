# RedMagic 11 Pro (NX809J) EvolutionX 修正

[English (README_en.md)](./README_en.md)

RedMagic 11 Pro（`NX809J`）で EvolutionX A17 を使うときの不具合の調査と修正の記録です。

## 現状（2026-12-14、EvolutionX 2026-12-08 ビルド）

このリポジトリで直した GPS、音声の低遅延出力（`raw_out`）、ワイヤレス逆充電は、**2026-12-08 ビルドの ROM に取り込まれました**。12/08 以降のビルドでは、モジュール `gps_incamera_audio_reversecharge_fix` は不要です。入っていれば外してください。音声の設定ファイルを古い内容で上書きしてしまいます。

| 項目 | 状態 |
|---|---|
| GPS が測位しない（`xtra-daemon` の二重起動） | ROM で修正済み |
| 音ゲーの音の遅れ（`raw_out` が無い） | スピーカー、有線、USB は ROM で修正済み。**HDMI 出力は ROM に入っていない** |
| ワイヤレス逆充電が使えない | ROM で修正済み（PowerShare タイル）。ただしクイック設定タイルに問題あり（このリポジトリの対応範囲外） |
| インカメラ写真の緑被り | **未解決。** ROM には入っていない |

## 未解決のこと

- **インカメラ写真の緑被り:** 12/08 ビルドの `com.qti.feature2.gs.sm8850.so` は 10/10 ビルドと同じで、未パッチです。v4.0 モジュールのパッチ（[`archive/module/apply.sh`](./archive/module/apply.sh)）はそのまま当たります。原因と修正は [`docs/frontcam_handoff.md`](./docs/frontcam_handoff.md) にあります。
- **HDMI 出力の遅延:** 12/08 ビルドの ROM では、`hdmi_out` のルートに `raw_out` がありません。別のモジュール `hdmi_raw_out_fix` v1.0 で足しています。このモジュールは起動のたびに ROM の XML を読み、`hdmi_out` に `raw_out` が無いときだけ足して bind mount します。ROM 側で入れば、何もしません。HDMI での遅延はまだ測っていません。計測スクリプトは [`scripts/audio/`](./scripts/audio/) にあります。

## 中身

- `docs/` … 現在の記録
- `scripts/` … `super.img` の差分、カメラと音声の計測スクリプト。ROM イメージはリポジトリに含まれない
- `archive/` … 解決済みの記録。v4.0 モジュールのソースと ZIP、当時の README、GPS・カメラ・逆充電・音声の作業ログ、GPS 調査で取り出した設定ファイル。目次は [`archive/README.md`](./archive/README.md)

## ライセンス

スクリプトと文書は [MIT License](./LICENSE) です。`archive/module/izat.conf`、`archive/module/audio_module_config_primary.xml`、`archive/docs/audio/experiments/`、`archive/device_etc/`、`archive/stock_extracted/` の設定ファイルは、EvolutionX / Qualcomm / Nubia 由来のものか、それを改変したものです。
