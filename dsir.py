import requests
import json



URL = "http://127.0.0.1:8000/aicreate/"
data = {
    "course_id": 3,
    "course_name": "Networking",
    "teacher_name": "Disha",
    "course_duration": 4,
    "course_fee": 12000,
    "seats": 30
}
json_data = json.dumps(data)
response = requests.post(url=URL, data=json_data)
data = response.json()
print(data)