import json
from typing import Literal
from pydantic import BaseModel, ValidationError

class Ticket(BaseModel):
        label: Literal["BILLING", "TECH", "OTHER"]
        confidence: float

def check_reply(raw: str):
        try:
                data = json.loads(raw)
                return Ticket(**data)
                
        except (ValueError, ValidationError) as e:
                print("Rejected:", e)
                return None


raw1 = '{"label": "BILLING", "confidence": 0.9}'
raw2 = '{"label": "SPAM", "confidence": 0.9}'
raw3 = 'not json at all'

print(check_reply(raw1))
print(check_reply(raw2))
print(check_reply(raw3))