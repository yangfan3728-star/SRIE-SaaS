# SRIE-SaaS: 系统生存预测与干预平台

**版本**: v0.1  
**核心引擎**: SRIE-Core (Unified Dynamics)  

这是一个基于 **VMN (Vitality Maintenance Number) 统一动力学理论** 的交互式 SaaS 演示平台。
它不仅能告诉你系统“现在”是否健康，还能预测它“何时”崩溃，并给出精确的“救命处方”。

## 🌟 核心功能

1.  **实时健康诊断**：计算系统的 VMN 值，对比临界阈值 ($VMN_c$)，判断安全状态。
2.  **崩溃倒计时 (Time-to-Collapse)**：在系统处于危险区时，精确计算距离活性跌破 5% (彻底崩溃) 的剩余时间。
3.  **智能干预处方 (Intervention Prescription)**：基于最小干预原则，计算出将系统拉回安全区所需的最小“正向扰动”增量。
4.  **多领域适配**：
    *   🎓 **教育 (Cognitive)**：防“填鸭式学习”崩溃，计算最佳休息比。
    *   📈 **金融 (Trust/Market)**：市场崩盘预警，计算救市所需的最小流动性。
    *   📱 **推荐算法 (Interest)**：防信息茧房流失，计算所需的最小探索率。

## 🚀 快速启动

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 运行应用
```bash
streamlit run app.py
```

### 3. 使用
*   打开浏览器访问终端输出的 URL (通常是 http://localhost:8501)。
*   在左侧侧边栏选择您要分析的场景。
*   拖动滑块调整参数，右侧仪表盘将实时响应并显示预测结果。

## 📦 项目结构
```
srie-saas/
├── app.py              # Streamlit Web UI 主程序
├── requirements.txt    # Python 依赖
├── core/               # SRIE-Core 核心引擎
│   └── srie_core.py    # VMN 计算、预测、处方逻辑
└── README.md
```

## 🧪 理论背景
本项目基于 SRIE 自动化实验系统发现的 **“活性维持数 (VMN)”** 规律：
> **VMN = 正向扰动率 (Perturbation) / 负向耗散率 (Dissipation)**
> 
> 当 **VMN < VMN_c** (临界阈值) 时，系统将发生不可逆的“软崩塌” (Soft Collapse)。

## 👤 作者
SRIE Team (Powered by OpenClaw & Agi-SRIE)