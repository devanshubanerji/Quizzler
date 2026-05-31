import requests as api
parameters = {
    "amount" : 10,
    "category" : "21",
    "type" : "boolean",
}
response = api.get("https://opentdb.com/api.php?amount=50&type=boolean", params=parameters)
response.raise_for_status()
data = response.json()
question_data = data["results"]
print(question_data)
