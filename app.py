"""
SRIE-SaaS: System Resilience & Intervention Platform
基于 SRIE-Core 的统一动力学预测与干预 SaaS 演示平台
"""

import streamlit as st
import plotly.graph_objects as go
import numpy as np
import math
from datetime import datetime
from fpdf import FPDF
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from core.srie_core import SRIEEngine

st.set_page_config(
    page_title="SRIE-SaaS | 统一动力学引擎",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Core Logic (Reused from previous version) ---

st.sidebar.title("🧭 场景选择")
domain = st.sidebar.radio(
    "选择您要分析的系统领域：",
    ("🎓 教育 (认知代谢)", "📈 金融 (市场崩盘)", "📱 推荐算法 (信息茧房)")
)

st.title("🧪 SRIE-SaaS: 系统生存预测与干预引擎")
st.caption("基于 VMN (Vitality Maintenance Number) 统一动力学理论")
st.markdown("---")

engine = None
perturbation_label = ""
dissipation_label = ""
perturbation_value = 0.0
dissipation_value = 0.0

if "教育" in domain:
    engine = SRIEEngine(domain="cognitive")
    perturbation_label = "⏱️ 休息时长 (小时)"
    dissipation_label = "📚 学习时长 (小时)"
    col1, col2 = st.columns(2)
    with col1: study_hours = st.slider(dissipation_label, 1.0, 12.0, 5.0, 0.5)
    with col2: rest_hours = st.slider(perturbation_label, 0.1, 4.0, 1.0, 0.1)
    perturbation_value = rest_hours
    dissipation_value = study_hours
    scenario_name = "认知代谢"
elif "金融" in domain:
    engine = SRIEEngine(domain="trust")
    perturbation_label = "💰 流动性注入强度"
    dissipation_label = "🌊 市场波动/恐慌指数"
    col1, col2 = st.columns(2)
    with col1: volatility = st.slider(dissipation_label, 0.1, 10.0, 2.0, 0.1)
    with col2: liquidity = st.slider(perturbation_label, 0.0, 1.0, 0.1, 0.01)
    perturbation_value = liquidity
    dissipation_value = volatility
    scenario_name = "市场信心"
else:
    engine = SRIEEngine(domain="interest")
    perturbation_label = "🎲 随机探索率 (Exploration Rate)"
    dissipation_label = "🕸️ 信息茧房引力 (Homogeneity Force)"
    col1, col2 = st.columns(2)
    with col1: homogeneity = st.slider(dissipation_label, 0.1, 5.0, 1.0, 0.1)
    with col2: exploration = st.slider(perturbation_label, 0.001, 0.050, 0.010, 0.001)
    perturbation_value = exploration
    dissipation_value = homogeneity
    scenario_name = "用户兴趣"

result = engine.analyze(perturbation=perturbation_value, dissipation=dissipation_value, activity_level=1.0)

# --- Dashboard ---
st.subheader(f"📊 {scenario_name} 实时分析")
col1, col2, col3 = st.columns(3)
with col1: st.metric(label="VMN (活性维持数)", value=f"{result.current_vmn:.4f}", delta=f"Threshold: {result.threshold_vmn:.4f}")
with col2: st.metric(label="系统状态", value="🟢 健康 (SAFE)" if result.is_safe else "🔴 危险 (CRITICAL)")
with col3: st.metric(label="安全裕度" if result.is_safe else "距离崩溃", value=f"{result.safety_margin:.1%}" if result.is_safe else f"{result.time_to_collapse:.2f} 单位时间")

# --- PDF Export Functionality ---
def generate_pdf_report():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=16)
    pdf.cell(200, 10, txt=f"SRIE Analysis Report: {scenario_name}", ln=True, align='C')
    pdf.ln(10)
    
    pdf.set_font("Helvetica", size=12)
    pdf.cell(200, 10, txt=f"Date: {datetime.now().strftime('%Y-%m-%d')}", ln=True)
    pdf.cell(200, 10, txt=f"VMN Value: {result.current_vmn:.4f}", ln=True)
    pdf.cell(200, 10, txt=f"Status: {'SAFE' if result.is_safe else 'CRITICAL'}", ln=True)
    pdf.cell(200, 10, txt=f"Threshold: {result.threshold_vmn:.4f}", ln=True)
    pdf.ln(5)
    
    pdf.set_font("Helvetica", size=10)
    if result.is_safe:
        pdf.multi_cell(0, 10, txt=f"Conclusion: System is healthy. Safety margin is {result.safety_margin:.1%}.")
    else:
        pdf.multi_cell(0, 10, txt=f"Conclusion: System is at risk! Time to collapse: {result.time_to_collapse:.2f} units.")
        pdf.multi_cell(0, 10, txt=f"Prescription: Increase perturbation to at least {result.required_perturbation:.4f}.")
    
    return pdf.output(dest='S').encode('latin-1')

pdf_bytes = generate_pdf_report()
st.download_button(
    label="📥 下载 PDF 分析报告",
    data=pdf_bytes,
    file_name=f"SRIE_Report_{scenario_name.replace(' ', '_')}.pdf",
    mime="application/pdf",
    use_container_width=True
)

st.markdown("---")
st.caption("Powered by SRIE-Core v0.1 | 统一动力学理论验证平台")