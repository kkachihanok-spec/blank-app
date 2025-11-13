import streamlit as st
import pandas as pd
import numpy as np
import io

st.set_page_config(page_title="성적 시각화 앱", layout="wide")

st.title("📊 성적 시각화 도구")
st.write("CSV 파일을 업로드하거나 샘플 데이터를 사용해 히스토그램, 막대그래프, 산점도, 상자그림을 그려보세요.")

# 사이드바: 파일 업로드 및 옵션
st.sidebar.header("데이터 업로드 / 설정")
uploaded_file = st.sidebar.file_uploader("CSV 파일 업로드", type=["csv"]) 
use_sample = st.sidebar.checkbox("샘플 데이터 사용 (업로드된 파일 없을 때)")

# 샘플 데이터 생성
if uploaded_file is None and use_sample:
    np.random.seed(42)
    sample = pd.DataFrame({
        "student": [f"학생_{i+1}" for i in range(100)],
        "math": np.random.randint(40, 100, 100),
        "english": np.random.randint(30, 100, 100),
        "science": np.random.randint(20, 100, 100),
        "class": np.random.choice(["A", "B", "C"], 100)
    })
    df = sample
elif uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
    except Exception:
        uploaded_file.seek(0)
        df = pd.read_csv(io.StringIO(uploaded_file.getvalue().decode("utf-8")))
else:
    st.info("왼쪽 사이드바에서 CSV를 업로드하거나 '샘플 데이터 사용'을 체크하세요.")
    df = None

