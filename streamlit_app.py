import streamlit as st
import pandas as pd
import numpy as np
from PIL import Image
from datetime import datetime, time

st.set_page_config(page_title="예시 Streamlit 페이지", layout="wide")

st.title("🎈 예시 Streamlit 페이지 [1]")

st.header("간단한 소개 텍스트 [2]")
st.write("이 페이지는 Streamlit에서 자주 사용하는 위젯과 레이아웃 요소의 예시를 보여줍니다.")

st.markdown("---")

# 입력 위젯
st.subheader("입력 위젯 예시")
col1, col2, col3 = st.columns([2, 2, 1])

with col1:
    name = st.text_input("이름을 입력하세요 [3]", value="홍길동")
    age = st.number_input("나이 [4]", min_value=0, max_value=120, value=30)

with col2:
    agree = st.checkbox("이용 약관 동의 [5]", value=True)
    color = st.color_picker("선호 색상 [6]", value="#00f900")

with col3:
    option = st.selectbox("옵션 선택 [7]", ["A", "B", "C"]) 
    choices = st.multiselect("다중 선택 [8]", ["사과", "바나나", "체리"], default=["사과"]) 

st.write(f"안녕하세요, {name}님. 선택한 옵션: {option}.")

# 슬라이더 및 날짜/시간
st.subheader("슬라이더 / 날짜 입력")
col_a, col_b = st.columns(2)
with col_a:
    value = st.slider("값 범위 [9]", 0, 100, (20, 80))
with col_b:
    dt = st.date_input("날짜 선택 [10]", value=datetime.today())
    tm = st.time_input("시간 선택 [11]", value=time(12, 30))

# 파일 업로드 / 다운로드
st.subheader("파일 업로드와 다운로드")
uploaded = st.file_uploader("파일 업로드 [12]", type=["png", "jpg", "csv", "txt"]) 
if uploaded:
    st.write("업로드된 파일:", uploaded.name)

st.download_button("샘플 파일 다운로드 [13]", data="Hello, Streamlit!", file_name="example.txt")

st.markdown("---")

# 레이아웃과 상호작용
st.subheader("레이아웃 및 상호작용")
left, right = st.columns(2)
with left:
    if st.button("클릭 버튼 [14]"):
        st.success("버튼이 클릭되었습니다.")
with right:
    with st.expander("추가 정보 보기 [15]"):
        st.write("여기는 접을 수 있는 영역입니다. 설명이나 긴 내용을 숨길 때 유용합니다.")

with st.sidebar:
    st.title("설정 사이드바 [16]")
    sidebar_toggle = st.checkbox("사이드바 토글")

st.markdown("---")

# 데이터 표시 및 차트
st.subheader("데이터와 차트")
df = pd.DataFrame({"x": range(10), "y": np.random.randn(10).cumsum()})
st.dataframe(df)
st.line_chart(df.rename(columns={"x": "index"}).set_index("index"))

# altair 차트 (간단 예시)
try:
    import altair as alt
    c = alt.Chart(df).mark_bar().encode(x="x:O", y="y:Q")
    st.altair_chart(c, use_container_width=True)
except Exception:
    st.write("Altair 로드 실패 — 기본 차트를 사용합니다.")

st.markdown("---")

# 이미지 / 미디어
st.subheader("이미지와 지도")
# 간단한 PIL 이미지 생성 (외부 파일 의존성 없음)
img = Image.new("RGB", (300, 100), color=(73, 109, 137))
st.image(img, caption="샘플 이미지 [17]")

# 지도 예시 (무작위 좌표)
map_data = pd.DataFrame(np.random.randn(100, 2) / [50, 50] + [37.56, 126.97], columns=["lat", "lon"]) 
st.map(map_data)

st.markdown("---")

# 상태 표시 및 진행
st.subheader("진행 상태 / 메트릭")
progress = st.progress(0)
for i in range(0, 101, 10):
    progress.progress(i)

st.metric(label="오늘의 매출 [18]", value="₩12,400", delta="+5%")

st.markdown("---")

# 작은 폼 예시
with st.form("my_form"):
    email = st.text_input("이메일 입력 [19]")
    submit = st.form_submit_button("제출")
    if submit:
        st.write("제출된 이메일:", email)

st.markdown("---")

# 각주 섹션
st.header("각주 (Notes)")
st.markdown(
    """
1. 제목: 페이지의 최상단 제목으로 사용자를 안내합니다.
2. 소개 텍스트: 페이지 목적이나 간단한 설명을 배치합니다.
3. 텍스트 입력: 짧은 문자열 입력에 사용합니다.
4. 숫자 입력: 정수 또는 실수 입력을 제한/검증할 때 사용합니다.
5. 체크박스: 불리언(참/거짓) 토글용입니다.
6. 색상 선택: 색상을 선택할 때 사용합니다.
7. 셀렉트박스: 단일 선택 목록을 제공합니다.
8. 멀티셀렉트: 다중 선택이 필요할 때 사용합니다.
9. 슬라이더: 범위 선택 또는 단일 값 선택에 유용합니다.
10. 날짜 입력: 날짜 선택 위젯입니다.
11. 시간 입력: 시간 선택 위젯입니다.
12. 파일 업로드: 클라이언트 파일을 서버에 업로드할 수 있습니다.
13. 다운로드 버튼: 사용자에게 파일을 제공할 수 있습니다.
14. 버튼: 즉시 동작을 트리거합니다.
15. 익스팬더: 접을 수 있는 영역으로 긴 설명을 숨길 때 쓰입니다.
16. 사이드바: 설정이나 필터를 별도 공간에 배치할 수 있습니다.
17. 이미지: 시각적 자료를 표시합니다.
18. 메트릭: 요약 수치(변동 포함)를 강조합니다.
19. 폼: 여러 입력을 묶어 한 번에 제출할 때 사용합니다.
"""
)

st.write("예시 페이지가 로드되었습니다. 위 요소들을 클릭/입력해 보세요.")
