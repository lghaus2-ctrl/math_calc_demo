"""
Демо: математический калькулятор с обработкой файла.
Формула: result = A × B × C × X  (где X — из файла, A/B/C — константы)
"""

import math
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Математический калькулятор", page_icon="🔢", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

/* ── Reset & dark base ── */
html, body, [class*="css"], [data-testid="stAppViewContainer"],
[data-testid="stMain"], .main, section.main {
    font-family: 'Inter', sans-serif !important;
    background-color: #0D1117 !important;
    color: #E2E8F0 !important;
}
[data-testid="stHeader"], [data-testid="stToolbar"] { background: transparent !important; }
[data-testid="stSidebar"] { background: #161B22 !important; }
.block-container { padding-top: 1.8rem !important; padding-bottom: 2rem !important; max-width: 1160px; }
#MainMenu, footer, header { visibility: hidden; }

/* ── Header ── */
.app-header {
    background: linear-gradient(135deg, #0D1117 0%, #1a1f2e 40%, #1e2d4a 100%);
    border: 1px solid #30363D;
    border-radius: 20px;
    padding: 30px 40px;
    margin-bottom: 24px;
    display: flex;
    align-items: center;
    gap: 20px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.4);
    position: relative;
    overflow: hidden;
}
.app-header::before {
    content: '';
    position: absolute; top: -50px; right: -30px;
    width: 220px; height: 220px;
    background: radial-gradient(circle, rgba(56,139,253,0.12) 0%, transparent 70%);
    border-radius: 50%;
}
.app-header::after {
    content: '';
    position: absolute; bottom: -50px; left: 30%;
    width: 180px; height: 180px;
    background: radial-gradient(circle, rgba(139,92,246,0.08) 0%, transparent 70%);
    border-radius: 50%;
}
.hdr-icon { font-size: 44px; line-height: 1; filter: drop-shadow(0 0 12px rgba(56,139,253,0.5)); z-index:1; }
.hdr-text h1 {
    font-size: 24px; font-weight: 800; color: #F0F6FC;
    margin: 0 0 6px; letter-spacing: -0.4px; z-index:1;
}
.hdr-text p { font-size: 13px; color: #7D8590; margin: 0; z-index:1; }
.hdr-badge {
    margin-left: auto;
    background: rgba(56,139,253,0.15);
    border: 1px solid rgba(56,139,253,0.3);
    color: #58A6FF;
    border-radius: 24px;
    padding: 7px 16px;
    font-size: 12px; font-weight: 700; letter-spacing: 0.06em;
    z-index: 1;
}

/* ── Cards ── */
.card {
    background: #161B22;
    border: 1px solid #30363D;
    border-radius: 16px;
    padding: 22px 24px;
    margin-bottom: 16px;
    box-shadow: 0 4px 16px rgba(0,0,0,0.3);
}
.card-title {
    font-size: 10px; font-weight: 700; color: #7D8590;
    text-transform: uppercase; letter-spacing: 0.1em;
    margin-bottom: 16px; padding-bottom: 10px;
    border-bottom: 1px solid #21262D;
    display: flex; align-items: center; gap: 7px;
}

/* ── Formula box ── */
.formula-box {
    background: linear-gradient(135deg, #161B22, #1C2230);
    border: 1px solid #388BFD44;
    border-radius: 12px;
    padding: 16px 20px;
    text-align: center;
    margin: 12px 0 4px;
    box-shadow: inset 0 1px 0 rgba(56,139,253,0.1), 0 0 20px rgba(56,139,253,0.05);
}
.formula-main {
    font-family: 'Courier New', monospace;
    font-size: 18px; font-weight: 700;
    color: #58A6FF; letter-spacing: 0.5px;
}
.formula-sub {
    font-size: 12px; color: #7D8590; font-weight: 500;
    margin-top: 6px; font-family: 'Inter', sans-serif;
}

/* ── Number inputs ── */
[data-testid="stNumberInput"] input {
    border-radius: 8px !important;
    border: 1px solid #30363D !important;
    font-weight: 700 !important;
    font-size: 16px !important;
    text-align: center !important;
    background: #0D1117 !important;
    color: #E2E8F0 !important;
}
[data-testid="stNumberInput"] input:focus {
    border-color: #388BFD !important;
    box-shadow: 0 0 0 3px rgba(56,139,253,0.15) !important;
}

/* ── Textarea ── */
.stTextArea textarea {
    border-radius: 10px !important;
    border: 1px solid #30363D !important;
    font-size: 13px !important;
    background: #0D1117 !important;
    color: #E2E8F0 !important;
    line-height: 1.7 !important;
}
.stTextArea textarea:focus {
    border-color: #388BFD !important;
    box-shadow: 0 0 0 3px rgba(56,139,253,0.12) !important;
}
.stTextArea textarea::placeholder { color: #484F58 !important; }

/* ── Buttons ── */
.stButton > button {
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
    font-size: 13px !important;
    border-radius: 9px !important;
    border: 1px solid #30363D !important;
    background: #21262D !important;
    color: #C9D1D9 !important;
    padding: 9px 16px !important;
    transition: all 0.18s !important;
    width: 100%;
}
.stButton > button:hover {
    background: #30363D !important;
    border-color: #484F58 !important;
    color: #F0F6FC !important;
}
button[kind="primary"] {
    background: linear-gradient(135deg, #1F6FEB, #388BFD) !important;
    color: white !important;
    border: none !important;
    box-shadow: 0 4px 16px rgba(31,111,235,0.35) !important;
}
button[kind="primary"]:hover {
    box-shadow: 0 6px 24px rgba(31,111,235,0.5) !important;
    transform: translateY(-1px) !important;
}

/* ── Stats ── */
.stats-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
}
.stat-cell {
    background: #0D1117;
    border: 1px solid #21262D;
    border-radius: 12px;
    padding: 16px 10px;
    text-align: center;
    transition: all 0.2s;
}
.stat-cell:hover {
    border-color: #388BFD44;
    box-shadow: 0 0 16px rgba(56,139,253,0.08);
    transform: translateY(-2px);
}
.stat-icon { font-size: 20px; margin-bottom: 7px; line-height: 1; }
.stat-value { font-size: 28px; font-weight: 800; line-height: 1; color: #E2E8F0; }
.stat-value.green { color: #3FB950; }
.stat-value.red   { color: #F85149; }
.stat-value.blue  { color: #58A6FF; }
.stat-label {
    font-size: 10px; font-weight: 600; color: #484F58;
    text-transform: uppercase; letter-spacing: 0.07em;
    margin-top: 5px;
}

/* ── Table ── */
[data-testid="stDataFrame"] {
    border-radius: 10px !important;
    border: 1px solid #21262D !important;
}
[data-testid="stDataFrame"] th {
    background: #161B22 !important;
    color: #7D8590 !important;
}

/* ── Download button ── */
[data-testid="stDownloadButton"] button {
    background: linear-gradient(135deg, #238636, #2EA043) !important;
    color: white !important;
    border: none !important;
    border-radius: 9px !important;
    font-weight: 600 !important;
    font-size: 13px !important;
    box-shadow: 0 4px 12px rgba(46,160,67,0.3) !important;
    width: 100%;
    padding: 10px 0 !important;
    margin-top: 8px;
}
[data-testid="stDownloadButton"] button:hover {
    box-shadow: 0 6px 20px rgba(46,160,67,0.45) !important;
    transform: translateY(-1px) !important;
}

/* ── File uploader ── */
[data-testid="stFileUploader"] {
    background: #0D1117 !important;
    border: 1.5px dashed #388BFD55 !important;
    border-radius: 10px !important;
}
[data-testid="stFileUploader"] label { color: #7D8590 !important; }

/* ── Empty state ── */
.empty-state { text-align: center; padding: 70px 20px; }
.empty-icon  { font-size: 56px; margin-bottom: 16px; filter: grayscale(0.2) brightness(0.8); }
.empty-title { font-size: 16px; font-weight: 700; color: #7D8590; margin-bottom: 8px; }
.empty-sub   { font-size: 13px; color: #484F58; line-height: 1.6; }

/* ── Const labels ── */
.const-label {
    font-size: 11px; font-weight: 700; color: #7D8590;
    text-transform: uppercase; letter-spacing: 0.07em; margin-bottom: 4px;
}

/* ── Caption ── */
.stCaption { color: #484F58 !important; }
</style>
""", unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────────────────────

st.markdown("""
<div class="app-header">
    <div class="hdr-icon">🔢</div>
    <div class="hdr-text">
        <h1>Математический калькулятор</h1>
        <p>Загрузите файл с числами · Задайте три константы · Мгновенный расчёт с количеством бит</p>
    </div>
    <div class="hdr-badge">⚡ DEMO</div>
</div>
""", unsafe_allow_html=True)

# ── Пример ────────────────────────────────────────────────────────────────────

SAMPLE_NUMBERS = "\n".join(str(i * 137 + 11) for i in range(1, 21))

col_left, col_right = st.columns([5, 6], gap="large")

# ── Левая колонка: настройки + ввод ──────────────────────────────────────────

with col_left:

    # Константы
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">⚙️ &nbsp;Константы формулы</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="const-label">A</div>', unsafe_allow_html=True)
        A = st.number_input("A", value=2.5, step=0.1, format="%.4f", label_visibility="collapsed")
    with c2:
        st.markdown('<div class="const-label">B</div>', unsafe_allow_html=True)
        B = st.number_input("B", value=3.0, step=0.1, format="%.4f", label_visibility="collapsed")
    with c3:
        st.markdown('<div class="const-label">C</div>', unsafe_allow_html=True)
        C = st.number_input("C", value=1.8, step=0.1, format="%.4f", label_visibility="collapsed")

    st.markdown(
        f'<div class="formula-box">'
        f'  <div class="formula-main">result = A &times; B &times; C &times; X</div>'
        f'  <div class="formula-sub">{A} &times; {B} &times; {C} &times; X</div>'
        f'</div>'
        f'<div style="font-size:11px;color:#94A3B8;text-align:center;margin-top:6px">'
        f'X — число из входного файла (одно на строку)'
        f'</div>',
        unsafe_allow_html=True,
    )
    st.markdown('</div>', unsafe_allow_html=True)

    # Входной файл
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">📂 &nbsp;Входной файл</div>', unsafe_allow_html=True)

    b1, b2 = st.columns(2)
    with b1:
        use_sample = st.button("📋 Загрузить пример", use_container_width=True)
    with b2:
        clear = st.button("🗑 Очистить", use_container_width=True)

    if use_sample:
        st.session_state["nums"] = SAMPLE_NUMBERS
    if clear:
        st.session_state["nums"] = ""
        st.session_state.pop("result_df", None)

    uploaded = st.file_uploader("Загрузите .txt файл", type=["txt"], label_visibility="collapsed")
    if uploaded:
        st.session_state["nums"] = uploaded.read().decode("utf-8", errors="replace")

    nums_val = st.text_area(
        "",
        value=st.session_state.get("nums", ""),
        height=190,
        placeholder="Вставьте числа вручную,\nпо одному на строку:\n\n148\n285\n422\n...",
        label_visibility="collapsed",
    )
    st.session_state["nums"] = nums_val

    run = st.button("▶ &nbsp;Рассчитать", use_container_width=True, type="primary")
    st.markdown('</div>', unsafe_allow_html=True)

# ── Правая колонка: результат ─────────────────────────────────────────────────

with col_right:

    if run and st.session_state.get("nums", "").strip():
        lines = [l.strip() for l in st.session_state["nums"].strip().splitlines() if l.strip()]
        rows, errors = [], 0

        for i, line in enumerate(lines, 1):
            try:
                x = float(line)
                result = A * B * C * x
                bits = (math.floor(math.log2(abs(result))) + 1) if result != 0 else 0
                rows.append({"№": i, "X (вход)": x, "Результат": round(result, 6), "Бит": bits})
            except Exception:
                errors += 1
                rows.append({"№": i, "X (вход)": line, "Результат": "ОШИБКА", "Бит": "—"})

        df = pd.DataFrame(rows)
        valid = df[df["Результат"] != "ОШИБКА"]
        avg_bits = int(valid["Бит"].mean()) if not valid.empty else "—"

        # Stats
        st.markdown(
            f'<div class="card">'
            f'  <div class="card-title">📊 &nbsp;Статистика</div>'
            f'  <div class="stats-grid">'
            f'    <div class="stat-cell">'
            f'      <div class="stat-icon">📄</div>'
            f'      <div class="stat-value">{len(lines)}</div>'
            f'      <div class="stat-label">Строк</div>'
            f'    </div>'
            f'    <div class="stat-cell">'
            f'      <div class="stat-icon">✅</div>'
            f'      <div class="stat-value green">{len(lines) - errors}</div>'
            f'      <div class="stat-label">Успешно</div>'
            f'    </div>'
            f'    <div class="stat-cell">'
            f'      <div class="stat-icon">❌</div>'
            f'      <div class="stat-value red">{errors}</div>'
            f'      <div class="stat-label">Ошибок</div>'
            f'    </div>'
            f'    <div class="stat-cell">'
            f'      <div class="stat-icon">💡</div>'
            f'      <div class="stat-value blue">{avg_bits}</div>'
            f'      <div class="stat-label">Среднее бит</div>'
            f'    </div>'
            f'  </div>'
            f'</div>',
            unsafe_allow_html=True,
        )

        # Table
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="card-title">📋 &nbsp;Результаты вычислений</div>', unsafe_allow_html=True)
        st.dataframe(df, use_container_width=True, height=340, hide_index=True)

        out_lines = [
            f"X={r['X (вход)']}  result={r['Результат']}  bits={r['Бит']}"
            for _, r in df.iterrows()
        ]
        st.download_button(
            "⬇️  Скачать результат (.txt)",
            data="\n".join(out_lines).encode("utf-8"),
            file_name="results.txt",
            mime="text/plain",
            use_container_width=True,
        )
        st.markdown('</div>', unsafe_allow_html=True)
        st.session_state["result_df"] = df

    elif st.session_state.get("result_df") is not None and not run:
        df = st.session_state["result_df"]
        valid = df[df["Результат"] != "ОШИБКА"]
        errors = len(df) - len(valid)
        avg_bits = int(valid["Бит"].mean()) if not valid.empty else "—"

        st.markdown(
            f'<div class="card">'
            f'  <div class="card-title">📊 &nbsp;Статистика</div>'
            f'  <div class="stats-grid">'
            f'    <div class="stat-cell"><div class="stat-icon">📄</div>'
            f'      <div class="stat-value">{len(df)}</div><div class="stat-label">Строк</div></div>'
            f'    <div class="stat-cell"><div class="stat-icon">✅</div>'
            f'      <div class="stat-value green">{len(valid)}</div><div class="stat-label">Успешно</div></div>'
            f'    <div class="stat-cell"><div class="stat-icon">❌</div>'
            f'      <div class="stat-value red">{errors}</div><div class="stat-label">Ошибок</div></div>'
            f'    <div class="stat-cell"><div class="stat-icon">💡</div>'
            f'      <div class="stat-value blue">{avg_bits}</div><div class="stat-label">Среднее бит</div></div>'
            f'  </div></div>',
            unsafe_allow_html=True,
        )
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="card-title">📋 &nbsp;Результаты вычислений</div>', unsafe_allow_html=True)
        st.dataframe(df, use_container_width=True, height=340, hide_index=True)
        out_lines = [f"X={r['X (вход)']}  result={r['Результат']}  bits={r['Бит']}" for _, r in df.iterrows()]
        st.download_button("⬇️  Скачать результат (.txt)", data="\n".join(out_lines).encode("utf-8"),
                           file_name="results.txt", mime="text/plain", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="card">
          <div class="empty-state">
            <div class="empty-icon">🔢</div>
            <div class="empty-title">Здесь появятся результаты</div>
            <div class="empty-sub">
              Нажмите «Загрузить пример» или вставьте числа<br>
              в поле слева и нажмите «Рассчитать»
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)
