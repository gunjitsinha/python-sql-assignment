import sqlite3
import pandas as pd

# create in-memory database
conn = sqlite3.connect(":memory:")

# sample table
data = [
    ("Sahil", 95),
    ("Kaushik", 90),
    ("John", 89),
    ("Kara", 87),
    ("Simpson", 97)
]

df = pd.DataFrame(data, columns=["name", "marks"])

df.to_sql("students", conn, index=False, if_exists="replace")

query1 = """
SELECT *
FROM students
ORDER BY marks DESC
LIMIT 1 OFFSET 1;
"""

query2 = """
SELECT name, marks
FROM students
ORDER BY marks DESC, name ASC
LIMIT 1 OFFSET 1;
"""

query3 = """
SELECT name, marks
FROM (
    SELECT name,
           marks,
           DENSE_RANK() OVER (ORDER BY marks DESC) AS rnk
    FROM students
)
WHERE rnk = 2;
"""

result1 = pd.read_sql(query1, conn)
result2 = pd.read_sql(query2, conn)
result3 = pd.read_sql(query3, conn)
