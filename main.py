import streamlit as st

import math

import numpy as np

import matplotlib.pyplot as plt

import random

# ---------------------------------

# 랜덤 여성 사진

# ---------------------------------

random_id = random.randint(0, 99)

st.image(

    f"https://randomuser.me/api/portraits/women/{random_id}.jpg",

    caption="안녕하세요! 계산기에 오신 것을 환영합니다 😊",

    use_container_width=True

)

# ---------------------------------

# 제목

# ---------------------------------

st.title("🧮 고급 계산기 웹앱")

st.write("사칙연산, 모듈러연산, 지수연산, 로그연산을 지원합니다.")

# ---------------------------------

# 계산기 기능

# ---------------------------------

st.header("계산기")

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

num1 = st.number_input("첫 번째 숫자", value=0.0)

num2 = st.number_input("두 번째 숫자", value=0.0)

if st.button("계산하기"):

    try:

        result = None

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

        elif operation == "모듈러 연산":

            if num2 == 0:

                st.error("0으로 나눌 수 없습니다.")

            else:

                result = num1 % num2

        elif operation == "지수 연산":

            result = num1 ** num2

        elif operation == "로그 연산":

            if num1 <= 0 or num2 <= 0 or num2 == 1:

                st.error("올바른 로그 값을 입력하세요.")

            else:

                result = math.log(num1, num2)

        if result is not None:

            st.success(f"결과: {result}")

    except Exception as e:

        st.error(f"오류 발생: {e}")

# ---------------------------------

# 그래프 기능

# ---------------------------------

st.divider()

st.header("📈 함수 그래프 그리기")

graph_type = st.selectbox(

    "그래프 종류 선택",

    ("지수함수", "로그함수")

)

base = st.number_input(

    "밑(a)을 입력하세요",

    min_value=0.1,

    value=2.0,

    step=0.1

)

if st.button("그래프 그리기"):

    fig, ax = plt.subplots(figsize=(8, 5))

    try:

        if graph_type == "지수함수":

            x = np.linspace(-5, 5, 500)

            y = base ** x

            ax.plot(x, y, linewidth=2, label=f"y = {base}^x")

            ax.set_title(f"지수함수 y = {base}^x")

        elif graph_type == "로그함수":

            if base == 1:

                st.error("로그함수의 밑은 1이 될 수 없습니다.")

            else:

                x = np.linspace(0.01, 10, 500)

                y = np.log(x) / np.log(base)

                ax.plot(x, y, linewidth=2, label=f"log_{base}(x)")

                ax.set_title(f"로그함수 y = log_{base}(x)")

        ax.set_xlabel("x")

        ax.set_ylabel("y")

        ax.grid(True)

        ax.legend()

        st.pyplot(fig)

    except Exception as e:

        st.error(f"그래프 생성 오류: {e}")

# ---------------------------------

# 함수 설명

# ---------------------------------

st.divider()

st.subheader("함수 설명")

st.write("""

- 지수함수: y = a^x

- 로그함수: y = logₐ(x)

- 밑(a)은 0보다 크고 1이 아니어야 합니다.

- 밑이 1보다 크면 증가 함수, 0과 1 사이면 감소 함수가 됩니다.

""")
