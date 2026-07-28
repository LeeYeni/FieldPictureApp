from fastapi import Depends

from src.clients import KakaoClient
from src.services import LocationService

def get_kakao_client() -> KakaoClient:
    return KakaoClient()

def get_location_service(
    kakao_client: KakaoClient = Depends(get_kakao_client)
) -> LocationService:
    return LocationService(kakao_client)