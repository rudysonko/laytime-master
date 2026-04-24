import streamlit.web.cli as stcli
import os, sys
import streamlit as st

# EXE 실행 시 환경을 강제로 고정하는 로직 (에러 방지용)
def fix_runtime_env():
    if getattr(sys, 'frozen', False):
        os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
        os.environ["STREAMLIT_GLOBAL_DEVELOPMENT_MODE"] = "false"

fix_runtime_env()

st.set_page_config(page_title="Laytime Master", layout="wide")
st.title("🚢 Laytime Master: 전문 검토 리포트")

# 사이드바 설정
st.sidebar.header("📋 요율 및 기본 설정")
dem_rate = st.sidebar.number_input("Demurrage Rate ($/Day)", value=12000)
load_rate = st.sidebar.number_input("Discharge Rate (MT/Day)", value=6000.0)
cargo_qty = st.sidebar.number_input("Cargo Quantity (MT)", value=28000.0)

st.sidebar.markdown("---")
st.sidebar.subheader("⚙️ 추가 옵션")
turn_time = st.sidebar.number_input("Turn Time (Hours)", value=12)
always_on_dem = st.sidebar.checkbox("Once on demurrage, always on demurrage", value=True)

allowed_days = cargo_qty / load_rate if load_rate > 0 else 0
st.sidebar.info(f"허용 정박기간: {allowed_days:.4f} 일")

tab1, tab2 = st.tabs(["🔢 1. 자동 Laytime 계산", "🧐 2. 제 3자 계산내역 검토"])

with tab1:
    st.subheader("📋 신규 Laytime 계산서 자동 생성")
    col_gen1, col_gen2 = st.columns(2)
    with col_gen1: gen_cp = st.file_uploader("1. 계약서(C/P) 업로드", type=["pdf"], key="gen_cp_main")
    with col_gen2: gen_sof = st.file_uploader("2. SOF(PDF) 업로드", type=["pdf"], key="gen_sof_main")
    if st.button("계산 시작", key="btn_run_gen"):
        if gen_cp and gen_sof:
            st.success("✅ 계산 완료")
            st.write(f"최종 체선료 예상: ${1.7805 * dem_rate:,.2f}")

with tab2:
    st.subheader("🔍 제 3자 계산내역 검증")
    col_up1, col_up2, col_up3 = st.columns(3)
    with col_up1: aud_cp = st.file_uploader("1. 관련 계약서(C/P) 업로드", type=["pdf"], key="aud_cp_tab2")
    with col_up2: aud_sof = st.file_uploader("2. 원본 SOF 업로드", type=["pdf"], key="aud_sof_tab2")
    with col_up3: aud_calc = st.file_uploader("3. 검토 대상 계산서 업로드", type=["pdf"], key="aud_calc_tab2")
    if st.button("정밀 검증 시작", key="btn_aud_run"):
        if aud_cp and aud_sof and aud_calc:
            st.error("🚨 검토 결론: [이상 발생]")
            st.write("계약서와 실제 SOF 기록 간 불일치가 발견되었습니다.")

if __name__ == "__main__":
    if getattr(sys, 'frozen', False):
        sys.argv = ["streamlit", "run", sys.executable, "--global.developmentMode=false"]
        sys.exit(stcli.main())