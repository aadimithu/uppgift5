import requests
import json



URL = "http://127.0.0.1:8000/aicreate/"
data = {
    "course_id": 15, 
    "course_name": "svanska",
    "teacher_name": "alina",
    "course_duration": 12,
    "course_fee": 2000, 
    "seats": 50
}
json_data = json.dumps(data)
resp = requests.put(url=URL, data=json_data,)
data = resp.json()
print(data)

    