# -*- coding: utf-8 -*-
"""
格雷厄姆《证券分析》交互式学习系统 - 主菜单
Benjamin Graham's Security Analysis Learning System
"""

import streamlit as st
import sys
import os

# 获取当前脚本所在目录并添加到sys.path
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

# 设置页面配置
st.set_page_config(
    page_title="格雷厄姆《证券分析》学习系统",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS样式
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2.5rem 2rem;
        border-radius: 12px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    .main-header h1 {
        color: white !important;
        font-size: 2.2rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }
    .main-header p {
        color: rgba(255, 255, 255, 0.95) !important;
        font-size: 1.1rem;
        margin: 0.5rem 0;
    }
    .chapter-card {
        background: #ffffff;
        border: 2px solid #e0e0e0;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    }
    .chapter-card:hover {
        border-color: #667eea;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.2);
        transform: translateY(-2px);
    }
    .stButton button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.8rem 1.5rem;
        font-weight: 600;
        transition: all 0.2s ease;
    }
    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
    }
    .stSidebar {
        background: #f8f9fa;
    }
</style>
""", unsafe_allow_html=True)

# 初始化会话状态
if "current_chapter" not in st.session_state:
    st.session_state.current_chapter = None

# 章节信息
CHAPTERS = [
    {
        "id": "0",
        "title": "总·格雷厄姆证券分析学习系统",
        "icon": "📚",
        "description": "格雷厄姆核心投资原则、分析方法与实战应用的综合学习系统。包含安全边际、内在价值、盈利稳定性等5大核心原则，以及7大估值公式、术语词典和互动习题。",
        "tags": ["核心原则", "分析公式", "习题测试"],
        "level": "基础"
    },
    {
        "id": "1",
        "title": "《证券分析》交互式学习网站",
        "icon": "📘",
        "description": "基于本杰明·格雷厄姆经典著作开篇章节的交互式学习。涵盖内在价值、安全边际、投资vs投机、市场先生等核心概念，配有现代案例和互动测验。",
        "tags": ["核心概念", "现代案例", "互动测验"],
        "level": "入门"
    },
    {
        "id": "2",
        "title": "格雷厄姆的固定价值投资智慧",
        "icon": "💰",
        "description": "深入理解格雷厄姆关于固定价值类投资的核心原则。重点讲解债券投资的首要目标是避免损失，以及四大基本原则：安全性基于支付能力而非抵押品、以萧条期为考察基础等。",
        "tags": ["固定价值投资", "债券投资", "核心理论"],
        "level": "进阶"
    },
    {
        "id": "3",
        "title": "格雷厄姆债券投资原则",
        "icon": "📊",
        "description": "基于《证券分析》债券投资章节的学习平台。通过交互式学习、案例分析和自我测验，掌握纯粹投资的核心原则。包含收益覆盖倍数计算器等实用工具。",
        "tags": ["债券投资", "收益覆盖", "计算器"],
        "level": "进阶"
    },
    {
        "id": "4",
        "title": "证券分析：收入债券与担保债券",
        "icon": "📈",
        "description": "深入理解收入债券和担保债券的特点、风险与优势。收入债券利息支付非强制性，担保债券安全性取决于担保方信用。结合现代案例（Chesapeake Energy、Apple等）理解理论应用。",
        "tags": ["收入债券", "担保债券", "现代案例"],
        "level": "高级"
    },
    {
        "id": "5",
        "title": "所持投资的管理",
        "icon": "📉",
        "description": "基于《证券分析》第八章，讲述投资者不应将任何证券视为永久持有。必须定期审查持仓，当安全边际受损时果断调换。包含通用电气、柯达、BP等历史案例。",
        "tags": ["投资管理", "定期审查", "调换策略"],
        "level": "中级"
    },
    {
        "id": "6",
        "title": "高级证券",
        "icon": "🔷",
        "description": "讲解可转换债券、认股权证、参与型证券、价值被低估证券等高级证券类型。包含转换平价、稀释保护条款、对冲操作等核心概念，以及特斯拉、IBM、软银等现代案例。",
        "tags": ["可转换债券", "认股权证", "对冲操作"],
        "level": "高级"
    },
    {
        "id": "7",
        "title": "普通股投资理论",
        "icon": "📈",
        "description": "深度剖析普通股投资理论的演变：从注重有形资产、稳定收益的旧理论，到完全基于未来收益预期的新纪元理论。批判新纪元理论的致命缺陷，强调投资与投机的界限。",
        "tags": ["投资理论演变", "新纪元理论", "分散化投资"],
        "level": "进阶"
    },
    {
        "id": "8",
        "title": "损益表分析",
        "icon": "📊",
        "description": "格雷厄姆强调损益表是分析企业盈利能力的最重要工具，但也最容易受到会计操纵影响。讲解如何穿透会计数字、识别虚假收入、理解折旧与摊销的真实性。",
        "tags": ["损益表", "会计操纵", "每股收益"],
        "level": "中级"
    },
    {
        "id": "9",
        "title": "资产负债分析",
        "icon": "📋",
        "description": "格雷厄姆认为股票的账面价值和清算价值是其内在价值的底线。讲解净流动资产价值（NCAV）、资本结构与杠杆效应、收益来源质量分析等核心概念。",
        "tags": ["账面价值", "清算价值", "资本结构"],
        "level": "中级"
    }
]

# 首页
def home_page():
    """首页"""
    st.markdown("""
    <div class="main-header">
        <h1>📚 格雷厄姆《证券分析》交互式学习系统</h1>
        <p><strong>Benjamin Graham's Security Analysis Learning System</strong></p>
        <p>基于本杰明·格雷厄姆经典著作的全方位学习平台</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # 章节网格布局
    st.markdown("## 📖 选择学习章节")

    col1, col2, col3 = st.columns(3)

    for i, chapter in enumerate(CHAPTERS):
        col_idx = i % 3

        with [col1, col2, col3][col_idx]:
            with st.container():
                st.markdown(f"""
                <div class="chapter-card">
                    <h3>{chapter['icon']} {chapter['title']}</h3>
                    <p style="font-size: 0.9em; color: #666;">{chapter['description']}</p>
                    <p>
                    """.format(**chapter), unsafe_allow_html=True)

                # 显示标签
                for tag in chapter['tags']:
                    st.caption(f"#{tag}")

                # 按钮跳转
                if st.button(f"开始学习 {chapter['id']}", key=f"chapter_{chapter['id']}"):
                    st.session_state.current_chapter = chapter['id']
                    st.rerun()

                st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("---")

    # 学习建议
    col1, col2 = st.columns(2)

    with col1:
        st.info("""
        ### 🎯 推荐学习路径

        **初学者路径**:
        1. 章节 1 - 核心概念入门
        2. 章节 0 - 系统学习
        3. 章节 2 - 固定价值投资

        **进阶路径**:
        1. 章节 7 - 普通股投资理论
        2. 章节 8 - 损益表分析
        3. 章节 9 - 资产负债分析

        **高级路径**:
        1. 章节 3 - 债券投资原则
        2. 章节 4 - 收入债券与担保债券
        3. 章节 6 - 高级证券
        """)

    with col2:
        st.success("""
        ### 🎓 学习目标

        通过本系统，您将能够：

        ✅ 深入理解格雷厄姆的核心投资哲学
        ✅ 掌握证券分析的基本方法
        ✅ 区分投资与投机的本质区别
        ✅ 运用安全边际原则评估投资
        ✅ 识别会计操纵和虚假收益
        ✅ 通过实战案例加深理解
        ✅ 完成测验检验学习成果
        """)

