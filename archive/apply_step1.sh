#!/system/bin/sh
stop loc_launcher
stop xtra-daemon
stop gnss_service
killall -9 xtra-daemon loc_launcher slim_daemon engine-service 2>/dev/null
sleep 1

umount /vendor/etc/izat.conf 2>/dev/null
chown root:root /data/local/tmp/izat_fixed.conf
chmod 0644 /data/local/tmp/izat_fixed.conf
chcon u:object_r:vendor_configs_file:s0 /data/local/tmp/izat_fixed.conf
mount -o bind /data/local/tmp/izat_fixed.conf /vendor/etc/izat.conf

if [ ! -f /data/vendor/location/xtra/xtra.sqlite.bak ]; then
    cp -p /data/vendor/location/xtra/xtra.sqlite /data/vendor/location/xtra/xtra.sqlite.bak
fi
cp /data/local/tmp/xtra_fixed.sqlite /data/vendor/location/xtra/xtra.sqlite
chown gps:inet /data/vendor/location/xtra/xtra.sqlite
chmod 0600 /data/vendor/location/xtra/xtra.sqlite
chcon u:object_r:vendor_location_data_file:s0 /data/vendor/location/xtra/xtra.sqlite

logcat -c
start xtra-daemon
start loc_launcher
start gnss_service
sleep 5
ps -efZ | grep -E "xtra-daemon|loc_launcher|gnss-aidl"
