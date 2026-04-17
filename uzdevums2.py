import sqlite3

conn = sqlite3.connect('biblioteka.db')
cursor = conn.cursor()

papildu_gramatas = [
    ('Dvēseļu putenis', 'Aleksandrs Grīns', 1933),
    ('Nameja gredzens', 'Aleksandrs Grīns', 1931)
]
cursor.executemany('INSERT INTO gramatas (nosaukums, autors, gads) VALUES (?, ?, ?)', papildu_gramatas)
conn.commit()

print("--- Aleksandrs Grīns ---")
cursor.execute('SELECT * FROM gramatas WHERE autors = ?', ('Aleksandrs Grīns',))
for g in cursor.fetchall():
    print(f"{g[1]} ({g[3]})")

print("\n--- Pēc 2000. gada ---")
cursor.execute('SELECT * FROM gramatas WHERE gads > 2000')
for g in cursor.fetchall():
    print(f"{g[1]} | {g[2]} | {g[3]}")

print("\n--- Kārtots pēc gada ---")
cursor.execute('SELECT * FROM gramatas ORDER BY gads')
for g in cursor.fetchall():
    print(f"{g[3]}. gads: {g[1]}")

conn.close()