# 章节页面
def chapter_page(chapter_id):
    """显示指定章节"""
    chapter = next((c for c in CHAPTERS if c['id'] == chapter_id), None)

    if not chapter:
        st.error("未找到该章节")
        return

    # 返回按钮
    if st.button("← 返回首页"):
        st.session_state.current_chapter = None
        st.rerun()

    st.markdown("---")

    # 尝试导入并运行对应章节
    try:
        import importlib
        chapter_module = importlib.import_module(f"{chapter_id}")
        if hasattr(chapter_module, 'main'):
            chapter_module.main()
        elif hasattr(chapter_module, 'render_chapter'):
            chapter_module.render_chapter()
        else:
            st.warning(f"章节 {chapter['title']} 正在开发中...")
    except Exception as e:
        st.error(f"加载章节失败: {e}")
        st.info("该章节可能需要单独运行，请尝试点击以下链接：")

        # 提供单独运行的提示
        st.code(f"streamlit run {chapter_id}.py", language="bash")

# 侧边栏
def sidebar():
    """侧边栏"""
    st.sidebar.markdown("""
    ### 📚 导航

    **当前章节**:
    """, unsafe_allow_html=True)

    if st.session_state.current_chapter:
        chapter = next((c for c in CHAPTERS if c['id'] == st.session_state.current_chapter), None)
        if chapter:
            st.sidebar.success(f"{chapter['icon']} {chapter['title']}")
    else:
        st.sidebar.info("首页")

    st.sidebar.markdown("---")

    st.sidebar.markdown("""
    ### 📖 所有章节

    快速跳转到任意章节：
    """)

    for chapter in CHAPTERS:
        if st.sidebar.button(f"{chapter['icon']} {chapter['title']}", key=f"sidebar_{chapter['id']}"):
            st.session_state.current_chapter = chapter['id']
            st.rerun()

    st.sidebar.markdown("---")

    st.sidebar.markdown("""
    ### ℹ️ 关于

    本系统基于本杰明·格雷厄姆
    《证券分析》原著制作

    价值投资的经典之作
    """, unsafe_allow_html=True)

    st.sidebar.markdown("---")
    st.sidebar.caption("Created with Streamlit")

# 主程序
def main():
    """主程序"""
    sidebar()

    if st.session_state.current_chapter is None:
        home_page()
    else:
        chapter_page(st.session_state.current_chapter)

if __name__ == "__main__":
    main()
