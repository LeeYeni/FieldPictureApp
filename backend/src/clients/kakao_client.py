from dotenv import load_dotenv
import os
import httpx
import asyncio

load_dotenv()

MAX_RETRIES = 3  # 최초 요청 제외, 429일 때만 재시도하는 횟수
RETRY_BACKOFF_SECONDS = [0.5, 1, 2]  # 재시도 사이 대기 시간
MAX_CONCURRENT_REQUESTS = 5  # 배치 호출 시 초당 호출 한도(QPS)를 넘기지 않기 위한 동시 실행 제한


class KakaoRateLimitError(Exception):
    """
    재시도 후에도 카카오 API가 계속 429(호출 한도 초과)를 반환할 때 발생합니다.
    """


class KakaoClient:
    def __init__(self):
        self.KAKAO_API_KEY = os.getenv("KAKAO_API_KEY")
        self.headers = {"Authorization": f"KakaoAK {self.KAKAO_API_KEY}"}
        self.base_url = "https://dapi.kakao.com/v2/local"
        self._semaphore = asyncio.Semaphore(MAX_CONCURRENT_REQUESTS)

    async def coord_to_address(self, lat: float, lon: float) -> list:
        url = f"{self.base_url}/geo/coord2address.JSON"
        params = {
            "x": lon,
            "y": lat,
        }

        # async with로 들어가는 순간 await self._semaphore.acquire() 호출
        # -> 5개가 다 차 있으면, 비동기적으로 대기
        async with self._semaphore, httpx.AsyncClient() as client:
            for attempt in range(MAX_RETRIES + 1):
                res = await client.get(url=url, params=params, headers=self.headers)

                if res.status_code == 429:
                    if attempt == MAX_RETRIES:
                        raise KakaoRateLimitError(f"카카오 API 호출 한도를 초과했습니다: {res.text}")
                    await asyncio.sleep(RETRY_BACKOFF_SECONDS[attempt])  # 비동기 대기
                    continue

                res.raise_for_status()
                data = res.json()
                return data.get("documents")