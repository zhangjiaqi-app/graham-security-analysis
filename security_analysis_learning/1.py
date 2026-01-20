"""《证券分析》交互式学习网站基于本杰明·格雷厄姆的经典著作开篇章节"""
import streamlit as st
import re

# ============================================
# 数据准备 (保留1.py的内容)
# ============================================

# 格雷厄姆的核心思想定义
CORE_CONCEPTS = {
    "内在价值": {
        "definition": "内在价值是由资产、收益、股息、前景等事实决定的，但这些事实本身只能提供一个大致的判断基础。",
        "explanation": "格雷厄姆明确指出，'内在价值'不是一个可以精确计算的数字，而是一个估算范围。由于未来具有不确定性，任何估值都必须包含对定性因素和未来变化的主观判断，因此内在价值应被视为一个区间值，而非点估计。"
    },
    "安全边际": {
        "definition": "市场价格显著低于保守估算的内在价值时所形成的缓冲空间。",
        "explanation": "安全边际是格雷厄姆投资哲学的基石，即'以50美分买1美元'。它为投资者提供了抵御预测错误、市场波动和意外事件的保护。只有当买入价格远低于内在价值时，投资才是安全的。"
    },
    "投资 vs. 投机": {
        "definition": "投资必须满足两个条件：（1）基于详尽分析；（2）确保本金安全并获得满意回报。投机则不具备这些特点。",
        "explanation": "格雷厄姆严格区分了投资和投机。即使持有'债券'或追求'长期持有'，如果缺乏严谨分析，也不构成投资。真正的投资建立在深入分析、本金保护和满意回报三个支柱之上。"
    },
    "市场先生": {
        "definition": "市场每日报价如同一个情绪极端的朋友——有时极度乐观（高价买入），有时极度悲观（低价卖出）。",
        "explanation": "格雷厄姆用'市场先生'比喻说明市场价格由群体心理驱动，常偏离内在价值。聪明的投资者不应被其情绪左右，而应利用其非理性：在其悲观时买入，在其狂热时卖出，始终以自身独立估值为决策依据。"
    }
}

# 近期市场案例（保留与格雷厄姆核心观点契合的案例）
MODERN_CASES = [
    {
        "title": "价值股的长期表现",
        "description": "历史数据显示，具有低市盈率、低市净率的价值股长期表现往往优于高估值的成长股。这与格雷厄姆强调的'安全边际'原则一致。",
        "link": "格雷厄姆认为，以低于内在价值的价格购买证券是获得长期稳定回报的关键。价值股的低估值提供了天然的安全边际，符合其投资哲学。",
        "concepts": ["安全边际", "内在价值"]
    },
    {
        "title": "债券投资的安全性考量",
        "description": "在利率上升环境中，高质量债券的收益率上升，为投资者提供了更好的安全边际和固定收益保障。",
        "link": "格雷厄姆强调债券投资必须基于发行人的财务实力而非债券名称。高质量债券在保守估值下购买，符合其本金安全和满意回报的原则。",
        "concepts": ["安全边际", "投资 vs. 投机"]
    }
]

# 测验问题和答案（保留与格雷厄姆核心观点直接相关的问题）
QUIZ_QUESTIONS = [
    {
        "question": "格雷厄姆认为'内在价值'是一个精确的数字吗？为什么？",
        "answer": "不是。格雷厄姆明确指出，'内在价值'不是一个可以精确计算的数字，而是一个估算范围。由于未来具有不确定性，任何估值都必须包含对定性因素和未来变化的主观判断，因此内在价值应被视为一个区间值，而非点估计。"
    },
    {
        "question": "根据格雷厄姆的定义，投资与投机的根本区别在哪里？",
        "answer": "根本区别在于是否满足两个条件：（1）基于详尽分析；（2）确保本金安全并获得满意回报。如果一项操作缺乏严谨分析，即使买入的是债券，也可能因违约风险而损失本金；同样，'长期持有'若建立在错误估值上，也不构成投资。"
    },
    {
        "question": "'安全边际'原则的核心意义是什么？",
        "answer": "安全边际是格雷厄姆投资哲学的核心，即以低于内在价值的价格购买证券，为投资者提供缓冲。安全边际越大，投资就越安全，潜在回报也越高。"
    },
    {
        "question": "'市场先生'这个比喻想要说明什么？投资者应该如何对待'市场先生'的情绪化报价？",
        "answer": "'市场先生'比喻市场每日报价如同一个情绪极端的朋友。格雷厄姆借此说明：市场价格由群体心理驱动，常偏离内在价值。聪明的投资者不应被其情绪左右，而应利用其非理性：在其悲观时买入，在其狂热时卖出。"
    },
    {
        "question": "在格雷厄姆看来，一个'稳健的投资'必须满足哪些基本条件？",
        "answer": "必须满足两个基本条件：（1）基于详尽分析；（2）确保本金安全并能获得满意的回报。任何不满足这两个条件的操作都应被视为投机。"
    }
]

