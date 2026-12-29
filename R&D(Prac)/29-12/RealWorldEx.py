# HRMS – Employee salary processing
# You need to calculate each employee's monthly salary.
#
# data for refernce
# employees = [
#     {"name": "Manooj", "salary": 30000},
#     {"name": "Arun", "salary": 35000},
#     {"name": "Kumar", "salary": 40000},
#     {"name": "Vijay", "salary": 45000}
# ]
#
# - Salary calculation
# - Employee attendance processing
# - Leave balance calculation
# - Employee report generation
#
# Automobile – Car service booking records
# bookings = [
#     {"customer": "Manooj", "car": "Hyundai Verna", "status": "Completed"},
#     {"customer": "Arun", "car": "BMW", "status": "Pending"},
#     {"customer": "Kumar", "car": "Audi", "status": "Pending"},
#     {"customer": "Vijay", "car": "Honda", "status": "Completed"}
# ]
#
# pending records
# Arun BMW
# Kumar Audi
# All bookings checked!
#
# Real world project code:
#
# iter() alone doesn't make an entire dataset memory-efficient. The data source must also support incremental retrieval.
import sqlite3

# Database connection
connection = sqlite3.connect(":memory:")

cursor = connection.cursor()

# Creating employee table
cursor.execute("""
CREATE TABLE employees (
    id INTEGER,
    name TEXT,
    salary INTEGER
)
""")

# Inserting records
cursor.executemany("""
INSERT INTO employees VALUES (?, ?, ?)
""", [
    (1, "Manooj", 30000),
    (2, "Arun", 35000),
    (3, "Kumar", 40000)
])

# Fetching records
cursor.execute("SELECT * FROM employees")

# Iterate through database records
for employee in cursor:
    print(employee)

connection.close()
