#Pydantic validates and parses data using Python type annotations

from pydantic import BaseModel
class User(BaseModel):
    name: str
    age: int
user = User(name="Asha", age=20)

#BaseModel is the parent class used to define a Pydantic schema.

from pydantic import BaseModel
class Product(BaseModel):
    name: str
    price: float

#Validation
#Standard Python Type Annotations
#Types such as str, int, float, and bool describe the expected field values.
#FastAPI uses these hints to validate incoming JSON automaticall

from pydantic import BaseModel
class Item(BaseModel):
    title: str
    quantity: int
    price: float
    available: bool
# Valid instantiation
notebook = Item(
    title="Lab Notebook",
    quantity=5,
    price=149.50,
    available=True
)

#Required, Optional and Default Values
#Required and Optional Fields
#A field without a default is required; a field typed with None and a default of None may be omitted.

class Profile(BaseModel):
    username: str
    nickname: str | None = None
p = Profile(username="asha_dev"

#Default Values
#A default is used when the client leaves a field out

class Order(BaseModel):
    item: str
    quantity: int = 1
order = Order(item="Keyboard")  # quantity = 1

#Field Constraints with Field()
#Enforcing Boundaries with Field()
#ge (≥) & le (≤) — Set inclusive numeric bounds
#gt (>) & lt (<) — Set strict numeric bounds

from pydantic import BaseModel, Field
class StudentIn(BaseModel):
    name: str = Field(min_length=2, 
max_length=50)
    age: int = Field(ge=1, le=120)
# Valid input
s1 = StudentIn(name="Asha", age=20)
# Raises ValidationError (name too short)
# s2 = StudentIn(name="A", age=20


