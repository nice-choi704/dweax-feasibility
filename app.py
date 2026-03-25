import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np

# ─── Page Config ───
st.set_page_config(
    page_title="DWEAX 타당성 분석 | TeamNubiz",
    page_icon="chart_with_upwards_trend",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── CSS ───
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;600;700;800;900&family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@24,400,0,0&display=swap');
html, body, [class*="st-"], h1, h2, h3, h4, h5, h6, p, span, div, li, a, button, label {
    font-family: 'Noto Sans KR', sans-serif !important;
}
[data-testid="stIconMaterial"], [data-testid="stIconMaterial"] * {
    font-family: 'Material Symbols Rounded' !important;
}
h1 { font-weight: 900 !important; }
h2 { font-weight: 700 !important; }
h3 { font-weight: 600 !important; }
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header[data-testid="stHeader"] { background: transparent !important; }
.stDeployButton {display: none;}
section[data-testid="stSidebar"] { background: #060b16; border-right: 1px solid #1e293b; }
.nav-link {
    display: block; padding: 5px 12px; margin: 2px 0;
    color: #9ca3af; text-decoration: none !important;
    border-radius: 6px; font-size: 0.82rem; transition: all 0.2s ease;
}
.nav-link:hover { color: #00c2a8 !important; background: rgba(0,194,168,0.08); padding-left: 16px; }
.mc {
    background: linear-gradient(135deg, #101828, #1a2540);
    border: 1px solid #1e293b; border-radius: 16px; padding: 24px; text-align: center;
}
.mc-v { font-size: 2rem; font-weight: 900; margin: 8px 0 4px; }
.mc-l { font-size: 0.82rem; color: #9ca3af; }
.mc-sub { font-size: 0.75rem; color: #6b7280; margin-top: 2px; }

/* Hero score card */
.hero-score {
    background: linear-gradient(135deg, #101828 0%, #1a1040 100%);
    border: 1px solid #2d2a5e;
    border-radius: 20px;
    padding: 32px;
    text-align: center;
    margin-bottom: 16px;
}
.hero-score .score-number {
    font-size: 4.5rem;
    font-weight: 900;
    background: linear-gradient(135deg, #00c2a8, #8b5cf6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1.1;
}
.hero-score .score-label {
    font-size: 1rem;
    color: #9ca3af;
    margin-top: 8px;
}
.hero-score .score-badge {
    display: inline-block;
    background: linear-gradient(135deg, #00c2a8, #059669);
    color: #fff;
    font-weight: 700;
    padding: 6px 20px;
    border-radius: 20px;
    margin-top: 12px;
    font-size: 0.9rem;
}

/* SWOT grid */
.swot-box {
    border-radius: 14px;
    padding: 20px;
    min-height: 200px;
    margin-bottom: 12px;
}
.swot-box h4 {
    margin: 0 0 12px 0;
    font-weight: 800 !important;
    font-size: 1rem;
}
.swot-box ul {
    margin: 0; padding-left: 18px;
    font-size: 0.82rem; line-height: 1.7;
}
.swot-s { background: rgba(0, 194, 168, 0.08); border: 1px solid rgba(0, 194, 168, 0.25); }
.swot-w { background: rgba(239, 68, 68, 0.08); border: 1px solid rgba(239, 68, 68, 0.25); }
.swot-o { background: rgba(139, 92, 246, 0.08); border: 1px solid rgba(139, 92, 246, 0.25); }
.swot-t { background: rgba(245, 158, 11, 0.08); border: 1px solid rgba(245, 158, 11, 0.25); }
.swot-s h4 { color: #00c2a8; }
.swot-w h4 { color: #ef4444; }
.swot-o h4 { color: #8b5cf6; }
.swot-t h4 { color: #f59e0b; }

/* Risk badge */
.risk-high { color: #ef4444; font-weight: 700; }
.risk-mid { color: #f59e0b; font-weight: 700; }
.risk-low { color: #22c55e; font-weight: 700; }

/* Roadmap */
.roadmap-step {
    background: linear-gradient(135deg, #101828, #1a2540);
    border: 1px solid #1e293b;
    border-radius: 14px;
    padding: 20px;
    position: relative;
    margin-bottom: 8px;
}
.roadmap-step .step-num {
    display: inline-block;
    background: linear-gradient(135deg, #00c2a8, #8b5cf6);
    color: #fff;
    font-weight: 800;
    width: 28px; height: 28px;
    border-radius: 50%;
    text-align: center;
    line-height: 28px;
    font-size: 0.85rem;
    margin-right: 10px;
}
.roadmap-step .step-title {
    font-weight: 700;
    font-size: 0.95rem;
    color: #e8eaf2;
}
.roadmap-step .step-period {
    font-size: 0.78rem;
    color: #00c2a8;
    margin-top: 4px;
}
.roadmap-step .step-desc {
    font-size: 0.82rem;
    color: #9ca3af;
    margin-top: 8px;
    line-height: 1.6;
}

/* Tab text */
.stTabs [data-baseweb="tab-list"] button [data-testid="stMarkdownContainer"] p {
    font-size: 0.9rem;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# ─── Sidebar ───
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding:1.2rem 0 0.5rem;">
        <div style="font-size:1.5rem; font-weight:900; background:linear-gradient(135deg,#00c2a8,#8b5cf6);
                    -webkit-background-clip:text; -webkit-text-fill-color:transparent; letter-spacing:2px;">NUBIZ</div>
        <div style="font-size:0.72rem; color:#9ca3af; margin-top:4px;">DWEAX Feasibility Analysis</div>
    </div>
    <hr style="border-color:#1e293b;">
    """, unsafe_allow_html=True)

    st.markdown("""
    <a class="nav-link" href="#executive-summary">Executive Summary</a>
    <a class="nav-link" href="#swot">SWOT 분석</a>
    <a class="nav-link" href="#kpi">KPI 대시보드</a>
    <a class="nav-link" href="#market">시장 분석</a>
    <a class="nav-link" href="#risk">리스크 매트릭스</a>
    <a class="nav-link" href="#roadmap">실행 로드맵</a>
    <hr style="border-color:#1e293b;">
    <a class="nav-link" href="https://www.teamnubiz.com" target="_blank">홈</a>
    <a class="nav-link" href="https://www.teamnubiz.com/projects" target="_blank">프로젝트</a>
    <hr style="border-color:#1e293b;">
    <div style="text-align:center; padding:6px 0;">
        <a href="https://teamnubiz.com" target="_blank" style="color:#00c2a8; text-decoration:none; font-size:0.8rem;">teamnubiz.com</a><br>
        <span style="color:#4b5563; font-size:0.7rem;">contact@teamnubiz.com</span>
    </div>
    """, unsafe_allow_html=True)


# ─── Plotly defaults ───
PLOTLY_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Noto Sans KR, sans-serif", color="#e8eaf2"),
    margin=dict(l=40, r=40, t=50, b=40),
)
COLORS = {
    "mint": "#00c2a8",
    "purple": "#8b5cf6",
    "amber": "#f59e0b",
    "red": "#ef4444",
    "blue": "#3b82f6",
    "green": "#22c55e",
    "gray": "#6b7280",
    "white": "#e8eaf2",
}


# ═══════════════════════════════════════════════════════
# TABS
# ═══════════════════════════════════════════════════════

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "Executive Summary",
    "SWOT 분석",
    "KPI 대시보드",
    "시장 분석",
    "리스크 매트릭스",
    "실행 로드맵",
])


# ─────────────────────────────────────────────────
# TAB 1: Executive Summary
# ─────────────────────────────────────────────────
with tab1:
    st.markdown('<div id="executive-summary"></div>', unsafe_allow_html=True)
    st.markdown("## 디윅스 (DWEAX) 타당성 분석")
    st.caption("분석일: 2026-03-25  |  TeamNubiz AI Agent  |  내부 검토용")

    # Hero Score
    c1, c2, c3 = st.columns([1, 1.2, 1])
    with c2:
        st.markdown("""
        <div class="hero-score">
            <div class="score-label">종합 타당성 점수</div>
            <div class="score-number">68</div>
            <div class="score-label">/ 100점</div>
            <div class="score-badge">조건부 추진 (Go with Conditions)</div>
        </div>
        """, unsafe_allow_html=True)

    # Gauge chart
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=68,
        number={"suffix": "점", "font": {"size": 48, "color": "#e8eaf2"}},
        gauge=dict(
            axis=dict(range=[0, 100], tickwidth=1, tickcolor="#4b5563", dtick=20,
                      tickfont=dict(color="#9ca3af", size=12)),
            bar=dict(color="#00c2a8", thickness=0.3),
            bgcolor="rgba(30,41,59,0.5)",
            borderwidth=0,
            steps=[
                dict(range=[0, 50], color="rgba(239,68,68,0.15)"),
                dict(range=[50, 65], color="rgba(245,158,11,0.15)"),
                dict(range=[65, 80], color="rgba(0,194,168,0.15)"),
                dict(range=[80, 100], color="rgba(139,92,246,0.15)"),
            ],
            threshold=dict(line=dict(color="#8b5cf6", width=3), thickness=0.8, value=68),
        ),
    ))
    fig_gauge.update_layout(**PLOTLY_LAYOUT, height=280)
    fig_gauge.add_annotation(x=0.12, y=0.0, text="No-Go", showarrow=False,
                              font=dict(color="#ef4444", size=11))
    fig_gauge.add_annotation(x=0.35, y=0.0, text="Hold", showarrow=False,
                              font=dict(color="#f59e0b", size=11))
    fig_gauge.add_annotation(x=0.65, y=0.0, text="조건부 Go", showarrow=False,
                              font=dict(color="#00c2a8", size=11))
    fig_gauge.add_annotation(x=0.88, y=0.0, text="적극 Go", showarrow=False,
                              font=dict(color="#8b5cf6", size=11))
    st.plotly_chart(fig_gauge, use_container_width=True)

    # Score Breakdown - Radar
    categories = ["기술 역량", "재무 안정성", "시장 적합성", "팀 역량", "성장 잠재력"]
    max_scores = [25, 20, 20, 15, 20]
    actual_scores = [18, 10, 16, 12, 12]
    pct_scores = [a / m * 100 for a, m in zip(actual_scores, max_scores)]

    fig_radar = go.Figure()
    fig_radar.add_trace(go.Scatterpolar(
        r=pct_scores + [pct_scores[0]],
        theta=categories + [categories[0]],
        fill="toself",
        fillcolor="rgba(0,194,168,0.15)",
        line=dict(color="#00c2a8", width=2),
        marker=dict(size=8, color="#00c2a8"),
        name="DWEAX 점수",
    ))
    fig_radar.update_layout(
        **PLOTLY_LAYOUT,
        height=400,
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(visible=True, range=[0, 100], ticksuffix="%",
                            gridcolor="rgba(75,85,99,0.3)", tickfont=dict(size=10, color="#6b7280")),
            angularaxis=dict(gridcolor="rgba(75,85,99,0.3)",
                             tickfont=dict(size=12, color="#e8eaf2")),
        ),
        showlegend=False,
    )

    col_r, col_s = st.columns([1.2, 1])
    with col_r:
        st.markdown("### 영역별 점수 레이더")
        st.plotly_chart(fig_radar, use_container_width=True)
    with col_s:
        st.markdown("### 항목별 점수")
        for cat, mx, ac in zip(categories, max_scores, actual_scores):
            pct = ac / mx
            bar_color = "#00c2a8" if pct >= 0.7 else "#f59e0b" if pct >= 0.5 else "#ef4444"
            st.markdown(f"**{cat}** &nbsp; `{ac}/{mx}`")
            st.progress(pct, text="")

        st.markdown("---")
        st.markdown("""
        | 구간 | 판정 |
        |------|------|
        | 80점 이상 | 적극 추진 (Go) |
        | 65~79점 | **조건부 추진** |
        | 50~64점 | 보류 (Hold) |
        | 50점 미만 | 비추진 (No-Go) |
        """)

    # Key metrics cards
    st.markdown("---")
    st.markdown("### 핵심 지표")
    m1, m2, m3, m4, m5 = st.columns(5)
    with m1:
        st.markdown('<div class="mc"><div class="mc-l">연매출 (2024)</div><div class="mc-v" style="color:#00c2a8;">32.1억</div><div class="mc-sub">용역매출 100%</div></div>', unsafe_allow_html=True)
    with m2:
        st.markdown('<div class="mc"><div class="mc-l">상시근로자</div><div class="mc-v" style="color:#8b5cf6;">36명</div><div class="mc-sub">기술직 23 / 기능직 11 / 사무직 2</div></div>', unsafe_allow_html=True)
    with m3:
        st.markdown('<div class="mc"><div class="mc-l">특허 보유</div><div class="mc-v" style="color:#f59e0b;">5+1건</div><div class="mc-sub">등록 5건 + 출원 1건</div></div>', unsafe_allow_html=True)
    with m4:
        st.markdown('<div class="mc"><div class="mc-l">수주잔고</div><div class="mc-v" style="color:#3b82f6;">38.7억</div><div class="mc-sub">2025년 8월 기준</div></div>', unsafe_allow_html=True)
    with m5:
        st.markdown('<div class="mc"><div class="mc-l">정부사업 신청</div><div class="mc-v" style="color:#22c55e;">7건+</div><div class="mc-sub">동시 진행</div></div>', unsafe_allow_html=True)

    # Executive Summary text
    st.markdown("---")
    st.markdown("### 종합 요약")
    st.info(
        "디윅스(DWEAX)는 솔트룩스 핵심 인력이 2022년 독립 창업한 AI/NLP 전문기업으로, "
        "자체 sLLM, 지식그래프 RAG, 온톨로지, xAI 등 차세대 AI 기술 스택을 보유하고 있습니다. "
        "기술 방향성(에이전틱 AI, xAI, GraphRAG)은 2026년 시장 트렌드와 높은 정합성을 보이나, "
        "구조적 적자, 기술 실증 부재, IP 리스크 등이 공존합니다. "
        "**종합 68점 / 조건부 추진(Go with conditions)**을 권고하며, "
        "기술 실사(PoC)와 소규모 파일럿을 선행 조건으로 제시합니다."
    )

    col_pro, col_con = st.columns(2)
    with col_pro:
        st.markdown("#### 핵심 강점")
        st.markdown("""
        - 에이전틱 AI / xAI / GraphRAG 기술 방향성
        - 창업 2.5년 만에 연매출 32억 달성
        - 대표/CTO 솔트룩스 16년 경력
        - 특허 5건 + 우수특허 대상 수상
        - 위서치 플랫폼 출시 (2025.12)
        - 프리A 투자 유치 + 퍼스트펭귄 선정
        """)
    with col_con:
        st.markdown("#### 핵심 리스크")
        st.markdown("""
        - 매출 32억 < 인건비 35억 (구조적 적자)
        - 기술 상용화 실적 0건
        - 36명으로 7건+ 동시 수행 불가
        - 솔트룩스 IP 분쟁 가능성
        - 용역매출 100% 의존 (자체 제품 0)
        - 2026년 142억 매출 목표 과도
        """)


# ─────────────────────────────────────────────────
# TAB 2: SWOT
# ─────────────────────────────────────────────────
with tab2:
    st.markdown('<div id="swot"></div>', unsafe_allow_html=True)
    st.markdown("## SWOT 분석")
    st.caption("디윅스(DWEAX) 내부 역량 및 외부 환경 분석")

    s_col, w_col = st.columns(2)
    with s_col:
        st.markdown("""
        <div class="swot-box swot-s">
            <h4>S - Strengths (강점)</h4>
            <ul>
                <li>자체 sLLM, 지식그래프 RAG, 온톨로지, xAI, 멀티에이전트 등 수직통합형 기술</li>
                <li>대표/CTO 솔트룩스 16년, 엑소브레인 프로젝트 참여</li>
                <li>창업 2.5년 연매출 32억 (연평균 100%+ 성장)</li>
                <li>특허 등록 5건 + 출원 1건, 우수특허 대상 수상</li>
                <li>2026년 핵심 트렌드 (에이전틱AI/xAI/GraphRAG) 정합성</li>
                <li>위서치 플랫폼 출시 (용역 -> 솔루션 전환 시작)</li>
                <li>프리A 투자 유치, 퍼스트펭귄 선정 (최대 40억 보증)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    with w_col:
        st.markdown("""
        <div class="swot-box swot-w">
            <h4>W - Weaknesses (약점)</h4>
            <ul>
                <li>구조적 적자: 매출 32억 < 운전자금 40억 (인건비 35억)</li>
                <li>용역매출 100% 의존, 자체 제품/SaaS 매출 0원</li>
                <li>기술 실증 부재: R&D 수행 0건, 상용화 0건</li>
                <li>36명으로 7건+ 사업 동시 수행 불가 (리소스 과부하)</li>
                <li>4개 이상 이질적 도메인 동시 진출 (포커스 부재)</li>
                <li>차입금 9.83억, 미확정 투자 20억 포함한 자금계획</li>
                <li>대표이사 80.9% 지분 집중 (견제 기능 부재)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    o_col, t_col = st.columns(2)
    with o_col:
        st.markdown("""
        <div class="swot-box swot-o">
            <h4>O - Opportunities (기회)</h4>
            <ul>
                <li>에이전틱 AI 시장: CAGR 40~44%, 2034년 1,990억 달러</li>
                <li>정부 AI 예산 2026년 10.1조원 (전년 대비 211% 증가)</li>
                <li>sLLM 시장 CAGR 17.8%, 온디바이스 AI 시장 2032년 700억 달러</li>
                <li>xAI 규제 수요: 의료/금융/공공 AI 투명성 의무화</li>
                <li>GraphRAG 표준화 트렌드 (온톨로지 역량과 직접 연결)</li>
                <li>4사 MOU 체결 (시선AI/대보DX/클라비)</li>
                <li>화순전남대병원 AI 의료진단 협력</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    with t_col:
        st.markdown("""
        <div class="swot-box swot-t">
            <h4>T - Threats (위협)</h4>
            <ul>
                <li>솔트룩스(24년, 상장), 업스테이지(투자 1,400억+), 뤼튼(MAU 600만)</li>
                <li>솔트룩스와 기술 영역 거의 동일 -> IP 분쟁 가능성</li>
                <li>정부사업 미선정 시 현금흐름 급변</li>
                <li>에이전틱 AI 도입장벽: 고객사 데이터/프로세스 준비도</li>
                <li>2026년 142억 매출목표 (4.4배 성장 필요)</li>
                <li>핵심 인력 이탈 시 기술 공백</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    # SWOT Positioning Chart
    st.markdown("---")
    st.markdown("### SWOT 영향도 매핑")

    swot_items = pd.DataFrame({
        "항목": [
            "AI 기술 스택", "핵심 인력 경력", "성장 궤적", "특허 포트폴리오",
            "구조적 적자", "기술 실증 부재", "리소스 과부하", "용역 100% 의존",
            "에이전틱AI 시장", "정부 AI 예산", "xAI 규제 수요",
            "경쟁사 압도적 우위", "IP 분쟁 가능성", "매출 목표 과도",
        ],
        "영향도": [9, 8, 7, 6, 9, 8, 7, 8, 10, 9, 7, 9, 8, 7],
        "확신도": [7, 9, 8, 8, 9, 9, 8, 10, 8, 9, 7, 8, 6, 7],
        "분류": ["S", "S", "S", "S", "W", "W", "W", "W", "O", "O", "O", "T", "T", "T"],
    })

    color_map = {"S": "#00c2a8", "W": "#ef4444", "O": "#8b5cf6", "T": "#f59e0b"}
    fig_swot = px.scatter(
        swot_items, x="확신도", y="영향도", color="분류",
        text="항목", size="영향도",
        color_discrete_map=color_map,
        labels={"확신도": "확신도 (Certainty)", "영향도": "영향도 (Impact)"},
    )
    fig_swot.update_traces(textposition="top center", textfont=dict(size=11))
    fig_swot.update_layout(
        **PLOTLY_LAYOUT, height=480,
        xaxis=dict(gridcolor="rgba(75,85,99,0.2)", range=[4, 11]),
        yaxis=dict(gridcolor="rgba(75,85,99,0.2)", range=[4, 11]),
        legend=dict(title="", orientation="h", y=1.08, x=0.5, xanchor="center"),
    )
    st.plotly_chart(fig_swot, use_container_width=True)


# ─────────────────────────────────────────────────
# TAB 3: KPI Dashboard
# ─────────────────────────────────────────────────
with tab3:
    st.markdown('<div id="kpi"></div>', unsafe_allow_html=True)
    st.markdown("## KPI 대시보드")

    # Top metric cards
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown('<div class="mc"><div class="mc-l">매출 성장률 (YoY)</div><div class="mc-v" style="color:#f59e0b;">+16.3%</div><div class="mc-sub">업계 평균 30~50% 대비 저조</div></div>', unsafe_allow_html=True)
    with k2:
        st.markdown('<div class="mc"><div class="mc-l">1인당 매출</div><div class="mc-v" style="color:#ef4444;">8,917만</div><div class="mc-sub">업계 평균 1~1.5억 대비 미달</div></div>', unsafe_allow_html=True)
    with k3:
        st.markdown('<div class="mc"><div class="mc-l">인건비/매출 비율</div><div class="mc-v" style="color:#ef4444;">91.4%</div><div class="mc-sub">건전 수준: 60~70%</div></div>', unsafe_allow_html=True)
    with k4:
        st.markdown('<div class="mc"><div class="mc-l">R&D 인력 비율</div><div class="mc-v" style="color:#00c2a8;">63.9%</div><div class="mc-sub">23명 / 36명 (적정)</div></div>', unsafe_allow_html=True)

    st.markdown("")

    # Revenue trend chart
    st.markdown("### 매출 추이 및 전망")
    years = ["2022(H2)", "2023", "2024", "2025(1~8월)", "2025 목표", "2026 목표"]
    revenues = [7.85, 27.61, 32.10, 19.63, 60.0, 142.0]
    colors_rev = ["#00c2a8", "#00c2a8", "#00c2a8", "#f59e0b", "#8b5cf6", "#8b5cf6"]
    patterns = ["", "", "", "", "/", "/"]

    fig_rev = go.Figure()
    # Actual
    fig_rev.add_trace(go.Bar(
        x=years[:4], y=revenues[:4],
        marker_color=["#00c2a8", "#00c2a8", "#00c2a8", "#f59e0b"],
        name="실적",
        text=[f"{v}억" for v in revenues[:4]],
        textposition="outside",
        textfont=dict(size=13, color="#e8eaf2"),
    ))
    # Targets
    fig_rev.add_trace(go.Bar(
        x=years[4:], y=revenues[4:],
        marker_color=["rgba(139,92,246,0.4)", "rgba(139,92,246,0.4)"],
        marker_line=dict(color="#8b5cf6", width=2),
        name="목표",
        text=[f"{v}억" for v in revenues[4:]],
        textposition="outside",
        textfont=dict(size=13, color="#e8eaf2"),
    ))
    # BEP line
    fig_rev.add_hline(y=45, line_dash="dash", line_color="#ef4444", line_width=1,
                       annotation_text="손익분기점 ~45억", annotation_position="top right",
                       annotation_font=dict(color="#ef4444", size=11))
    fig_rev.update_layout(
        **PLOTLY_LAYOUT, height=420, showlegend=True,
        legend=dict(orientation="h", y=1.08, x=0.5, xanchor="center"),
        xaxis=dict(gridcolor="rgba(75,85,99,0.2)"),
        yaxis=dict(title="매출액 (억원)", gridcolor="rgba(75,85,99,0.2)"),
        bargap=0.3,
    )
    st.plotly_chart(fig_rev, use_container_width=True)

    # Growth rate chart
    col_gr, col_fin = st.columns(2)
    with col_gr:
        st.markdown("### 연도별 성장률")
        growth_years = ["2023", "2024", "2025(연환산)"]
        growth_rates = [251.7, 16.3, -8.4]
        growth_colors = ["#00c2a8" if g > 0 else "#ef4444" for g in growth_rates]
        fig_growth = go.Figure(go.Bar(
            x=growth_years, y=growth_rates,
            marker_color=growth_colors,
            text=[f"{g:+.1f}%" for g in growth_rates],
            textposition="outside",
            textfont=dict(size=13, color="#e8eaf2"),
        ))
        fig_growth.add_hline(y=0, line_color="#4b5563", line_width=1)
        fig_growth.update_layout(**PLOTLY_LAYOUT, height=350,
                                  yaxis=dict(title="성장률 (%)", gridcolor="rgba(75,85,99,0.2)"),
                                  xaxis=dict(gridcolor="rgba(75,85,99,0.2)"))
        st.plotly_chart(fig_growth, use_container_width=True)

    with col_fin:
        st.markdown("### 비용 구조 (연간)")
        cost_labels = ["인건비", "임차료", "광고비", "기타"]
        cost_values = [35, 1.5, 0.5, 3]
        fig_cost = go.Figure(go.Pie(
            labels=cost_labels, values=cost_values,
            hole=0.55,
            marker=dict(colors=["#ef4444", "#f59e0b", "#8b5cf6", "#6b7280"]),
            textinfo="label+percent",
            textfont=dict(size=12, color="#e8eaf2"),
        ))
        fig_cost.update_layout(**PLOTLY_LAYOUT, height=350, showlegend=False)
        fig_cost.add_annotation(text="운전자금<br><b>40억/년</b>", x=0.5, y=0.5,
                                 font=dict(size=14, color="#e8eaf2"), showarrow=False)
        st.plotly_chart(fig_cost, use_container_width=True)

    # KPI Table
    st.markdown("### KPI 상세")
    kpi_data = pd.DataFrame({
        "KPI": [
            "매출 성장률 (YoY)", "1인당 매출", "인건비/매출 비율",
            "수주잔고", "특허 보유", "R&D 인력 비율",
            "기술상용화 실적", "부채비율",
        ],
        "현재 수치": [
            "+16.3%", "8,917만원", "91.4%",
            "38.74억원", "등록5+출원1", "63.9%",
            "0건", "196.6%",
        ],
        "벤치마크": [
            "AI 스타트업 30~50%", "SI/용역 1~1.5억", "건전 60~70%",
            "-", "동종 1~3건", "AI기업 50~70%",
            "-", "스타트업 200% 이내",
        ],
        "평가": [
            "경고", "미달", "위험",
            "양호", "우수", "적정",
            "심각", "경계",
        ],
    })
    st.dataframe(kpi_data, use_container_width=True, hide_index=True)

    # Debt breakdown
    st.markdown("### 차입금 구성")
    debt_labels = ["하나은행", "중진공", "기업은행", "강남구청"]
    debt_values = [5.0, 2.83, 1.0, 1.0]
    fig_debt = go.Figure(go.Bar(
        x=debt_labels, y=debt_values,
        marker_color=["#3b82f6", "#8b5cf6", "#00c2a8", "#f59e0b"],
        text=[f"{v}억" for v in debt_values],
        textposition="outside",
        textfont=dict(size=13, color="#e8eaf2"),
    ))
    fig_debt.update_layout(**PLOTLY_LAYOUT, height=300,
                            yaxis=dict(title="억원", gridcolor="rgba(75,85,99,0.2)"),
                            xaxis=dict(gridcolor="rgba(75,85,99,0.2)"))
    fig_debt.add_annotation(text="총 차입금 9.83억원 / 자본금 5억원", xref="paper", yref="paper",
                             x=0.5, y=1.05, showarrow=False,
                             font=dict(color="#9ca3af", size=12))
    st.plotly_chart(fig_debt, use_container_width=True)


# ─────────────────────────────────────────────────
# TAB 4: Market Analysis
# ─────────────────────────────────────────────────
with tab4:
    st.markdown('<div id="market"></div>', unsafe_allow_html=True)
    st.markdown("## 시장 분석")

    # Market size cards
    st.markdown("### 관련 시장 규모")
    mk1, mk2, mk3, mk4 = st.columns(4)
    with mk1:
        st.markdown('<div class="mc"><div class="mc-l">한국 AI 시장 (2026)</div><div class="mc-v" style="color:#00c2a8;">6.4조</div><div class="mc-sub">전년비 25% 증가</div></div>', unsafe_allow_html=True)
    with mk2:
        st.markdown('<div class="mc"><div class="mc-l">에이전틱 AI (2025)</div><div class="mc-v" style="color:#8b5cf6;">$72.9B</div><div class="mc-sub">CAGR 40~44%</div></div>', unsafe_allow_html=True)
    with mk3:
        st.markdown('<div class="mc"><div class="mc-l">sLLM 시장 (2029)</div><div class="mc-v" style="color:#f59e0b;">$171.8B</div><div class="mc-sub">CAGR 17.8%</div></div>', unsafe_allow_html=True)
    with mk4:
        st.markdown('<div class="mc"><div class="mc-l">xAI 시장 (2030)</div><div class="mc-v" style="color:#3b82f6;">$210B+</div><div class="mc-sub">CAGR 18~20%</div></div>', unsafe_allow_html=True)

    st.markdown("")

    # Korean AI market growth
    col_mkt1, col_mkt2 = st.columns(2)
    with col_mkt1:
        st.markdown("### 한국 AI 산업 규모 추이")
        kr_years = ["2025", "2026", "2027"]
        kr_values = [3.44, 6.42, 4.46]
        fig_kr = go.Figure(go.Bar(
            x=kr_years, y=kr_values,
            marker_color=["#00c2a8", "#8b5cf6", "#00c2a8"],
            text=[f"{v}조원" for v in kr_values],
            textposition="outside",
            textfont=dict(size=13, color="#e8eaf2"),
        ))
        fig_kr.update_layout(**PLOTLY_LAYOUT, height=350,
                              yaxis=dict(title="조원", gridcolor="rgba(75,85,99,0.2)"),
                              xaxis=dict(gridcolor="rgba(75,85,99,0.2)"))
        st.plotly_chart(fig_kr, use_container_width=True)

    with col_mkt2:
        st.markdown("### 정부 AI 예산 (2026)")
        gov_labels = ["과기정통부 AI", "AI 컴퓨팅 인프라", "중기부 AI", "기타"]
        gov_values = [5.1, 2.1, 0.8, 2.1]
        fig_gov = go.Figure(go.Pie(
            labels=gov_labels, values=gov_values,
            hole=0.5,
            marker=dict(colors=["#00c2a8", "#8b5cf6", "#f59e0b", "#6b7280"]),
            textinfo="label+percent",
            textfont=dict(size=11, color="#e8eaf2"),
        ))
        fig_gov.update_layout(**PLOTLY_LAYOUT, height=350, showlegend=False)
        fig_gov.add_annotation(text="총 AI 예산<br><b>10.1조원</b>", x=0.5, y=0.5,
                                font=dict(size=14, color="#e8eaf2"), showarrow=False)
        st.plotly_chart(fig_gov, use_container_width=True)

    # Competitor comparison
    st.markdown("---")
    st.markdown("### 경쟁사 비교")

    competitors = ["솔트룩스", "업스테이지", "마음AI", "뤼튼", "디윅스"]
    comp_revenue = [459, 139, 102, 30.7, 32]
    comp_employees = [200, 100, 80, 50, 36]  # approx
    comp_colors = ["#6b7280", "#6b7280", "#6b7280", "#6b7280", "#00c2a8"]

    fig_comp = go.Figure()
    fig_comp.add_trace(go.Bar(
        x=competitors, y=comp_revenue,
        marker_color=comp_colors,
        text=[f"{v}억" for v in comp_revenue],
        textposition="outside",
        textfont=dict(size=12, color="#e8eaf2"),
        name="매출 (억원)",
    ))
    fig_comp.update_layout(
        **PLOTLY_LAYOUT, height=400,
        yaxis=dict(title="매출액 (억원, 2024)", gridcolor="rgba(75,85,99,0.2)"),
        xaxis=dict(gridcolor="rgba(75,85,99,0.2)"),
        showlegend=False,
    )
    st.plotly_chart(fig_comp, use_container_width=True)

    # Competitor detail table
    comp_df = pd.DataFrame({
        "기업": ["솔트룩스", "업스테이지", "뤼튼", "마음AI", "디윅스"],
        "매출(2024)": ["~459억", "~139억", "~30.7억", "~102억", "~32억"],
        "주력 기술": [
            "LLM 루시아, AI에이전트, 지식그래프",
            "LLM 솔라, 문서 AI",
            "생성형 AI 포털, 캐릭터챗",
            "음성AI, AI아바타, AI콜센터",
            "sLLM, 에이전틱AI, xAI, 온톨로지",
        ],
        "투자/가치": [
            "코스닥 ~1,500억",
            "기업가치 7,400억~1.3조",
            "기업가치 3,400억",
            "코스닥 상장",
            "프리A 투자",
        ],
        "특징": [
            "24년 업력, 디윅스 인력 출신 모기업",
            "허깅페이스 1위, IPO 추진",
            "MAU 600만, B2C 중심",
            "피지컬 AI 확장, 적자",
            "창업 2.5년, 위서치 출시",
        ],
    })
    st.dataframe(comp_df, use_container_width=True, hide_index=True)

    # Technology trend alignment
    st.markdown("---")
    st.markdown("### 기술 트렌드 부합도")

    trends = ["에이전틱 AI", "GraphRAG", "xAI 규제", "sLLM 온디바이스", "멀티모달 AI"]
    alignment = [90, 88, 85, 65, 55]
    fig_trend = go.Figure(go.Bar(
        x=alignment, y=trends,
        orientation="h",
        marker_color=["#00c2a8" if v >= 80 else "#f59e0b" if v >= 60 else "#ef4444" for v in alignment],
        text=[f"{v}%" for v in alignment],
        textposition="inside",
        textfont=dict(size=13, color="#fff"),
    ))
    fig_trend.update_layout(**PLOTLY_LAYOUT, height=300,
                             xaxis=dict(title="부합도 (%)", range=[0, 100],
                                        gridcolor="rgba(75,85,99,0.2)"),
                             yaxis=dict(gridcolor="rgba(75,85,99,0.2)"))
    st.plotly_chart(fig_trend, use_container_width=True)

    # Policy highlights
    st.markdown("### 주요 정책 동향")
    st.markdown("""
    | 정책/사업 | 예산 규모 | 디윅스 관련성 |
    |----------|----------|-------------|
    | 2026년 정부 AI 예산 총액 | **10.1조원** (전년 대비 211% 증가) | 직접 대상 |
    | 과기정통부 AI 투자 | 5.1조원 | AI 혁신기술/인재, AI 확산 |
    | 중기부 AI 예산 | 7,992억원 | AX혁신 R&D, 초격차 스타트업 |
    | AI 컴퓨팅 인프라 | 2.1조원 | GPU 인프라 활용 가능 |
    | AX혁신기업 R&D | 과제당 최대 8억원 | 디윅스 직접 신청 과제 |
    """)


# ─────────────────────────────────────────────────
# TAB 5: Risk Matrix
# ─────────────────────────────────────────────────
with tab5:
    st.markdown('<div id="risk"></div>', unsafe_allow_html=True)
    st.markdown("## 리스크 매트릭스")

    # Risk bubble chart
    risk_data = pd.DataFrame({
        "리스크": [
            "재무 위기\n프로젝트 중단",
            "인력 분산\n납기 지연",
            "솔트룩스\nIP 분쟁",
            "기술 실체\n부족",
            "도메인\n전문성 부족",
            "매출 목표\n미달",
            "핵심 인력\n이탈",
            "정부사업\n미선정",
            "대외비\n자료 유출",
        ],
        "발생확률": [40, 60, 35, 45, 55, 60, 20, 40, 15],
        "영향도": [90, 85, 90, 65, 60, 65, 80, 60, 55],
        "등급": ["고위험", "고위험", "고위험", "중위험", "중위험", "중위험", "중위험", "중위험", "저위험"],
    })
    risk_data["크기"] = risk_data["발생확률"] * risk_data["영향도"] / 50

    color_risk = {"고위험": "#ef4444", "중위험": "#f59e0b", "저위험": "#22c55e"}

    fig_risk = px.scatter(
        risk_data, x="발생확률", y="영향도",
        size="크기", color="등급",
        text="리스크",
        color_discrete_map=color_risk,
        size_max=50,
        labels={"발생확률": "발생 확률 (%)", "영향도": "영향도 (Impact)"},
    )
    fig_risk.update_traces(textposition="top center", textfont=dict(size=10))
    fig_risk.update_layout(
        **PLOTLY_LAYOUT, height=550,
        xaxis=dict(range=[0, 80], gridcolor="rgba(75,85,99,0.2)", dtick=10),
        yaxis=dict(range=[40, 100], gridcolor="rgba(75,85,99,0.2)", dtick=10),
        legend=dict(title="위험 등급", orientation="h", y=1.08, x=0.5, xanchor="center"),
    )
    # Add quadrant backgrounds
    fig_risk.add_shape(type="rect", x0=40, y0=70, x1=80, y1=100,
                        fillcolor="rgba(239,68,68,0.06)", line_width=0)
    fig_risk.add_shape(type="rect", x0=0, y0=70, x1=40, y1=100,
                        fillcolor="rgba(245,158,11,0.06)", line_width=0)
    fig_risk.add_shape(type="rect", x0=40, y0=40, x1=80, y1=70,
                        fillcolor="rgba(245,158,11,0.06)", line_width=0)
    fig_risk.add_shape(type="rect", x0=0, y0=40, x1=40, y1=70,
                        fillcolor="rgba(34,197,94,0.06)", line_width=0)
    st.plotly_chart(fig_risk, use_container_width=True)

    # Risk detail table
    st.markdown("### 리스크 상세 및 대응 방안")

    risk_detail = pd.DataFrame({
        "리스크 항목": [
            "재무 위기로 프로젝트 중단",
            "인력 분산으로 납기 지연",
            "솔트룩스 IP 분쟁",
            "기술 실체 부족",
            "도메인 전문성 부족",
            "매출 목표 미달",
            "핵심 인력 이탈",
            "정부사업 미선정",
            "대외비 자료 유출",
        ],
        "발생확률": ["40%", "60%", "35%", "45%", "55%", "60%", "20%", "40%", "15%"],
        "영향도": ["높음", "높음", "높음", "중간", "중간", "중간", "높음", "중간", "중간"],
        "종합등급": ["고위험", "고위험", "고위험", "중위험", "중위험", "중위험", "중위험", "중위험", "저위험"],
        "대응 방안": [
            "마일스톤 기반 대금 지급, 선금 최소화, 분기별 재무 현황 공유",
            "전담인력 지정(계약서 명기), 교체 시 사전 승인, 위약금 조항",
            "IP 무결성 보증 조항, 제3자 침해 없음 확약서",
            "협력 전 기술 실사(PoC) 필수, sLLM/RAG/에이전트 직접 확인",
            "협력 범위 단일 도메인 한정, 도메인은 TeamNubiz 주도",
            "장기 계약보다 단기 PoC 우선, 경영 상황 정기 모니터링",
            "핵심 인력 참여 보장, 기술 이전/문서화 의무",
            "정부사업 연계 협력은 선정 확정 후 착수",
            "NDA 우선 체결, 자료 접근 제한, 유출 시 손배 조항",
        ],
    })
    st.dataframe(risk_detail, use_container_width=True, hide_index=True)


# ─────────────────────────────────────────────────
# TAB 6: Roadmap
# ─────────────────────────────────────────────────
with tab6:
    st.markdown('<div id="roadmap"></div>', unsafe_allow_html=True)
    st.markdown("## 실행 로드맵")
    st.caption("단계별 검증을 통한 점진적 협력 확대 전략")

    # Timeline Gantt chart
    roadmap_df = pd.DataFrame([
        dict(Task="0단계: NDA 체결", Start="2026-04-01", Finish="2026-04-30", Phase="준비"),
        dict(Task="1단계: 기술 실사", Start="2026-04-15", Finish="2026-05-31", Phase="검증"),
        dict(Task="2단계: PoC", Start="2026-05-15", Finish="2026-07-31", Phase="검증"),
        dict(Task="3단계: 파일럿", Start="2026-08-01", Finish="2026-12-31", Phase="실행"),
        dict(Task="4단계: 전략 제휴", Start="2027-01-01", Finish="2027-06-30", Phase="확대"),
    ])

    phase_colors = {"준비": "#6b7280", "검증": "#00c2a8", "실행": "#8b5cf6", "확대": "#f59e0b"}

    fig_gantt = px.timeline(
        roadmap_df, x_start="Start", x_end="Finish", y="Task", color="Phase",
        color_discrete_map=phase_colors,
    )
    fig_gantt.update_yaxes(autorange="reversed")
    fig_gantt.update_layout(
        **PLOTLY_LAYOUT, height=350,
        xaxis=dict(title="", gridcolor="rgba(75,85,99,0.2)"),
        yaxis=dict(title=""),
        legend=dict(title="", orientation="h", y=1.12, x=0.5, xanchor="center"),
    )
    st.plotly_chart(fig_gantt, use_container_width=True)

    # Detailed roadmap cards
    st.markdown("---")

    steps = [
        {
            "num": "0",
            "title": "NDA 체결",
            "period": "2026년 4월",
            "budget": "-",
            "desc": "상호 NDA 체결, 대외비 자료 교환 범위 합의",
            "success": "NDA 서명 완료",
        },
        {
            "num": "1",
            "title": "기술 실사 (Due Diligence)",
            "period": "2026년 4~5월",
            "budget": "내부 비용",
            "desc": "CTO(안철희) 직접 미팅, sLLM 벤치마크(KoBEST/KLUE), RAG 엔진 정확도/속도 테스트, 위서치 플랫폼 실사용 데모, 에이전트 시스템 실동작 검증",
            "success": "기술 수준 정량 평가 완료, 합격 기준 충족",
        },
        {
            "num": "2",
            "title": "소규모 PoC (Proof of Concept)",
            "period": "2026년 5~7월",
            "budget": "3,000~5,000만원",
            "desc": "단일 도메인(의료기기 AI 또는 연구지원 AI)에 한정된 소규모 공동 프로젝트 수행. 실제 협업 역량, 납기 준수, 결과물 품질 검증",
            "success": "납기 준수, 결과물 품질 70점 이상",
        },
        {
            "num": "3",
            "title": "파일럿 프로젝트",
            "period": "2026년 8~12월",
            "budget": "1~3억원",
            "desc": "PoC 성공 시 정부과제 공동 신청 또는 파일럿 규모 프로젝트 수행",
            "success": "실사용 가능한 프로토타입 완성",
        },
        {
            "num": "4",
            "title": "전략적 제휴",
            "period": "2027년 상반기",
            "budget": "사업 규모에 따라",
            "desc": "MOU 체결, 공동 사업 구조 확정, 정부과제 공동 컨소시엄 구성, 기술 라이선싱 또는 공동 개발 계약",
            "success": "매출 발생, 시장 반응 확인",
        },
    ]

    for step in steps:
        st.markdown(f"""
        <div class="roadmap-step">
            <span class="step-num">{step["num"]}</span>
            <span class="step-title">{step["title"]}</span>
            <div class="step-period">{step["period"]}  |  예산: {step["budget"]}</div>
            <div class="step-desc">{step["desc"]}</div>
            <div style="margin-top:8px; font-size:0.78rem;">
                <span style="color:#00c2a8; font-weight:600;">성공 기준:</span>
                <span style="color:#e8eaf2;">{step["success"]}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Contract must-haves
    st.markdown("---")
    st.markdown("### 계약 시 필수 조건")
    contract_items = [
        ("전담인력 배정 보장", "성명/직급/역할 계약서 명기, 교체 시 사전 서면 승인"),
        ("타 과제 인력 중복 금지", "본 과제 전담인력이 타 정부과제에 중복 기재 불가 확약"),
        ("IP 귀속 및 보증", "공동 개발 IP 귀속 명확화, 제3자(솔트룩스) 침해 없음 보증"),
        ("마일스톤 기반 대금 지급", "선금 10~20%, 중간/최종 검수 후 지급"),
        ("사업 중단 시 보호", "기개발 결과물 인도 의무, 소스코드/학습데이터 에스크로"),
        ("비밀유지 및 자료 관리", "NDA, 접근 권한 제한, 유출 시 손해배상"),
        ("경업 금지", "협력 기간 중 동일 도메인 경쟁사 유사 프로젝트 수행 제한"),
    ]

    for title, desc in contract_items:
        st.markdown(f"- **{title}**: {desc}")

    # Synergy areas
    st.markdown("---")
    st.markdown("### TeamNubiz 시너지 가능 영역")
    synergy_df = pd.DataFrame({
        "디윅스 역량": [
            "에이전틱 AI / 멀티에이전트",
            "xAI / 설명 가능한 AI",
            "sLLM 자체 보유",
            "심리상담 AI / 디지털치료제",
            "온톨로지 / 지식그래프",
            "NLP / 감정분석",
            "정부 R&D 수주 경험",
        ],
        "협력 가능성": [
            "NuBI Orchestrator와 기술 교류, 공동 에이전트 개발",
            "의료기기 인허가 AI 판단 근거 설명 -> 공동 개발",
            "의료 특화 sLLM 파인튜닝 공동 개발",
            "의료기기 DTx 영역 진출 시 핵심 파트너",
            "의료 데이터 지식 구조화, 특허 분석",
            "환자 상담 데이터 분석, 임상 보조 도구",
            "공동 정부과제 신청 (AX, GovTech 등)",
        ],
    })
    st.dataframe(synergy_df, use_container_width=True, hide_index=True)

    # Final conclusion
    st.markdown("---")
    st.markdown("### 최종 결론")
    st.success(
        "**종합 타당성 점수 68점/100점 -- 조건부 추진 (Go with conditions)**\n\n"
        "핵심 선행 조건 3가지:\n"
        "1. 기술 실사(PoC) 선행 -- sLLM, RAG, 에이전트 실제 수준 정량 검증\n"
        "2. 소규모부터 단계적 확대 -- 3,000~5,000만원 PoC로 협업 역량 검증\n"
        "3. 계약적 보호장치 확보 -- IP 보증, 전담인력, 마일스톤 지급, 결과물 에스크로"
    )
