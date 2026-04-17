import sqlite3
from datetime import datetime

conn = sqlite3.connect('lietotaji.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS lietotaji (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    lietotajvards TEXT UNIQUE,
    parole TEXT,
    izveidots TEXT
)
''')
conn.commit()

while True:
    print("\n1. Reģistrēties")
    print("2. Pieslēgties")
    print("3. Apskatīt visus")
    print("4. Iziet")
    izvele = input("Izvēlies: ")

    if izvele == '1':
        u = input("Lietotājvārds: ")
        p = input("Parole: ")
        datums = datetime.now().strftime("%Y-%m-%d")
        try:
            cursor.execute('INSERT INTO lietotaji (lietotajvards, parole, izveidots) VALUES (?, ?, ?)', (u, p, datums))
            conn.commit()
            print("Reģistrācija veiksmīga!")
        except:
            print("Kļūda: Lietotājvārds jau eksistē!")

    elif izvele == '2':
        u = input("Lietotājvārds: ")
        p = input("Parole: ")
        cursor.execute('SELECT * FROM lietotaji WHERE lietotajvards = ? AND parole = ?', (u, p))
        if cursor.fetchone():
            print("Pieslēgšanās veiksmīga!")
        else:
            print("Nepareizi dati!")

    elif izvele == '3':
        cursor.execute('SELECT * FROM lietotaji')
        for l in cursor.fetchall():
            print(f"ID: {l[0]} | Lietotājs: {l[1]} | Datums: {l[3]}")

    elif izvele == '4':
        break

conn.close()