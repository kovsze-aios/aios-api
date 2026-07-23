from pydantic import BaseModel


class House(BaseModel):
    houseName: str
    housePrice: int
    downPaymentPercent: float
