from pydantic import BaseModel
from typing import Optional, List

class WaterBody(BaseModel):
    id: str
    name: str
    type: str
    lat: float
    lng: float
    ph: float
    turbidity: float
    temp: float

class Report(BaseModel):
    locationId: str
    locationName: str
    pollutionLevel: int
    issueTypes: List[str]
    description: Optional[str] = None
    timestamp: Optional[str] = None  # Server sets this

class Feedback(BaseModel):
    rating: int
    comment: Optional[str] = None
    timestamp: Optional[str] = None
