
import asyncio
import httpx

from .api_client import fetch_employee


async def main():

    employee_ids = [1, 2, 3, 4, 5]

    async with httpx.AsyncClient(timeout=10) as client:

        employees = await asyncio.gather(
            *[
                fetch_employee(client, employee_id)
                for employee_id in employee_ids
            ]
        )

    print("\nEmployee Details")
    print("--------------------")

    for employee in employees:

        if employee is not None:
            print("ID:", employee.id)
            print("Name:", employee.name)
            print("Email:", employee.email)
            print("City:", employee.address.city)
            print("--------------------")


if __name__ == "__main__":
    asyncio.run(main())
