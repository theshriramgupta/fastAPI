from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name : str
    email : EmailStr
    age : int
    weight : float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['hdfc.com', 'icici.com', 'sbi.com']
        # abc@gmail.com
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError(f'Email domain must be one of {valid_domains}')
        
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.capitalize()
    
    @field_validator('age', mode='after')
    @classmethod
    def validate_age(cls, value):
        if not (0 < value < 130):
            raise ValueError('Age must be between 0 and 130')
        return value


def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.allergies)
    print(patient.married)
    print(patient.contact_details)
    print('updated')


patient_info = {"name": "jane Doe", "email": "abc@hdfc.com" , "age": '28', "weight": 60.0, "married": True,
                "allergies": ["dust"], "contact_details": {'phone': '0987654321'}}

patient1 = Patient(**patient_info)
update_patient_data(patient1)