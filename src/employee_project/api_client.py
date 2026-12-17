import os
import httpx

from dotenv import load_dotenv
from pydantic import ValidationError
from .model import Employee

load_dotenv()

BASE_URL= os.getenv("API_BASE_URL")

if not BASE_URL:
    raise ValueError("API_BASE_URL is missing")


async def fetch_employee(client, employee_id):

    url = f"{BASE_URL}/users/{employee_id}"

    try:
        response = await client.get(url)

        response.raise_for_status()

        employee_data = response.json()

        employee = Employee.model_validate(employee_data)

        return employee

    except httpx.HTTPStatusError as e:
        print("HTTP Error:", e.response.status_code)

    except httpx.RequestError as e:
        print("Request Error:", e)

    except ValidationError as e:
        print("Validation Error:", e)

    return None
