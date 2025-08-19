import os
from dotenv import load_dotenv
from openai import OpenAI

# .env 불러오기
load_dotenv()

# 환경변수 읽기
api_key = os.getenv("OPENAI_API_KEY")

# 클라이언트 초기화
client = OpenAI(api_key=api_key)

# 프롬프트 작성
prompt = "안녕하세요! 오늘의 날씨에 맞는 기분 좋은 인사말을 작성해 주세요."

# API 호출 (텍스트 모델 사용)
response = client.chat.completions.create(
    model="gpt-4o-mini",   # 사용할 모델 이름
    messages=[
        {"role": "system", "content": "당신은 친절한 비서입니다."},
        {"role": "user", "content": prompt}
    ]
)

# 결과 출력
print(response.choices[0].message.content)
