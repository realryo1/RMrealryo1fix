#!/system/bin/sh
# HDMI 出力のルートに raw_out（FAST|RAW、超低遅延の出力）を足す。
# 起動のたびに ROM の XML から作り直すので、ROM 更新後も、その版に合わせて当たる。
# ROM 側に raw_out の mixPort が無い、または hdmi_out に既に入っているときは何もしない。
MODDIR=${0%/*}
LOG=/data/local/tmp/rm_evox_realryo1.log
CFG=/vendor/etc/audio/sku_canoe/audio_module_config_primary.xml
OUT="$MODDIR/audio_module_config_primary.xml"

log() { echo "$(date) audio: $*" >> "$LOG"; }

if [ ! -f "$CFG" ]; then
    log "skip: $CFG not found"
    exit 0
fi

# 前回のマウントを外し、ROM の素の XML を読む
umount "$CFG" 2>/dev/null

if ! grep -q '<mixPort name="raw_out"' "$CFG"; then
    log "skip: ROM has no raw_out mixPort"
    rm -f "$OUT"
    exit 0
fi
if grep '<route type="mix" sink="hdmi_out"' "$CFG" | grep -q 'raw_out'; then
    log "skip: hdmi_out already has raw_out"
    rm -f "$OUT"
    exit 0
fi

sed '/<route type="mix" sink="hdmi_out"/s/sources="/sources="raw_out,/' "$CFG" > "$OUT"
if ! grep '<route type="mix" sink="hdmi_out"' "$OUT" | grep -q 'raw_out'; then
    log "failed: could not add raw_out to hdmi_out"
    rm -f "$OUT"
    exit 1
fi

chown root:root "$OUT"
chmod 0644 "$OUT"
chcon u:object_r:vendor_configs_file:s0 "$OUT" >>"$LOG" 2>&1
if mount -o bind "$OUT" "$CFG" >>"$LOG" 2>&1; then
    log "bind ok (hdmi_out + raw_out)"
else
    log "bind failed"
    exit 1
fi