# PDF 原始文本内容（精简保留格雷厄姆核心观点）
PDF_CONTENT = """证券分析第一章 证券分析的范围和局限
证券分析由三个功能组成：描述功能、选择功能和评判功能。描述功能意在将重要的事实联系起来并加以说明；选择功能意在决定证券应买入、卖出或持有；评判功能意在判断一种证券是否具有投资价值。
证券分析的基础在于，证券的价值必须通过资产、收益、股息和前景等因素来确定。但这些事实本身只能提供一个大致的判断基础，精确的估值是不可能的。内在价值不是固定不变的，它会随着商业条件的变化而波动。由于未来的不确定性，任何估值都必然包含一定的主观判断。

第二章 投资与投机的区别
投资必须满足两个基本条件：（1）经过详尽的分析；（2）确保本金安全并能获得满意的回报。任何不满足这两个条件的操作，无论其形式如何，都应被视为投机。
债券的安全性并非来自其名称，而来自发行人的财务实力。即使被称为"债券"，如果发行人的偿债能力不足，也无法保证本金安全。

第三章 投资者的态度
防御型投资者的首要目标是避免重大损失。他们应优先选择那些财务状况稳健、有稳定分红历史的公司。
进取型投资者愿意投入更多的时间和精力来研究，以获得超过平均水平的回报。他们可以在市场被过度低估时选择那些被忽视的优质证券。
市场先生的寓言：想象你拥有一家小型企业的部分股权，而你的合伙人是一位情绪波动很大的人，我们称他为"市场先生"。每天，市场先生都会提出一个价格，他的情绪反复无常。
聪明的应对：作为投资者，你应该利用市场先生的情绪，而不是被他左右。当他悲观时，你可以低价买入；当他狂热时，你可以高价卖出。

第四章 证券分析的要素
安全边际是格雷厄姆投资哲学的核心。简而言之，就是以低于内在价值的价格购买证券，从而为投资者提供缓冲。安全边际越大，投资就越安全。
定量因素是证券分析的基础，包括资产负债表、损益表、现金流等财务数据。定性因素同样重要，但具有较大的主观性。

第五章 分析的具体应用
一个稳健的债券投资必须满足两个基本条件：（1）发行人具备充足的偿债能力；（2）债券契约提供充分的法律保护。
选择普通股时，应重点关注盈利的稳定性、财务状况的稳健性、股息的连续性和股价的合理估值。"""


# ============================================
# 页面函数 (采用2.py的结构)
# ============================================

def home_page():
    """首页"""
    st.title("📚 1.《证券分析》交互式学习网站")
    st.markdown("---")
    st.markdown("""
    ## 欢迎来到价值投资的殿堂
    本网站旨在帮助你深入理解本杰明·格雷厄姆的经典著作《证券分析》的开篇章节。

    通过结构化的内容、现代案例和互动测验，你将掌握格雷厄姆提出的核心投资理念：
    - **内在价值** - 证券的真实价值
    - **安全边际** - 投资的护城河
    - **投资 vs. 投机** - 关键的区别
    - **市场先生** - 理解市场情绪

    请使用顶部导航栏探索各个模块！
    """)
    st.markdown("---")
    st.subheader("💭 格雷厄姆名言")
    quotes = [
        '"投资操作是基于详尽的分析，承诺本金安全并能获得满意回报的操作。不符合这些要求的操作都是投机。"',
        '"聪明的投资者总是以50美分购买价值1美元的资产。"',
        '"市场先生是你的仆人，而不是你的导师。"',
        '"安全边际是价值投资的基石，没有它，任何投资都缺乏保障。"'
    ]
    for quote in quotes:
        st.info(quote)


def core_concepts_page():
    """核心概念页面"""
    st.title("🧠 核心概念")
    st.markdown("---")
    st.markdown(""" 
    格雷厄姆在《证券分析》中阐述了多个核心投资概念。以下是其中最重要的四个概念： 
    """)
    for concept_name, concept_data in CORE_CONCEPTS.items():
        with st.expander(f"### {concept_name}", expanded=False):
            st.markdown(f"**定义：** {concept_data['definition']}")
            st.markdown("---")
            st.markdown(f"**详解：** {concept_data['explanation']}")


def modern_cases_page():
    """现代案例页面"""
    st.title("📊 现代案例研究")
    st.markdown("---")
    st.markdown(""" 
    格雷厄姆的理论在当今市场依然极具生命力。以下是几个贴合其理论的近期市场案例： 
    """)
    for i, case in enumerate(MODERN_CASES, 1):
        with st.container():
            st.subheader(f"{i}. {case['title']}")
            st.markdown("**案例描述：**")
            st.markdown(case['description'])
            st.markdown("---")
            st.markdown("**与格雷厄姆理论的链接：**")
            st.markdown(case['link'])
            st.markdown("**相关核心概念：**")
            for concept in case['concepts']:
                st.info(f"• {concept}")
            st.markdown("---")
            st.markdown("")


