import json
import fastapi
import requests
from fastapi import HTTPException, FastAPI, Form


app = FastAPI()
data_base = []

@app.post("/import_user/{user_id}")
async def import_user(user_id: int):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    try:
        response = requests.get(url=url, timeout= 5)
    except requests.exceptions.RequestException:
        raise HTTPException(status_code=500, detail="External service unavailable")

    if response.status_code == 404:
        raise HTTPException(status_code=response.status_code, detail="User not found.")
    if response.status_code !=200:
        raise HTTPException(status_code=500, detail="External API error")
    try:
        user_data = response.json()
    except json.decoder.JSONDecodeError as e:
        raise HTTPException(status_code=500, detail=f"Ошибка преобразования json ответа от сервера: {e}")

    name = user_data.get("name")
    email = user_data.get("email")
    city = user_data.get("address", {}).get("city")

    for item in data_base:
        if item['name'] == name:
            raise HTTPException(status_code=400, detail="User already exist.")

    new_user = {
        "name": name,
        "email": email,
        "city": city
    }

    data_base.append(new_user)

    return {"status": "success", "message": "User imported"}

@app.get("/users")
def get_all_user():
    return data_base