"""
SRIE-SaaS: System Resilience & Intervention Platform
基于 SRIE-Core 的统一动力学预测与干预 SaaS 演示平台
"""

import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
import math
import sys
import os

# Add current directory to path to import modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from core.srie_core import SRIEEngine

# 页面配置
st.set_page_config(
    page_title="SRIE-SaaS | 统一动力学引擎",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 侧边栏：场景选择
st.sidebar.title("🧭 场景选择")
domain = st.sidebar.radio(
    "选择您要分析的系统领域：",
    ("🎓 教育 (认知代谢)", "📈 金融 (市场崩盘)", "📱 推荐算法 (信息茧房)")
)

# 标题区
st.title("🧪 SRIE-SaaS: 系统生存预测与干预引擎")
st.caption("基于 VMN (Vitality Maintenance Number) 统一动力学理论")
st.markdown("---")

# 初始化引擎与参数映射
engine = None
perturbation_label = ""
dissipation_label = ""
perturbation_value = 0.0
dissipation_value = 0.0
current_activity = 1.0

if "教育" in domain:
    engine = SRIEEngine(domain="cognitive")
    perturbation_label = "⏱️ 休息时长 (小时)"
    dissipation_label = "📚 学习时长 (小时)"
    
    col1, col2 = st.columns(2)
    with col1:
        study_hours = st.slider(dissipation_label, 1.0, 12.0, 5.0, 0.5)
    with col2:
        rest_hours = st.slider(perturbation_label, 0.1, 4.0, 1.0, 0.1)
    
    perturbation_value = rest_hours
    dissipation_value = study_hours
    scenario_name = "认知代谢"

elif "金融" in domain:
    engine = SRIEEngine(domain="trust")
    perturbation_label = "💰 流动性注入强度"
    dissipation_label = "🌊 市场波动/恐慌指数"
    
    col1, col2 = st.columns(2)
    with col1:
        volatility = st.slider(dissipation_label, 0.1, 10.0, 2.0, 0.1)
    with col2:
        liquidity = st.slider(perturbation_label, 0.0, 1.0, 0.1, 0.01)
    
    perturbation_value = liquidity
    dissipation_value = volatility
    scenario_name = "市场信心"

else:  # 推荐算法
    engine = SRIEEngine(domain="interest")
    perturbation_label = "🎲 随机探索率 (Exploration Rate)"
    dissipation_label = "🕸️ 信息茧房引力 (Homogeneity Force)"
    
    col1, col2 = st.columns(2)
    with col1:
        homogeneity = st.slider(dissipation_label, 0.1, 5.0, 1.0, 0.1)
    with col2:
        exploration = st.slider(perturbation_label, 0.001, 0.050, 0.010, 0.001)
    
    perturbation_value = exploration
    dissipation_value = homogeneity
    scenario_name = "用户兴趣"

# 执行核心计算
result = engine.analyze(
    perturbation=perturbation_value, 
    dissipation=dissipation_value,
    activity_level=1.0
)

# 仪表盘区域
st.subheader(f"📊 {scenario_name} 实时分析")

# 1. 顶部指标卡片
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="VMN (活性维持数)",
        value=f"{result.current_vmn:.4f}",
        delta=f"Threshold: {result.threshold_vmn:.4f}"
    )

with col2:
    status = "🟢 健康 (SAFE)" if result.is_safe else "🔴 危险 (CRITICAL)"
    st.metric(label="系统状态", value=status)

with col3:
    if result.is_safe:
        st.metric(label="安全裕度", value=f"{result.safety_margin:.1%}")
    else:
        st.metric(label="距离崩溃", value=f"{result.time_to_collapse:.2f} 单位时间" if result.time_to_collapse else "亚稳态")

# 2. 可视化图表区域
chart_col1, chart_col2 = st.columns([1, 1])

with chart_col1:
    # VMN 仪表盘
    fig_gauge = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = result.current_vmn,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "系统活性 (VMN)", 'font': {'size': 20}},
        delta = {'reference': result.threshold_vmn},
        gauge = {
            'axis': {'range': [None, max(result.threshold_vmn * 2.5, result.current_vmn * 1.2)]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, result.threshold_vmn], 'color': "red"},
                {'range': [result.threshold_vmn, result.threshold_vmn * 2.5], 'color': "green"}
            ],
            'threshold': {
                'line': {'color': "black", 'width': 4},
                'thickness': 0.75,
                'value': result.threshold_vmn
            }
        }
    ))
    fig_gauge.update_layout(height=350, margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig_gauge, use_container_width=True)

