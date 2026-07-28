from src.clients import KakaoClient

class LocationService:
    def __init__(self, kakao_client: KakaoClient):
        self.kakao_client = kakao_client

    async def coord_to_address(self, lat: float, lon: float) -> tuple[str, str]:
        """
        KakaoRateLimitError 등의 에러를 API 레이어까지 전파시켜서, 상황에 맞는 HTTP 응답으로 변환하게 합니다.
        """
        documents = await self.kakao_client.coord_to_address(lat, lon)

        if not documents:
            return "", ""

        doc = documents[0]
        address = doc.get("address")
        road_address = doc.get("road_address")

        if address and road_address:
            return address.get("address_name"), road_address.get("address_name")
        elif address:
            return address.get("address_name"), ""
        elif road_address:
            return road_address.get("address_name"), ""

        return "", ""