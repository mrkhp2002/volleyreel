import sqlite3

conn = sqlite3.connect("volleyreel.db")
c = conn.cursor()
c.execute("PRAGMA foreign_keys = ON;")

c.execute("DELETE FROM users WHERE email LIKE '%test%';")
c.execute("DELETE FROM tournaments WHERE name LIKE '%Test%';")
c.execute("DELETE FROM teams WHERE name LIKE '%Test%';")
c.execute("DELETE FROM players WHERE name LIKE '%Test%';")

conn.commit()
print("Deleted test data successfully.")
