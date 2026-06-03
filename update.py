import requests
import json 

URL = "http://127.0.0.1:8000/aicreate/"
data = {
    "id": 3,
    "course_id": 3,
    "course_name": "data science",
    "teacher_name": "afnan",
    "course_duration": 10,
    "course_fee": 12000,
    "seats": 150
}
json_data = json.dumps(data)
response = requests.put(url=URL, data=json_data)
data = response.json()
print(data)