# 데이터 미리보기
if df is not None:
    st.subheader("데이터 미리보기")
    st.dataframe(df.head())

    # 컬럼 타입 분류
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    cat_cols = df.select_dtypes(include=[object, 'category', 'bool']).columns.tolist()

    st.sidebar.markdown("---")
    chart_type = st.sidebar.radio("차트 종류 선택", ("히스토그램", "막대그래프", "산점도", "상자그림"))

    # 각 차트별 변수 선택 UI
    if chart_type == "히스토그램":
        st.subheader("히스토그램")
        if len(numeric_cols) == 0:
            st.warning("숫자형 컬럼이 없습니다. CSV를 확인하세요.")
        else:
            col = st.selectbox("히스토그램용 변수 선택", numeric_cols)
            bins = st.slider("빈 개수", 5, 100, 20)
            log_scale = st.checkbox("로그 스케일 사용 (Y축)")

            # 그리기
            try:
                import altair as alt
                chart = alt.Chart(df).mark_bar().encode(
                    alt.X(f"{col}", bin=alt.Bin(maxbins=bins)),
                    y='count()'
                )
                if log_scale:
                    chart = chart.encode(y=alt.Y('count()', scale=alt.Scale(type='log')))
                st.altair_chart(chart, use_container_width=True)
            except Exception:
                import matplotlib.pyplot as plt
                fig, ax = plt.subplots()
                ax.hist(df[col].dropna(), bins=bins)
                ax.set_xlabel(col)
                ax.set_ylabel('count')
                st.pyplot(fig)

    elif chart_type == "막대그래프":
        st.subheader("막대그래프")
        if len(cat_cols) == 0 and len(numeric_cols) == 0:
            st.warning("범주형 또는 숫자형 컬럼이 필요합니다.")
        else:
            cat = st.selectbox("범주형(또는 그룹) 변수 선택", ([None] + cat_cols))
            agg_type = st.selectbox("집계 방식", ("count", "mean", "sum"))
            value_col = None
            if agg_type in ("mean", "sum"):
                if len(numeric_cols) == 0:
                    st.warning("평균/합계를 계산할 숫자형 컬럼이 없습니다.")
                else:
                    value_col = st.selectbox("값(숫자형) 컬럼 선택", numeric_cols)

            # 데이터 준비 및 렌더링
            if agg_type == "count":
                if cat is None:
                    counts = df.iloc[:,0].value_counts().reset_index()
                    counts.columns = ['category','count']
                else:
                    counts = df[cat].value_counts().reset_index()
                    counts.columns = [cat,'count']
                try:
                    import altair as alt
                    chart = alt.Chart(counts).mark_bar().encode(x=alt.X(counts.columns[0]+":N", sort='-y'), y='count:Q')
                    st.altair_chart(chart, use_container_width=True)
                except Exception:
                    st.bar_chart(counts.set_index(counts.columns[0]))
            else:
                if cat is None or value_col is None:
                    st.warning("그룹화할 범주형과 숫자형 값을 모두 선택하세요.")
                else:
                    grp = df.groupby(cat)[value_col].agg(agg_type).reset_index()
                    try:
                        import altair as alt
                        chart = alt.Chart(grp).mark_bar().encode(x=alt.X(f"{cat}:N", sort='-y'), y=f"{value_col}:Q")
                        st.altair_chart(chart, use_container_width=True)
                    except Exception:
                        st.bar_chart(grp.set_index(cat))

    elif chart_type == "산점도":
        st.subheader("산점도 (Scatter)")
        if len(numeric_cols) < 2:
            st.warning("산점도에는 2개 이상의 숫자형 컬럼이 필요합니다.")
        else:
            x_col = st.selectbox("X축 선택", numeric_cols, index=0)
            y_col = st.selectbox("Y축 선택", [c for c in numeric_cols if c != x_col], index=0)
            color_col = st.selectbox("색상(옵션) - 범주형 선택", ([None] + cat_cols))

            try:
                import altair as alt
                enc = {
                    'x': alt.X(f"{x_col}:Q"),
                    'y': alt.Y(f"{y_col}:Q")
                }
                if color_col:
                    chart = alt.Chart(df).mark_point().encode(x=enc['x'], y=enc['y'], color=f"{color_col}:N", tooltip=[x_col, y_col, color_col])
                else:
                    chart = alt.Chart(df).mark_point().encode(x=enc['x'], y=enc['y'], tooltip=[x_col, y_col])
                st.altair_chart(chart.interactive(), use_container_width=True)
            except Exception:
                import matplotlib.pyplot as plt
                fig, ax = plt.subplots()
                ax.scatter(df[x_col], df[y_col], alpha=0.6)
                ax.set_xlabel(x_col)
                ax.set_ylabel(y_col)
                st.pyplot(fig)

    elif chart_type == "상자그림":
        st.subheader("상자그림 (Boxplot)")
        if len(numeric_cols) == 0:
            st.warning("숫자형 컬럼이 없습니다.")
        else:
            val = st.selectbox("값(숫자형) 선택", numeric_cols)
            group = st.selectbox("그룹(옵션) - 범주형 선택", ([None] + cat_cols))

            try:
                import altair as alt
                if group:
                    chart = alt.Chart(df).mark_boxplot().encode(x=f"{group}:N", y=f"{val}:Q")
                else:
                    chart = alt.Chart(df).mark_boxplot().encode(y=f"{val}:Q")
                st.altair_chart(chart, use_container_width=True)
            except Exception:
                import seaborn as sns
                import matplotlib.pyplot as plt
                fig, ax = plt.subplots()
                if group:
                    sns.boxplot(x=df[group], y=df[val], ax=ax)
                else:
                    sns.boxplot(y=df[val], ax=ax)
                st.pyplot(fig)

    # 추가: 데이터 다운로드
    st.sidebar.markdown("---")
    if st.sidebar.button("현재 데이터 CSV로 다운로드"):
        csv = df.to_csv(index=False).encode('utf-8')
        st.sidebar.download_button("다운로드", data=csv, file_name='data_export.csv', mime='text/csv')

    # 간단 도움말
    st.markdown("---")
    st.header("각주")
    st.markdown("- CSV는 첫 행에 헤더가 있어야 잘 동작합니다.")
    st.markdown("- 숫자형/범주형 컬럼이 자동으로 감지됩니다.")

else:
    pass

# 실행 안내
st.sidebar.markdown("---")
st.sidebar.write("실행: 터미널에서 `streamlit run streamlit_app.py`")
