# Problem 1: Type Validation
# Problem 2 : Data Validation



# def insert_patient_data(name:str, age:int):
#     if type(name) == str and type(age) == int:
#         if age < 0 or age > 120:
#             raise ValueError('Age must be between 0 and 120')
#         print(name)
#         print(age)
#         print('Inserted into database')
#     else :
#         raise TypeError('Invalid data types')

# insert_patient_data("John Doe", 30)



# def update_patient_data(name:str, age:int):
#     if type(name) == str and type(age) == int:
#         print(name)
#         print(age)
#         print('updated')
#     else :
#         raise TypeError('Invalid data types')

# insert_patient_data("John Doe", 30)




from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name : str = Annotated[str, Field(min_length=1, max_length=100, title="Name of the patient", description="give description of the patients", examples=['Nitish', 'Ram'])]  # name must be between 1 and 100 characters
    email : EmailStr
    linkedin : Optional[AnyUrl] = None
    age : int = Field(gt=0, lt=130)  # age must be between 0 and 130    
    weight : Annotated[float, Field(gt=0, strict=True)] # weight must be greater than 0
    married: bool
    allergies: Annotated[Optional[List[str]] , Field(default = None, max_length=10)]  # list for two level validation use List
    contact_details: Dict[str, str]


def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print('Inserted into database')


patient_info = {"name": "John Doe", "email": "hec@ail.com", "age": 30, "weight": 70.5, "married": False,
                "allergies": ["pollen", "nuts"], "contact_details": {'phone': '1234567890'}}
patient1 = Patient(**patient_info)

insert_patient_data(patient1)