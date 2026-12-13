#!/system/bin/sh
# 音声 HAL とカメラ HAL はこの後に起動して設定・ライブラリを読むので、ここで差し替える。
MODDIR=${0%/*}
LOG=/data/local/tmp/rm_evox_realryo1.log
echo "post-fs-data start $(date)" > "$LOG"
sh "$MODDIR/audio.sh"
sh "$MODDIR/frontcam.sh"
echo "post-fs-data done $(date)" >> "$LOG"
