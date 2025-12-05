from pydantic import BaseModel, EmailStr, model_validator
from typing import List, Dict

class Patient(BaseModel):
    name : str
    email : EmailStr
    age : int
    weight : float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Emergency contact is required for patients above 60 years')
        return model

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.allergies)
    print(patient.married)
    print(patient.contact_details)
    print('updated')

patient_info = {"name": "jane Doe", "email": "dfh@gmail.com" , "age": 65, "weight": 60.0, "married": True,
                "allergies": ["dust"], "contact_details": {'phone': '0987654321', 'emergency': "23435434353"}}
patient1 = Patient(**patient_info)
update_patient_data(patient1)