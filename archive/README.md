# archive: 解決済みの記録

EvolutionX 2026-12-08 ビルドで ROM に取り込まれ、解決した件の記録です。当時の状態のまま置いています。現在の状況はトップの [`README.md`](../README.md) を見てください。

**注意:** 文書中の `module/`、`docs/sagyou.md` などのパスは、移動前のリポジトリのルートからの相対パスです。今はそれぞれ `archive/` の下にあります。`prsk/` と `logs/` は個人データなので、リポジトリには含まれていません。

## v4.0 モジュール（2026-10-10 ビルド用）

- [`README_v4.0.md`](./README_v4.0.md) / [`README_v4.0_en.md`](./README_v4.0_en.md) … 配布していたときの README。GPS、インカメラ、音声、逆充電の説明
- [`gps_incamera_audio_reversecharge_fix_v4.0.zip`](./gps_incamera_audio_reversecharge_fix_v4.0.zip) … 配布していた ZIP。**12/08 以降のビルドには入れないこと**
- [`module/`](./module/) … ZIP の中身
- [`build_ksu_module.py`](./build_ksu_module.py) … `module/` から ZIP を作る

インカメラのパッチ（`module/apply.sh`）は、12/08 ビルドでもまだ必要です（[`../docs/rom_20261208.md`](../docs/rom_20261208.md) の 5）。

## 作業ログ

- [`docs/sagyou.md`](./docs/sagyou.md) … GPS、インカメラ、クイック設定タイル、逆充電、通知（マイルストーン 1〜19）
- [`docs/audio/progress.md`](./docs/audio/progress.md) … 音ゲーの遅延の計測と `raw_out` の追加
- [`docs/audio/experiments/`](./docs/audio/experiments/) … 音声で試して捨てた設定

## GPS 調査で取り出したもの（2026-10-16）

- `device_etc/` … 実機の `/vendor/etc` などから取った設定と init の rc ファイル。`xtra.sqlite` などの端末の状態 DB はコミットしていない
- `stock_extracted/` … ストック ROM と EvolutionX の `super.img` の差分、ファイル一覧
- `extract_and_diff.py`、`check_fs.py`、`prepare_step1.py`、`apply_step1.sh`、`install_ksu_module.sh` … そのとき使った一時スクリプト
