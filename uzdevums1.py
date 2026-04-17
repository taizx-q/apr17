# + 1. Izveido jaunu Python failu ar nosaukumu uzdevums1.py
# + 2. Izveido datubāzi ar nosaukumu biblioteka.db
# - 3. Izveido tabulu 'gramatas' ar šādām kolonnām:
#    - id (INTEGER PRIMARY KEY AUTOINCREMENT)
#    - nosaukums (TEXT)
#    - autors (TEXT)
#    - gads (INTEGER)
# - 4. Pievieno 3 grāmatas pats savā izvēlē
# - 5. Izvadi visas grāmatas ekrānā
# - 6. Demonstrē skolotājam

import sqlite3

conn = sqlite3.connect('biblioteka.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS gramatas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nosaukums TEXT,
    autors TEXT,
    gads INTEGER
)
''')  

gramatas_dati = [
    ('Zelta zirgs', 'Rainis', 1909),
    ('Straumēni', 'Edvarts Virza', 1933),
    ('Jelgava 94', 'Jānis Joņevs', 2013)
]

cursor.executemany('INSERT INTO gramatas (nosaukums, autors, gads) VALUES (?, ?, ?)', gramatas_dati)

conn.commit()
print("Bibliotēkas grāmatu saraksts:")
cursor.execute('SELECT * FROM gramatas')
visas_gramatas = cursor.fetchall()

for gramata in visas_gramatas:
    print(f"ID: {gramata[0]} | Nosaukums: {gramata[1]} | Autors: {gramata[2]} | Gads: {gramata[3]}")
conn.close()