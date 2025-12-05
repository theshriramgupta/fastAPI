from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state : str
    pin : str

class Patient(BaseModel):
    name : str
    email : str
    age : int
    address : Address


address_dict = {'city': 'New York', 'state': 'NY', 'pin': '10001'}

address1 = Address(**address_dict)

patient_dict = {"name": "John Doe", "email": "dhdlk@gmail.com", "age": 45, "address": address_dict}
patient1 = Patient(**patient_dict)

temp = patient1.model_dump() # converts to dictionary
temp1 = patient1.model_dump_json() # converts to JSON string

# include and exclude parameters can be used to filter fields during serialization
temp_include = patient1.model_dump(include={'name', 'address'})
temp_exclude = patient1.model_dump(exclude={'age'})

temp_exclude_unset = patient1.model_dump(exclude_unset=True) # excludes fields that were not set (have default values)

print(temp)
print(type(temp))
print(temp1)
print(type(temp1))
print(temp_include)
print(temp_exclude)
