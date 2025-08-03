
import sqlite3
import requests
import time
from datetime import datetime, timedelta
import json

API = "https://qa-challenge-nine.vercel.app/api/name-checker"

payload = {
    "name": "John Doe"
}

# Set up SQLite database and table
conn = sqlite3.connect('responses.db')
c = conn.cursor()
c.execute('DROP TABLE IF EXISTS responses')
c.execute('''
    CREATE TABLE responses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        status_code INTEGER,
        response_body TEXT,
        headers TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
''')
conn.commit()

timestart = datetime.now()
while True:
    response = requests.post(API, json=payload)
    print(f"Status Code: {response.status_code} \tResponse: {response.text} \tHeaders: {response.headers} \tTimestamp: {datetime.now().isoformat()}")
    # Store the response in the database
    c.execute('INSERT INTO responses (status_code, response_body, headers) VALUES (?, ?, ?)', 
              (response.status_code, json.dumps(response.json()), str(response.headers)))
    conn.commit()
    time.sleep(1)

    if datetime.now() - timestart > timedelta(minutes=10):
        break


query = """
select 
    count(*) as total_responses,
    count(case when status_code = 200 then 1 end) as successful_responses,
    count(case when status_code = 500 then 1 end) as server_error_responses,
    1.0 * count(case when status_code = 200 then 1 end) / count(*) as uptime_percentage
from responses
"""

c.execute(query)
results = c.fetchall()

print(f"Total Responses: {results[0][0]}")
print(f"Successful Responses: {results[0][1]}")
print(f"Server Error Responses: {results[0][2]}")
print(f"Uptime Percentage: {results[0][3]}")