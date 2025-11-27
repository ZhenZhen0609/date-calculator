import streamlit as st
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta

# 设置页面标题和图标
st.set_page_config(
    page_title="日期计算器",
    page_icon="📅",
    layout="centered"
)

# ---------------------- 核心：纯CSS彩色圆点背景（100%生效） ----------------------
st.markdown("""
    <style>
    /* 1. 页面基础样式，消除边距 */
    body {
        margin: 0;
        padding: 0;
    }
    .stApp {
        background-color: transparent !important;
        overflow: hidden !important;
    }

    /* 2. 背景容器：承载所有彩色圆点，固定在底层 */
    .dot-bg {
        position: fixed !important;
        top: 0 !important;
        left: 0 !important;
        width: 100vw !important;
        height: 100vh !important;
        z-index: -1 !important; /* 最底层，不遮挡内容 */
        pointer-events: none !important; /* 不影响点击操作 */
        background-color: #f9f9fb !important; /* 淡色背景，突出圆点 */
    }

    /* 3. 彩色圆点基础样式：圆形、半透明、有动画 */
    .dot {
        position: absolute !important;
        border-radius: 50% !important;
        opacity: 0.7 !important;
        animation: fall linear infinite !important;
    }

    /* 4. 下落动画：从顶部随机位置落下，速度和路径不同 */
    @keyframes fall {
        0% {
            transform: translateY(-50px) rotate(0deg);
            opacity: 0;
        }
        10% {
            opacity: 0.8; /* 出现 */
        }
        90% {
            opacity: 0.7; /* 保持可见 */
        }
        100% {
            transform: translateY(100vh) rotate(360deg); /* 落到屏幕底部 */
            opacity: 0; /* 消失 */
        }
    }

    /* 5. 批量生成20个彩色圆点（不同颜色、大小、速度、延迟） */
    /* 颜色：红、橙、黄、绿、蓝、紫、粉，对比强烈 */
    .dot:nth-child(1) { width: 8px !important; height: 8px !important; background: #ff4444 !important; left: 5% !important; top: -10px !important; animation-duration: 8s !important; animation-delay: 0s !important; }
    .dot:nth-child(2) { width: 12px !important; height: 12px !important; background: #ff8800 !important; left: 15% !important; top: -15px !important; animation-duration: 10s !important; animation-delay: 1s !important; }
    .dot:nth-child(3) { width: 6px !important; height: 6px !important; background: #ffff00 !important; left: 25% !important; top: -8px !important; animation-duration: 7s !important; animation-delay: 2s !important; }
    .dot:nth-child(4) { width: 10px !important; height: 10px !important; background: #00cc44 !important; left: 35% !important; top: -12px !important; animation-duration: 9s !important; animation-delay: 0.5s !important; }
    .dot:nth-child(5) { width: 14px !important; height: 14px !important; background: #0088ff !important; left: 45% !important; top: -20px !important; animation-duration: 12s !important; animation-delay: 3s !important; }
    .dot:nth-child(6) { width: 7px !important; height: 7px !important; background: #9933ff !important; left: 55% !important; top: -10px !important; animation-duration: 6s !important; animation-delay: 1.5s !important; }
    .dot:nth-child(7) { width: 11px !important; height: 11px !important; background: #ff33cc !important; left: 65% !important; top: -18px !important; animation-duration: 11s !important; animation-delay: 2.5s !important; }
    .dot:nth-child(8) { width: 9px !important; height: 9px !important; background: #ff6666 !important; left: 75% !important; top: -14px !important; animation-duration: 8.5s !important; animation-delay: 0.8s !important; }
    .dot:nth-child(9) { width: 13px !important; height: 13px !important; background: #ffaa00 !important; left: 85% !important; top: -16px !important; animation-duration: 9.5s !important; animation-delay: 4s !important; }
    .dot:nth-child(10) { width: 5px !important; height: 5px !important; background: #ffff88 !important; left: 95% !important; top: -7px !important; animation-duration: 7.5s !important; animation-delay: 1.2s !important; }
    .dot:nth-child(11) { width: 10px !important; height: 10px !important; background: #44dd44 !important; left: 10% !important; top: -13px !important; animation-duration: 10.5s !important; animation-delay: 3.5s !important; }
    .dot:nth-child(12) { width: 8px !important; height: 8px !important; background: #66aaff !important; left: 20% !important; top: -9px !important; animation-duration: 8s !important; animation-delay: 2.2s !important; }
    .dot:nth-child(13) { width: 12px !important; height: 12px !important; background: #bb66ff !important; left: 30% !important; top: -17px !important; animation-duration: 11.5s !important; animation-delay: 0.3s !important; }
    .dot:nth-child(14) { width: 7px !important; height: 7px !important; background: #ff88cc !important; left: 40% !important; top: -11px !important; animation-duration: 6.5s !important; animation-delay: 1.8s !important; }
    .dot:nth-child(15) { width: 15px !important; height: 15px !important; background: #ff4488 !important; left: 50% !important; top: -22px !important; animation-duration: 13s !important; animation-delay: 4.5s !important; }
    .dot:nth-child(16) { width: 6px !important; height: 6px !important; background: #00ffaa !important; left: 60% !important; top: -8px !important; animation-duration: 7.2s !important; animation-delay: 0.6s !important; }
    .dot:nth-child(17) { width: 10px !important; height: 10px !important; background: #33ffcc !important; left: 70% !important; top: -15px !important; animation-duration: 9.2s !important; animation-delay: 3.2s !important; }
    .dot:nth-child(18) { width: 11px !important; height: 11px !important; background: #8888ff !important; left: 80% !important; top: -12px !important; animation-duration: 10.2s !important; animation-delay: 1.1s !important; }
    .dot:nth-child(19) { width: 9px !important; height: 9px !important; background: #cc88ff !important; left: 90% !important; top: -14px !important; animation-duration: 8.8s !important; animation-delay: 2.8s !important; }
    .dot:nth-child(20) { width: 12px !important; height: 12px !important; background: #ff99bb !important; left: 5% !important; top: -16px !important; animation-duration: 9.8s !important; animation-delay: 4.2s !important; }

    /* 6. 内容容器：半透明白色，突出功能区 */
    .content-container {
        background-color: rgba(255, 255, 255, 0.95) !important;
        border-radius: 16px !important;
        padding: 20px !important;
        margin: 20px auto !important;
        max-width: 800px !important;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1) !important;
        position: relative !important;
        z-index: 1 !important; /* 内容在圆点上方 */
    }

    /* 7. 原有样式保持不变（字体、按钮、标签页等） */
    .custom-title {
        font-size: 24px !important;
        font-weight: 600 !important;
        text-align: center;
        margin-bottom: 15px !important;
        color: #2d3748 !important;
    }
    .custom-subtitle {
        font-size: 18px !important;
        text-align: center;
        margin-bottom: 20px !important;
        color: #4a5568 !important;
    }
    .section-header {
        font-size: 18px !important;
        margin-top: 10px !important;
        margin-bottom: 20px !important;
        color: #2d3748 !important;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px !important;
        justify-content: center !important;
    }
    .stTabs [data-baseweb="tab"] {
        font-size: 16px !important;
        padding: 8px 16px !important;
        font-weight: 500 !important;
        color: #4a5568 !important;
        border-radius: 8px !important;
        transition: all 0.3s ease !important;
    }
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        background-color: #f0f8fb !important;
        color: #2563eb !important;
        box-shadow: 0 2px 8px rgba(37, 99, 235, 0.15) !important;
    }
    .stTabs [data-baseweb="tab"]:hover:not([aria-selected="true"]) {
        background-color: #f8fafc !important;
    }
    .stButton > button {
        background-color: #2563eb !important;
        color: white !important;
        border-radius: 8px !important;
        padding: 8px 24px !important;
        font-size: 16px !important;
        transition: all 0.3s ease !important;
        border: none !important;
    }
    .stButton > button:hover {
        background-color: #1d4ed8 !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.2) !important;
    }
    .stAlert {
        border-radius: 8px !important;
        animation: fadeIn 0.5s ease forwards !important;
    }
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    @media (max-width: 768px) {
        .custom-title { font-size: 20px !important; }
        .custom-subtitle { font-size: 16px !important; }
        .stTabs [data-baseweb="tab"] { font-size: 14px !important; padding: 6px 12px !important; }
        .section-header { font-size: 16px !important; }
        .content-container { padding: 15px !important; margin: 5px !important; }
    }
    </style>

    <!-- 彩色圆点背景容器：直接用div生成，不依赖JS -->
    <div class="dot-bg">
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
    </div>
""", unsafe_allow_html=True)

