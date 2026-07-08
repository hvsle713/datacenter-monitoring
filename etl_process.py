import pandas as pd
from sqlalchemy import create_engine
import os

# MySQL холболтын тохиргоо (Өмнө нь тохируулсан нууц үг)
USERNAME = 'root'
PASSWORD = 'Password123!' 
HOST = 'localhost'
PORT = '3306'
DATABASE = 'datacenter_db'

db_url = f'mysql+pymysql://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}'
engine = create_engine(db_url)

print("1. MySQL холболт амжилттай. Датаг боловсруулж байна...")

# 2. host_detail.dat оруулж байна
if os.path.exists('host_detail.dat'):
    df_host = pd.read_csv('host_detail.dat', sep='\t')
    df_host.to_sql('dim_host', engine, if_exists='replace', index=False)
    print("-> Server-үүдийн мэдээллийг (dim_host) орууллаа.")
else:
    print("Анхаар: host_detail.dat файл олдсонгүй!")

# 3. mod_detail.dat оруулж байна
if os.path.exists('mod_detail.dat'):
    df_mod = pd.read_csv('mod_detail.dat', sep='\t')
    df_mod.to_sql('dim_metric', engine, if_exists='replace', index=False)
    print("-> Үзүүлэлтүүдийн тайлбарыг (dim_metric) орууллаа.")

# 4. pref_tsar.dat оруулж байна (Миллисекунд цагийг хөрвүүлнэ)
if os.path.exists('pref_tsar.dat'):
    df_pref = pd.read_csv('pref_tsar.dat', sep='\t')
    # Хэрэв дата хэт том бол ачаалах хугацааг харах үүднээс хэмжээг хэвлэе
    print(f"   pref_tsar.dat уншиж байна ({len(df_pref)} мөр)...")
    df_pref['ts'] = pd.to_datetime(df_pref['ts'], unit='ms')
    df_pref.to_sql('fact_perf', engine, if_exists='replace', index=False)
    print("-> Серверийн ажиллагааны түүхийг (fact_perf) орууллаа.")

# 5. disk_tsar.dat оруулж байна
if os.path.exists('disk_tsar.dat'):
    df_disk = pd.read_csv('disk_tsar.dat', sep='\t')
    print(f"   disk_tsar.dat уншиж байна ({len(df_disk)} мөр)...")
    df_disk['ts'] = pd.to_datetime(df_disk['ts'], unit='ms')
    df_disk.to_sql('fact_disk', engine, if_exists='replace', index=False)
    print("-> Дискний ажиллагааны түүхийг (fact_disk) орууллаа.")

print("\nБүх өгөгдлийг амжилттай хөрвүүлж, MySQL-д оруулж дууслаа!")
