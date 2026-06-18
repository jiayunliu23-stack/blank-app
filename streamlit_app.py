import streamlit as st

st.set_page_config(
    page_title="宏观流动性作战地图",
    page_icon="🧭",
    layout="wide",
)

st.title("🧭 宏观流动性 → 行业轮动 → 交易执行 作战地图")
st.caption("高级版：把全球货币体系、总流动性、周期判断、ETF 选择与仓位管理串成一套可执行框架。")

st.info(
    "本应用仅用于研究和教育，不构成投资建议。请结合个人风险承受能力与专业意见做决策。",
    icon="⚠️",
)

score_items = {
    "Fed资产负债表": 20,
    "财政赤字": 15,
    "TGA": 10,
    "RRP": 10,
    "银行信贷": 15,
    "M2": 10,
    "PMI": 10,
    "VIX": 10,
}

st.header("华尔街流动性评分模型（100分）")
score_cols = st.columns(4)
total_score = 0
for index, (label, max_score) in enumerate(score_items.items()):
    with score_cols[index % 4]:
        value = st.slider(label, 0, max_score, max_score // 2, key=label)
        total_score += value

if total_score > 80:
    regime = "超级牛市"
    regime_icon = "🚀"
elif total_score >= 60:
    regime = "震荡上涨"
    regime_icon = "📈"
elif total_score >= 40:
    regime = "区间震荡"
    regime_icon = "↔️"
else:
    regime = "熊市风险"
    regime_icon = "🛡️"

metric_cols = st.columns([1, 2])
metric_cols[0].metric("当前流动性总分", f"{total_score}/100")
metric_cols[1].success(f"{regime_icon} 当前环境判定：{regime}")
st.progress(total_score / 100)

st.divider()

layer_tabs = st.tabs(
    [
        "1 全球货币体系",
        "2 总流动性",
        "3 领先指标",
        "4-5 周期与轮动",
        "6 ETF地图",
        "7-8 买卖点",
        "9 监控节奏",
    ]
)

with layer_tabs[0]:
    st.subheader("第一层：全球货币体系")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        **美联储（Fed）**
        - QE
        - QT
        - 利率
        - 资产负债表
        """)
    with col2:
        st.markdown("""
        **美国财政部（Treasury）**
        - 财政赤字
        - 发债规模
        - TGA账户
        - 利息支出
        """)
    with col3:
        st.markdown("""
        **商业银行体系**
        - 信贷扩张
        - 存款创造
        - 银行准备金
        """)

with layer_tabs[1]:
    st.subheader("第二层：总流动性")
    st.latex(r"总流动性 = Fed资产负债表 + 财政赤字 + 银行信贷扩张 - TGA抽水 - QT")
    col1, col2 = st.columns(2)
    col1.markdown("### ↑ 扩张\n风险资产牛市概率上升")
    col2.markdown("### ↓ 收缩\n风险资产熊市风险上升")

with layer_tabs[2]:
    st.subheader("第三层：领先指标")
    indicators = [
        "Fed总资产",
        "TGA余额",
        "RRP余额",
        "银行信贷增速",
        "财政赤字规模",
        "M2增速",
        "PMI新订单",
        "VIX指数",
    ]
    for item in indicators:
        st.markdown(f"- ⭐⭐⭐⭐⭐ **{item}**")

with layer_tabs[3]:
    st.subheader("第四层：经济周期")
    st.markdown("**复苏期 → 扩张期 → 过热期 → 衰退期 → 再次复苏**")
    st.subheader("第五层：行业轮动")
    rotation_cols = st.columns(4)
    rotation_cols[0].markdown("**流动性扩张初期**\n\n金融 → 工业 → 原材料")
    rotation_cols[1].markdown("**流动性扩张中期**\n\n半导体 → 软件 → AI基础设施")
    rotation_cols[2].markdown("**流动性扩张后期**\n\n消费 → 互联网 → 成长股")
    rotation_cols[3].markdown("**流动性收缩期**\n\n公用事业 → 医疗 → 必需消费")

with layer_tabs[4]:
    st.subheader("第六层：美股 ETF 地图")
    etf_map = {
        "大盘": "QQQ · SPY · DIA · IWM",
        "AI / 半导体": "SMH · SOXX · SOXQ",
        "软件": "IGV",
        "云计算": "SKYY",
        "机器人": "BOTZ",
        "能源": "XLE",
        "金融": "XLF",
        "工业": "XLI",
    }
    for theme, tickers in etf_map.items():
        st.markdown(f"**{theme}**：{tickers}")

with layer_tabs[5]:
    st.subheader("第七层：买点系统")
    buy_cols = st.columns(3)
    buy_cols[0].success("A级买点\n\n流动性扩张 + PMI回升 + VIX下降 + 指数站上200日线\n\n满仓区")
    buy_cols[1].warning("B级买点\n\n流动性扩张 + 行业突破\n\n70%仓位")
    buy_cols[2].info("C级买点\n\n单纯技术突破\n\n30%仓位")

    st.subheader("第八层：卖点系统")
    sell_cols = st.columns(3)
    sell_cols[0].warning("一级卖点\n\nVIX急升 + 收益率暴涨\n\n减仓30%")
    sell_cols[1].error("二级卖点\n\nPMI见顶 + 流动性见顶\n\n减仓50%")
    sell_cols[2].error("三级卖点\n\n衰退确认\n\n现金为王")

with layer_tabs[6]:
    st.subheader("第九层：2026年必须盯的指标")
    watch_cols = st.columns(4)
    watch_cols[0].markdown("**每天**\n- VIX\n- 10Y国债收益率\n- 美元指数DXY")
    watch_cols[1].markdown("**每周**\n- Fed资产负债表\n- RRP\n- 银行准备金")
    watch_cols[2].markdown("**每月**\n- CPI\n- PCE\n- 非农就业\n- PMI\n- M2")
    watch_cols[3].markdown("**每季度**\n- GDP\n- 企业盈利\n- 财政赤字\n- 发债规模")

st.divider()
st.header("核心顺序")
st.markdown(
    "货币体系 → 资产负债表 → 总流动性 → 经济周期 → 行业轮动 → ETF选择 → 买卖点 → 仓位管理"
)