# 内容容器
st.markdown('<div class="content-container">', unsafe_allow_html=True)

# 主标题和副标题
st.markdown('<h1 class="custom-title">📅 日期计算器</h1>', unsafe_allow_html=True)
st.markdown('<h2 class="custom-subtitle">支持「日期间隔计算」和「保质期终止日期计算」</h2>', unsafe_allow_html=True)
st.divider()

# 标签页
tab1, tab2 = st.tabs(["📊 日期间隔计算", "⏳ 保质期终止日期计算"])

# ---------------------- 原功能：日期间隔计算 ----------------------
with tab1:
    st.markdown('<p class="section-header">输入起始/截止日期，计算间隔天数</p>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    
    with col1:
        start_date_tab1 = st.date_input(
            label="📌 起始日期",
            value=datetime(2025, 1, 1),
            min_value=datetime(1900, 1, 1),
            max_value=datetime(2100, 12, 31),
            key="tab1_start"
        )
    
    with col2:
        end_date_tab1 = st.date_input(
            label="📌 截止日期",
            value=datetime(2025, 12, 31),
            min_value=datetime(1900, 1, 1),
            max_value=datetime(2100, 12, 31),
            key="tab1_end"
        )
    
    st.divider()
    if st.button("🚀 开始计算间隔", type="primary", key="tab1_btn"):
        if start_date_tab1 > end_date_tab1:
            st.error("❌ 错误：起始日期不能晚于截止日期，请重新选择！")
        else:
            days_diff = (end_date_tab1 - start_date_tab1).days
            if days_diff == 0:
                st.success(f"✅ 起始日期和截止日期相同，间隔 0 天！")
            elif days_diff == 1:
                st.success(f"✅ 日期间隔：{days_diff} 天（相差1天）")
            else:
                st.success(f"✅ 日期间隔：{days_diff} 天")
            st.info(f"📅 所选范围：{start_date_tab1.strftime('%Y年%m月%d日')} ~ {end_date_tab1.strftime('%Y年%m月%d日')}")

# ---------------------- 新增功能：保质期终止日期计算 ----------------------
with tab2:
    st.markdown('<p class="section-header">输入起始日期+经过时间，计算终止日期</p>', unsafe_allow_html=True)
    
    start_date_tab2 = st.date_input(
        label="📌 起始日期（例：生产日期）",
        value=datetime.now(),
        min_value=datetime(1900, 1, 1),
        max_value=datetime(2100, 12, 31),
        key="tab2_start"
    )
    
    st.markdown('<p class="section-header">选择经过的时间</p>', unsafe_allow_html=True)
    col_unit, col_num = st.columns(2)
    with col_unit:
        time_unit = st.selectbox(
            "时间单位",
            options=["天", "月", "年"],
            key="tab2_unit"
        )
    with col_num:
        time_num = st.number_input(
            "数值（正整数）",
            min_value=1,
            value=30,
            step=1,
            key="tab2_num"
        )
    
    st.divider()
    if st.button("🚀 计算终止日期", type="primary", key="tab2_btn"):
        try:
            if time_unit == "天":
                end_date_tab2 = start_date_tab2 + timedelta(days=time_num)
            elif time_unit == "月":
                end_date_tab2 = start_date_tab2 + relativedelta(months=time_num)
            else:
                end_date_tab2 = start_date_tab2 + relativedelta(years=time_num)
            
            start_str = start_date_tab2.strftime("%Y年%m月%d日")
            end_str = end_date_tab2.strftime("%Y年%m月%d日")
            st.success(f"✅ 计算成功！")
            st.info(f"📅 起始日期：{start_str}")
            st.info(f"⏳ 经过时间：{time_num} {time_unit}")
            st.info(f"🎯 终止日期：{end_str}")
            
            if start_date_tab2 == datetime.now().date():
                days_left = (end_date_tab2 - datetime.now().date()).days
                st.success(f"💡 距离到期还有 {days_left} 天")
        
        except Exception as e:
            st.error(f"❌ 计算失败，请检查输入：{str(e)}")

# 底部提示
st.caption("⭐ 提示：本日历可以带你在1900-2100年之间自由穿梭~")

st.markdown('</div>', unsafe_allow_html=True)