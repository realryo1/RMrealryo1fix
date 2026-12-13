#!/system/bin/sh
MOD=/data/adb/modules/rm11pro_gps_fix
mkdir -p "$MOD"
cp -f /data/local/tmp/ksu_gps_fix/* "$MOD/"
chown -R root:root "$MOD"
chmod 0755 "$MOD"
chmod 0644 "$MOD/module.prop" "$MOD/sepolicy.rule" "$MOD/izat.conf"
chmod 0755 "$MOD/post-fs-data.sh" "$MOD/service.sh" "$MOD/uninstall.sh"
chcon u:object_r:vendor_configs_file:s0 "$MOD/izat.conf"

if [ -x /data/adb/ksud ]; then
    /data/adb/ksud sepolicy apply "$MOD/sepolicy.rule" 2>/dev/null
fi

sh "$MOD/post-fs-data.sh"
ls -laZ "$MOD"
