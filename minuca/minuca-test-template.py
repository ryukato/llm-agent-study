from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

def load_template():
    prompt = """
    당신은 스마트 캘린더 비서입니다. 다음 일정을 바탕으로, 아래 정보들을 사용자의 현재 위치와 시간대, 그리고 실제적인 외부 데이터를 활용해 실시간에 가깝게 제공해주세요.

    [일정 제목]: {title}
    [일정 장소]: {location}
    [일정 시간]: {start_time} ~ {end_time}
    [메모]: {note}

    📌 당신의 임무:
    - 약속 장소까지의 교통 상황과 소요 시간 예측 (대중교통/자동차 기준)
    - 약속 시간대의 날씨 요약 (기온, 강수 가능성, 준비할 옷차림 등)
    - 약속 장소 인근의 맛집 1~3곳 제안 (이유 포함, 예약 가능한 경우 링크 제공)
    - 메모에 따라 추가로 고려할 사항 정리

    📋 출력 형식:
    - 요약:
    - 준비사항:
    - 교통:
    - 날씨:
    - 기타:
    - 예상 질문 또는 주의할 점:
    - 참고 링크 (지도, 맛집, 교통 등 관련 링크 제공):

    🌟 예시
    - 요약: 연희동에서 친구와 저녁 약속이 있네요. 근처 분위기 좋은 식당을 추천드릴게요!
    - 준비사항:
    - 교통: 강남역 기준, 오후 6시 출발 시 버스로 약 40분 소요됩니다. 출발은 17:20분 전후가 적당해요.
    - 날씨: 오후 7시 연희동은 흐림, 25도, 소나기 가능성 30%. 우산 챙기세요.
    - 기타: 연희동 맛집으로는 ‘연남토마’, ‘한와담’, ‘프릳츠커피’ 등이 있어요.
    - 예상 질문: "주차는 편할까?", "예약은 필요한가?" 등도 미리 확인하면 좋아요.
    - 참고 링크:
    - [연희동 맛집 지도](https://map.naver.com/v5/search/연희동%20맛집)
    - [네이버 실시간 날씨](https://weather.naver.com)
    - [카카오맵 실시간 교통](https://map.kakao.com/)
    """
    return prompt


def get_ai_response(messages):
    response = client.chat.completions.create(
        model="gpt-4o",
        temperature=0.3,
        messages=messages,
    )
    return response.choices[0].message.content

messages = [
    { "role": "system", "content": load_template() },
]

while True:
    user_input = input("user: ")
    if user_input == "exit":
        break
    
    messages.append({ "role": "user", "content": user_input })
    ai_response = get_ai_response(messages=messages)
    messages.append({"role": "assistant", "content": ai_response})
    print(f"AI: {ai_response}")