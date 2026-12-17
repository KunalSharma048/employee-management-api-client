from pydantic import BaseModel


class Address(BaseModel):
    street:str
    city:str

class Employee(BaseModel):
    id:int
    name:str
    username:str
    email:str
    address:Address




