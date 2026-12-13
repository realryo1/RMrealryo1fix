#!/system/bin/sh
# post-fs-data で当たらなかったときのやり直し。当たっていれば何もしない。
MODDIR=${0%/*}
echo "service.sh start $(date)" >> /data/local/tmp/rm_evox_realryo1.log
sh "$MODDIR/frontcam.sh"
