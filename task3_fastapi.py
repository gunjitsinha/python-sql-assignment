from fastapi import FastAPI
from pydantic import BaseModel, field_validator, StrictInt, ConfigDict

app = FastAPI()


# ---------- Request Model ----------

class SumRequest(BaseModel):
    model_config = ConfigDict(strict=True)
    a: float
    b: float


def add(a: float, b: float) -> float:
    return a + b


@app.post("/sum")
def get_sum(payload: SumRequest):

    result = add(payload.a, payload.b)

    return {"sum": result}

class LowercaseRequest(BaseModel):
    text: str

    @field_validator("text")
    def must_be_lowercase(cls, value):
        if not value.islower():
            raise ValueError("Input must be a lowercase string")
        return value


@app.post("/uppercase")
def convert_to_uppercase(payload: LowercaseRequest):
    return {
        "uppercase": payload.text.upper()
    }