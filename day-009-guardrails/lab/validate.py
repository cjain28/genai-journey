from pydantic import BaseModel, ValidationError

class Validate(BaseModel):
        label: str
        confidence: float

raw = {"label": "billing", "confidence": "0.9"}
try:
        t = Validate(**raw)
        print(t.label)
except ValidationError as e:
        print("rejected:", e.errors()[0]["loc"])