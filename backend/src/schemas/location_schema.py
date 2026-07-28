from pydantic import BaseModel

class LocationRequest(BaseModel):
    lat: float
    lon: float

class LocationResponse(BaseModel):
    address: str
    road_address: str
