import pandas as pd
import mysql.connector

# Read CSV File
df = pd.read_csv("attendance.csv")

# Calculate Attendance Percentage
df["Percentage"] = (
    df["Classes_Attended"] / df["Total_Classes"]
) * 100

# Attendance Status
df["Status"] = df["Percentage"].apply(
    lambda x: "Low Attendance" if x < 75 else "Good"
)

# MySQL Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="attendance_system"
)

cursor = conn.cursor()

# Insert Data into MySQL
for index, row in df.iterrows():
    query = """
    INSERT INTO attendance
    (student_id, name, total_classes,
    attended_classes, percentage, status)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (
        int(row["Student_ID"]),
        row["Name"],
        int(row["Total_Classes"]),
        int(row["Classes_Attended"]),
        float(row["Percentage"]),
        row["Status"]
    )

    cursor.execute(query, values)

conn.commit()

# Generate Report
df.to_csv("report.csv", index=False)

print("Attendance Report Generated Successfully!")

conn.close()