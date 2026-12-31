import sqlite3

db = sqlite3.connect("greensense.db")
cursor = db.cursor()

cursor.execute("""
SELECT
AVG(temperature),
AVG(humidity),
AVG(soil_moisture)
FROM sensor_data
""")

result = cursor.fetchone()

print("GREEN SENSE AVERAGE REPORT")
print("--------------------------")
print("Average Temperature:", round(result[0], 2))
print("Average Humidity:", round(result[1], 2))
print("Average Soil Moisture:", round(result[2], 2))

db.close()