with chart_col2:
    # 衰减/增长曲线
    time_steps = np.linspace(0, 10, 100)
    # 简化模型: A(t) = A0 * exp((mu - lambda) * t)
    # 注意：为了可视化效果，如果 mu > lambda，显示增长；否则显示衰减
    # 但在 VMN 模型中，只要 VMN >= VMN_c 就算安全，哪怕 mu < lambda (如果 lambda 很小)
    # 这里为了展示动态，使用 net_rate = perturbation - dissipation
    # 如果 net_rate > 0 增长，否则衰减。
    # 修正：为了匹配 VMN 定义，我们假设临界点附近是亚稳态。
    # 为了演示，我们使用净增长率 = (VMN - VMN_c) * dissipation * k 来模拟
    # 这样当 VMN > VMN_c 时增长，VMN < VMN_c 时衰减。
    
    k = 0.5 # 调节系数
    net_rate = (result.current_vmn - result.threshold_vmn) * dissipation_value * k
    activity_curve = 1.0 * np.exp(net_rate * time_steps)
    # 限制在 0~1.5 之间方便展示
    activity_curve = np.clip(activity_curve, 0, 1.5)
    
    fig_line = go.Figure()
    fig_line.add_trace(go.Scatter(
        x=time_steps, y=activity_curve,
        mode='lines', name='系统活性',
        line=dict(color='#00FF00' if result.is_safe else '#FF0000', width=3)
    ))
    fig_line.add_hline(y=0.05, line_dash="dash", line_color="gray", annotation_text="崩溃线 (5%)")
    fig_line.add_hline(y=1.0, line_dash="dot", line_color="blue", annotation_text="初始状态 (100%)")
    
    fig_line.update_layout(
        title="系统活性演变预测",
        xaxis_title="时间 (Time)",
        yaxis_title="活性指标 (Activity)",
        height=350,
        margin=dict(l=20, r=20, t=50, b=20)
    )
    st.plotly_chart(fig_line, use_container_width=True)

# 3. 处方与建议区域
st.markdown("---")
st.subheader("💊 智能干预处方")

if result.is_safe:
    st.success(f"**诊断**：系统运行健康。VMN 为 {result.current_vmn:.4f}，高于临界阈值 {result.threshold_vmn:.4f}。")
    st.info("**建议**：维持当前节奏，无需额外干预。")
else:
    st.error(f"**诊断**：系统面临崩溃风险！VMN 为 {result.current_vmn:.4f}，低于临界阈值 {result.threshold_vmn:.4f}。")
    
    if result.time_to_collapse:
        st.warning(f"⏰ **死亡倒计时**：若不加干预，系统活性将在 **{result.time_to_collapse:.2f} 个单位时间** 后跌破 5% (彻底崩溃)。")
    
    st.markdown("### 📋 推荐干预方案")
    c1, c2 = st.columns(2)
    with c1:
        st.metric("当前扰动率", f"{perturbation_value:.4f}")
    with c2:
        st.metric("目标扰动率 (安全线)", f"{result.required_perturbation:.4f}", delta=f"+{result.required_perturbation - perturbation_value:.4f}")
        
    increase_pct = ((result.required_perturbation - perturbation_value) / perturbation_value) * 100 if perturbation_value > 0 else float('inf')
    st.info(f"👉 **操作指南**：您需要将「{perturbation_label.split(' ')[0]}」提升 **{increase_pct:.1f}%**。")

    # 领域特定建议
    if "教育" in domain:
        st.markdown(f"> 🎓 **具体建议**：将学习时间缩短，或将休息时间从 {perturbation_value:.1f}h 增加至 **{result.required_perturbation:.1f}h**。尝试采用番茄工作法！")
    elif "金融" in domain:
        st.markdown(f"> 📈 **具体建议**：立即注入流动性。建议央行/机构释放 {result.required_perturbation:.4f} 规模的资金，或暂停做空机制。")
    else:
        st.markdown(f"> 📱 **具体建议**：修改推荐算法参数。将随机探索率 (Epsilon-Greedy) 从 {perturbation_value:.4f} 调整为 **{result.required_perturbation:.4f}**。")

st.markdown("---")
st.caption("Powered by SRIE-Core v0.1 | 统一动力学理论验证平台")