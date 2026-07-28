import httpx
from fastapi import APIRouter, Depends, HTTPException

from src.api.dependencies import get_location_service
from src.clients.kakao_client import KakaoRateLimitError
from src.schemas import LocationRequest, LocationResponse
from src.services import LocationService

router = APIRouter(
  prefix="/api/location",
  tags=["Location"]
)

@router.get("", response_model=LocationResponse)
async def coord_to_address(
    request: LocationRequest = Depends(),
    service: LocationService = Depends(get_location_service)
):
    try:
        address, road_address = await service.coord_to_address(request.lat, request.lon)
    except KakaoRateLimitError:
        raise HTTPException(status_code=429, detail="카카오 API 호출 한도를 초과했습니다. 잠시 후 다시 시도해주세요.")
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=502, detail="주소 변환 중 오류가 발생했습니다.")

    return LocationResponse(address=address, road_address=road_address)