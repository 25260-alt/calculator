import streamlit as st
import math

# 제목
st.title("🧮 고급 계산기 웹앱")

st.write("사칙연산, 모듈러연산, 지수연산, 로그연산을 지원합니다.")

# 연산 선택
operation = st.selectbox(
    "연산을 선택하세요",
    (
        "덧셈",
        "뺄셈",
        "곱셈",
        "나눗셈",
        "모듈러 연산",
        "지수 연산",
        "로그 연산"
    )
)

# 입력
num1 = st.number_input("첫 번째 숫자", value=0.0)
num2 = st.number_input("두 번째 숫자", value=0.0)

# 계산 버튼
if st.button("계산하기"):

    try:
        # 사칙연산
        if operation == "덧셈":
            result = num1 + num2

        elif operation == "뺄셈":
            result = num1 - num2

        elif operation == "곱셈":
            result = num1 * num2

        elif operation == "나눗셈":
            if num2 == 0:
                st.error("0으로 나눌 수 없습니다.")
            else:
                result = num1 / num2

        # 모듈러 연산
        elif operation == "모듈러 연산":
            result = num1 % num2

        # 지수 연산
        elif operation == "지수 연산":
            result = num1 ** num2

        # 로그 연산
        elif operation == "로그 연산":
            if num1 <= 0 or num2 <= 0 or num2 == 1:
                st.error("올바른 로그 값을 입력하세요.")
            else:
                result = math.log(num1, num2)

        # 결과 출력
        if 'result' in locals():
            st.success(f"결과: {result}")

    except Exception as e:
        st.error(f"오류 발생: {e}")
