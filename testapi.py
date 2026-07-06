import requests

url = "http://127.0.0.1:5000/predict"

hours_list = [2, 4, 6, 8]

for hour in hours_list:
    data = {"Hours": hour}

    response = requests.post(url, json=data)
    result = response.json()

    print(f"Hours: {hour} ---> Predicted Marks: {result['Predicted Marks']}")
    