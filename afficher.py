import sqlite3

DB_NAME = "capteurs.db"

conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

print("\n=== DERNIÈRES MESURES ===\n")
print(f"{'ID':<4} {'Date et heure':<25} {'Temp(°C)':<10} {'Vib(mm/s)':<12} {'RPM':<8}")
print("-" * 60)

cursor.execute("""
    SELECT id, timestamp, temperature, vibration, rpm 
    FROM capteurs 
    ORDER BY timestamp DESC 

""")

for row in cursor.fetchall():
    print(f"{row[0]:<4} {row[1][:19]:<25} {row[2]:<10} {row[3]:<12} {row[4]:<8}")

cursor.execute("SELECT COUNT(*) FROM capteurs")
total = cursor.fetchone()[0]
print(f"\nTotal: {total} mesures")
conn.close()