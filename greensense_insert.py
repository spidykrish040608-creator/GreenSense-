import sqlite3

# Connect to GreenSense database
db = sqlite3.connect("greensense.db")
cursor = db.cursor()

# Insert sensor readings
readings = [
    (28.0, 65.0, 42.0),
    (30.0, 60.0, 45.0),
    (27.0, 70.0, 40.0),
    (29.0, 68.0, 50.0),
    (26.0, 72.0, 38.0)
]

cursor.executemany("""
INSERT INTO sensor_data
(temperature, humidity, soil_moisture)
VALUES (?, ?, ?)
""", readings)

db.commit()

print("GreenSense sensor data inserted successfully!")
print("Total new readings:", len(readings))

db.close()