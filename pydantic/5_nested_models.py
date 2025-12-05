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

print(patient1)
print(patient1.address.city)
print(patient1.address.state)
print(patient1.address.pin)


# Better organization of related data (e.g., address, vitals, insurance)
# Reusability: Use Vitals in multiple models (e.g., Patient, Doctor)
# Readability: Easier for developers and API consumers to understand 
# Validation: Nested models are validated automatically - no extra work needed
# Maintainability: Changes in one model reflect across all usages