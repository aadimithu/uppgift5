import requests
import json

URL = "http://127.0.0.1:8000/aicreate/"
data = {
    "course_id": 1, 
    "course_name": "english",
    "teacher_name": "alina",
    "course_duration": 2,
    "course_fee": 2000, 
    "seats": 50
}
json_data = json.dumps(data)


response = requests.post(url=URL, data=json_data, headers={'Content-Type': 'application/json'})



data = response.json()
print(data)