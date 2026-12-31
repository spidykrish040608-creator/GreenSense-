import sqlite3

# Create GreenSense database
db = sqlite3.connect("greensense.db")

cursor = db.cursor()

# Create sensor table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sensor_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    temperature REAL,
    humidity REAL,
    soil_moisture REAL
)
""")

db.commit()

print("GreenSense database created successfully!")
print("Sensor table created successfully!")

db.close()