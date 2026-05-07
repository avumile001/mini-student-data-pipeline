import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Avumile@123",
    database="student_db"
)

cursor = conn.cursor()

sql = "INSERT INTO students (id, name, surname, course, grade, marks) VALUES (%s, %s, %s, %s, %s, %s)"

student = (1, "Neo", "Smith", "IT", "A", 92)

cursor.execute(sql, student)

conn.commit()

print("Data inserted successfully!")

cursor.close()
conn.close()