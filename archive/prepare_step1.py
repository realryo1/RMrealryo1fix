import shutil
import sqlite3

data = open('device_etc/izat.conf', 'rb').read()
target = b'PROCESS_NAME=xtra-daemon\nPROCESS_ARGUMENT=\nPROCESS_STATE=ENABLED'
replacement = b'PROCESS_NAME=xtra-daemon\nPROCESS_ARGUMENT=\nPROCESS_STATE=DISABLED'
assert target in data, 'Target not found in izat.conf'
fixed_data = data.replace(target, replacement, 1)
open('device_etc/izat_fixed.conf', 'wb').write(fixed_data)
print('izat_fixed.conf written, bytes:', len(fixed_data))

shutil.copyfile('device_etc/xtra.sqlite', 'device_etc/xtra_fixed.sqlite')
conn = sqlite3.connect('device_etc/xtra_fixed.sqlite')
c = conn.cursor()
tables = [r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
print('Tables:', tables)
for t in tables:
    cols = [r[1] for r in c.execute(f"PRAGMA table_info({t})").fetchall()]
    print(t, cols)
    c.execute(
        f"UPDATE {t} SET {cols[1]}=? WHERE {cols[0]} LIKE '%retry%' OR {cols[0]} LIKE '%_num' OR {cols[0]} LIKE '%_time' OR {cols[0]} IN ('xtradownloadtime', 'xtraintdownloadtime')",
        (b'0',)
    )
    conn.commit()
    for row in c.execute(f'SELECT * FROM {t}').fetchall():
        print(row)
conn.close()

sh_script = """#!/system/bin/sh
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
"""
open('apply_step1.sh', 'wb').write(sh_script.encode('utf-8'))
print('apply_step1.sh written')

