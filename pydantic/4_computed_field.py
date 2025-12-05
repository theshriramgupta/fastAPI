from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict

class Patient(BaseModel):
    name : str
    email : EmailStr
    age : int
    weight : float
    height : float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]
    @computed_field
    @property
    def calculate_bmi(self) -> float:
        bmi = self.weight / (self.height ** 2)
        return round(bmi, 2)

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.allergies)
    print(patient.married)
    print(patient.contact_details)
    print('BMI:', patient.calculate_bmi)
    print('updated')

patient_info = {"name": "jane Doe", "email": "dfh@gmail.com" , "age": 65, "weight": 60.0, "height": 2, "married": True,
                "allergies": ["dust"], "contact_details": {'phone': '0987654321', 'emergency': "23435434353"}}
patient1 = Patient(**patient_info)
update_patient_data(patient1)