def interactive_quiz_page():
    """互动测验页面 (采用2.py的结构)"""
    st.title("📝 互动测验")

    # 初始化会话状态
    if 'current_question' not in st.session_state:
        st.session_state.current_question = 0
    if 'quiz_completed' not in st.session_state:
        st.session_state.quiz_completed = False
    if 'user_answers' not in st.session_state:
        st.session_state.user_answers = {}

    total_questions = len(QUIZ_QUESTIONS)

    # 显示进度
    progress = (st.session_state.current_question + 1) / total_questions
    st.progress(progress, text=f"问题 {st.session_state.current_question + 1} / {total_questions}")
    st.markdown("---")

    if st.session_state.quiz_completed:
        # 测验完成总结
        st.success("🎉 恭喜！你已经完成了所有问题！")
        st.markdown("以下是你的答案回顾：")
        for i, q in enumerate(QUIZ_QUESTIONS, 1):
            with st.expander(f"问题 {i}", expanded=False):
                st.markdown(f"**问题**: {q['question']}")
                st.markdown("---")
                st.markdown("**答案**:")
                st.markdown(q['answer'])

        if st.button("🔄 重新开始测验"):
            st.session_state.current_question = 0
            st.session_state.quiz_completed = False
            st.session_state.user_answers = {}
            st.rerun()
    else:
        # 显示当前问题
        current_q = QUIZ_QUESTIONS[st.session_state.current_question]
        st.markdown(f"### 问题 {st.session_state.current_question + 1}")
        st.markdown(current_q['question'])
        st.markdown("---")

        # 用户输入
        user_answer = st.text_area(
            "你的答案（写下你的理解，然后点击查看正确答案）:",
            height=150,
            key=f"q_{st.session_state.current_question}"
        )

        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("✅ 查看答案", use_container_width=True, type="primary"):
                if user_answer:
                    st.session_state.user_answers[st.session_state.current_question] = user_answer
                st.markdown("---")
                st.markdown("### ✨ 正确答案")
                st.markdown(current_q['answer'])
                st.success("好好消化这个答案，然后继续下一个问题！")
                st.markdown("---")

        # 导航按钮
        col_prev, col_next = st.columns(2)
        with col_prev:
            if st.button("⬅️ 上一题") and st.session_state.current_question > 0:
                st.session_state.current_question -= 1
                st.rerun()
        with col_next:
            if st.button("下一题 ➡️"):
                st.session_state.current_question += 1
                if st.session_state.current_question >= total_questions:
                    st.session_state.quiz_completed = True
                st.rerun()


def explore_text_page():
    """原文探索页面"""
    st.title("📖 探索原始文本")
    st.markdown("---")
    st.markdown(""" 
    在此页面，你可以搜索和浏览《证券分析》的原始文本内容。 
    """)
    search_term = st.text_input("🔍 搜索关键词：", placeholder="输入关键词搜索...")
    if search_term:
        highlighted_content = re.sub(
            f'({re.escape(search_term)})',
            r'**\1**',
            PDF_CONTENT,
            flags=re.IGNORECASE
        )
        matches = len(re.findall(re.escape(search_term), PDF_CONTENT, flags=re.IGNORECASE))
        st.info(f"找到 {matches} 处匹配")
        st.markdown(highlighted_content)
    else:
        st.markdown(PDF_CONTENT)


# ============================================
# 主应用 (采用2.py的结构)
# ============================================

def main():
    """主程序"""
    st.set_page_config(
        page_title="1.《证券分析》学习网站",
        page_icon="📚",
        layout="wide"
    )

    # 初始化会话状态
    if "page_1" not in st.session_state:
        st.session_state.page_1 = "🏠 首页"

    # 顶部导航 - 使用 pills 组件
    st.markdown("""
    <style>
    .top-nav-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 0.8rem 1rem;
        border-radius: 8px;
        margin-bottom: 1rem;
        box-shadow: 0 2px 8px rgba(102, 126, 234, 0.15);
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="top-nav-container">', unsafe_allow_html=True)

    # 章节导航按钮
    cols = st.columns(5)
    page_options = ["🏠 首页", "🧠 核心概念", "📊 现代案例", "📝 互动测验", "📖 原文探索"]
    for i, option in enumerate(page_options):
        col_idx = i % 5
        with cols[col_idx]:
            is_selected = (st.session_state.page_1 == option)
            if st.button(option, key=f"nav_1_{i}", use_container_width=True,
                         type="primary" if is_selected else "secondary"):
                st.session_state.page_1 = option
                st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

    # 路由到不同页面
    if st.session_state.page_1 == "🏠 首页":
        home_page()
    elif st.session_state.page_1 == "🧠 核心概念":
        core_concepts_page()
    elif st.session_state.page_1 == "📊 现代案例":
        modern_cases_page()
    elif st.session_state.page_1 == "📝 互动测验":
        interactive_quiz_page()
    elif st.session_state.page_1 == "📖 原文探索":
        explore_text_page()


def render_chapter():
    """渲染本章节的主页面（供 main.py 调用）"""
    main()


if __name__ == "__main__":
    main()