import streamlit as st

# 设置页面配置
st.set_page_config(
    page_title="4.证券分析：收入债券与担保债券",
    page_icon="📊",
    layout="wide"
)

# 初始化会话状态
if "page_4" not in st.session_state:
    st.session_state.page_4 = "🏠 课程介绍"
if "current_question" not in st.session_state:
    st.session_state.current_question = 0
if "quiz_completed" not in st.session_state:
    st.session_state.quiz_completed = False
if "user_answers" not in st.session_state:
    st.session_state.user_answers = {}

# ============================================================================#
# 数据定义
# ============================================================================#

# 首页核心原则摘要
CORE_PRINCIPLES_HOME = [
    {
        "title": "收入债券：收益绑定型债务",
        "description": "利息支付非强制，仅在公司有足够收益时才支付，是介于债与股之间的高风险工具。"
    },
    {
        "title": "担保债券：信用转移型债务",
        "description": "其安全性完全取决于第三方担保方的信用状况，而非发行人本身。"
    },
    {
        "title": "警惕“母公司幻觉”",
        "description": "母公司的强大不等于子公司债券的安全，除非有明确的法律担保。"
    },
    {
        "title": "隐形债务同样致命",
        "description": "长期租赁等固定费用虽不在资产负债表上，但对偿债能力影响巨大。"
    }
]

# 核心理论详解
CORE_THEORY = {
    "income_bond": {
        "title": "收入债券 (Income Bond)",
        "definition": "一种特殊类型的债券，其利息支付不是强制性的，只有当发行公司有足够收益时才必须支付利息。",
        "core_features": [
            "利息支付非强制性：只有公司有足够收益时才支付，否则可以不付",
            "法律地位类似普通债券：有明确到期日，可要求偿还本金",
            "现金流权利类似优先股：股息支付也非强制",
            "通常在公司财务困难、实施重组计划时发行"
        ],
        "risks_advantages": {
            "风险": [
                "利息支付完全依赖公司未来盈利能力",
                "投资价值主要取决于公司未来的经营前景（情境价值）",
                "通常不具备投资级品质",
                "保障倍数要求更高（最低安全标准2.5倍）"
            ],
            "优势": [
                "在公司复苏时期，投资者可能获得高于普通债券的回报",
                "利息可累积，未来盈利时必须支付累积利息",
                "介于债券和股权之间的灵活风险收益结构"
            ]
        },
        "graham_warning": "格雷厄姆警示：绝大多数收入债券不具备投资级品质，因为它们通常在公司财务困难时发行。分析时必须采用保守方法，将其利息计入固定费用。"
    },
    "guaranteed_bond": {
        "title": "担保债券 (Guaranteed Bond)",
        "definition": "指由第三方（担保方）为债券的本金和/或利息支付提供担保的债券。",
        "core_features": [
            "价值完全取决于担保方的信用状况和履约能力",
            "担保方可能是母公司、其他企业或政府机构",
            "分为联合担保（多家担保方连带责任）和单一担保",
            "担保条款的具体内容至关重要"
        ],
        "risks_advantages": {
            "风险": [
                "担保可能存在重大缺陷（如只担保利息不担保本金）",
                "担保可能因超出权限等原因被判无效",
                "担保期限可能有限",
                "市场可能错误定价（被担保债券收益率异常高于担保方自身债券）"
            ],
            "advantages": [
                "安全性等同于担保方直接发行的债券",
                "联合担保提供了多重安全保障",
                "可以绕过担保方自身的发行限制"
            ]
        },
        "graham_warning": "格雷厄姆警示：绝不能想当然地认为担保债券是安全的。必须深入研究担保方的信用、担保条款的具体内容，警惕市场可能存在的错误定价。"
    },
    "hidden_liabilities": {
        "title": "隐形债务：租赁合同的威力",
        "content": """
        对于零售、剧院等依赖特定地点的公司，长期租赁合同产生的固定租金是一项巨大的、实质性的固定费用。
        这笔债务通常不会出现在资产负债表上（作为经营性租赁），但会直接体现在损益表中。
        如果不将其视为固定费用进行分析，会严重高估公司的真实偿债能力和财务稳健性。
        文中的经典案例是联合雪橇商店（United Cigar Stores），其巨额租赁债务最终导致了破产。
        """
    }
}

# 现代案例研究 (替代原现代案例)
MODERN_CASE_STUDIES = [
    {
        "name": "收入债券的现代对应物：PIK条款",
        "concept": "收入债券利息支付非强制性的特征在现代金融中以PIK（Payment-in-Kind）条款的形式存在。",
        "cases": [
            {
                "name": "Chesapeake Energy（2020年）",
                "description": "美国页岩油生产商在破产重组前，其部分债务包含了PIK特性。投资者同意将应计利息转换为额外的债务本金或股权，而不是立即收取现金。",
                "connection": "这与收入债券'收益不足则不付息'的逻辑高度一致——将债权人的利益与公司的未来盈利能力深度绑定。"
            }
        ]
    },
    {
        "name": "担保债券的现代对应物：企业集团内部担保",
        "concept": "担保债券在当代最典型的应用是在大型企业集团内部，由实力雄厚的母公司为其子公司发行的债券提供担保。",
        "cases": [
            {
                "name": "苹果公司（Apple Inc.）- 企业层面",
                "description": "苹果公司多次为其海外子公司（如Apple Finance International）发行的债券提供无条件、不可撤销的担保。投资者购买这些子公司债券，实际上是在押注苹果母公司的信用。",
                "connection": "体现了'担保人信用决定债券价值'的原则，安全性等同于苹果直接发行的债券。"
            },
            {
                "name": "通用汽车（General Motors）- 历史案例",
                "description": "在2008年金融危机前，通用汽车金融公司（GMAC，后更名为Ally Financial）发行的大量债券都由通用汽车母公司提供担保。这使得GMAC能够以接近母公司的信用评级进行融资，直到母公司自身陷入危机。",
                "connection": "这个案例完美诠释了格雷厄姆的双重警示：一方面，担保确实能提升子公司的信用；另一方面，一旦母公司信用恶化，担保的价值也会随之消失，甚至可能加速母公司的财务困境。"
            }
        ]
    }
]

# 互动测验问答 (将原选择题改为问答题)
QUIZ_QUESTIONS = [
    {
        "question": "收入债券最核心的特征是什么？它与普通债券和优先股有何异同？",
        "answer": """
        **最核心的特征**：利息支付的非强制性。只有当公司有足够收益时，才必须支付利息；若无收益，则可以不付。

        **与普通债券的异同**：
        - 同：都有明确的到期日，法律上都有权要求偿还本金。
        - 异：普通债券的利息是强制性支付的，而收入债券不是。

        **与优先股的异同**：
        - 同：股息/利息支付都不是强制性的，都依赖于公司盈利。
        - 异：优先股通常没有到期日，而收入债券有明确的到期日。
        """
    },
    {
        "question": "为什么格雷厄姆认为绝大多数收入债券不具备投资级品质？投资者在分析时应采取何种保守方法？",
        "answer": """
        **原因**：因为收入债券通常是在公司财务困难、实施重组计划时发行的。与其相关的公司信用状况往往不佳，存在收益不足的风险。因此，其投资价值主要取决于公司未来的经营前景（情境价值），而非其法定权利。

        **保守分析方法**：在计算固定费用保障倍数时，应将收入债券的利息视为固定费用的一部分。这确保了对所有债权人的偿付能力评估是全面和审慎的，并要求其保障倍数达到更高的安全标准（如2.5倍）。
        """
    },
    {
        "question": "担保债券的价值完全取决于什么？投资者在购买前必须特别注意哪些潜在风险？",
        "answer": """
        **价值取决于**：担保方的信用状况和履约能力。

        **必须注意的潜在风险**：
        1. **担保条款缺陷**：例如，只担保利息而不担保本金，或者担保期限有限。
        2. **担保有效性风险**：历史上曾有案例（如1915年Wabash案），因担保超出权限等原因被判无效。
        3. **市场错误定价**：有时被担保债券的收益率会异常地高于担保方自身发行的债券，这可能预示着市场对担保有效性的担忧。
        """
    },
    {
        "question": "什么是“联合担保”？它对债券持有人意味着什么？",
        "answer": """
        **联合担保**：指由多家公司共同为同一笔债券提供担保。

        **对持有人的意义**：这意味着每一家担保公司都对债券的全部债务负有**连带责任**，而不仅仅是对自己承诺的那部分负责。如果一家担保方无法履约，债权人可以向其他任何一家或多家担保方追索全部债务，从而提供了多重安全保障。
        """
    },
    {
        "question": "为什么不能仅仅因为一家实力雄厚的母公司拥有某家子公司，就认为该子公司的债券是安全的？请用格雷厄姆的理论解释。",
        "answer": """
        因为除非母公司**明确提供了担保**或通过**租赁合同**等方式承担了子公司的债务，否则母公司**没有法律义务**为子公司的债务负责。

        如果子公司经营失败，母公司可能会选择放弃它，让其破产，从而将损失转嫁给子公司的债权人。格雷厄姆强调，投资决策必须基于**法律事实**，而非模糊的“关联”或“支持”的预期。文中的案例是联合制药公司的债券，尽管其母公司实力强大且盈利丰厚，但由于未提供担保，当其旗下药店因高额租金陷入困境时，其债券价格暴跌。
        """
    },
    {
        "question": "为什么租赁合同在分析某些公司（如零售、剧院）的债券时，其重要性等同于甚至超过显性债务？",
        "answer": """
        因为对于这类公司，长期租赁产生的**固定租金支付义务**是一项巨大的、实质性的固定费用。然而，这笔债务通常不会出现在资产负债表上（作为经营性租赁），只体现在损益表中。

        如果不将其视为固定费用进行分析，会严重高估公司的真实偿债能力和财务稳健性。格雷厄姆指出，这种“隐形债务”往往是压垮看似健康的公司的最后一根稻草，如联合雪橇商店的案例所示。
        """
    },
    {
        "question": "综合来看，格雷厄姆对收入债券和担保债券的投资建议的核心思想是什么？",
        "answer": """
        格雷厄姆的建议核心是**极其谨慎和注重细节**。

        - **对于收入债券**：应将其视为一种**投机性工具**，其价值取决于公司未来的复苏前景。分析时必须采用保守的方法，将其利息计入固定费用，并确保有足够的保障倍数。
        - **对于担保债券**：**绝不能想当然地认为其安全**。必须深入研究担保方的信用、担保条款的具体内容，并警惕市场可能存在的错误定价。安全性的唯一来源是担保方的信用，而非发行人的故事。
        """
    }
]

# 格雷厄姆的关键警示 (用于总结页)
GRAHAM_WARNINGS = [
    "永远不要想当然地认为母公司的存在就保证了子公司的债券安全——除非有明确的担保或其他法律约束。",
    "收入债券应被视为投机性工具，其价值主要取决于公司未来的复苏前景而非法定权利。",
    "租赁合同对零售、剧院等公司的债券分析至关重要——长期租赁是巨大的固定费用，往往超过显性债务。",
    "担保债券的安全性完全取决于担保方的信用，必须仔细审查担保条款的具体内容。",
    "绝不能仅仅因为收益率高就购买债券——要问自己：高收益是否真正补偿了承担的风险？",
    "在分析收入债券时，应将其利息计入固定费用，确保有足够的保障倍数（最低安全标准2.5倍）。"
]


# ============================================================================#
# 页面函数
# ============================================================================#

def home_page():
    """首页"""
    st.title("📊 4.证券分析：收入债券与担保债券")
    st.markdown(""" --- """)

    # 简介部分
    st.markdown("""
    ### 为什么理解这两种债券对价值投资者至关重要？
    收入债券和担保债券代表了债券市场中两种极端的类型。收入债券将债权人的利益与公司的未来盈利能力深度绑定，
    而担保债券的安全性完全取决于第三方的信用状况。理解这两类债券的特点、风险和分析方法，
    是价值投资者识别市场错误定价、规避重大损失的核心技能。

    本课程基于本杰明·格雷厄姆《证券分析》经典章节，结合现代金融实践案例，帮助您深入掌握这些概念。
    """)

    st.markdown(""" --- """)

    # 核心思想摘要
    st.markdown("## 📌 核心思想摘要")
    cols = st.columns(2)
    for i, principle in enumerate(CORE_PRINCIPLES_HOME):
        with cols[i % 2]:
            with st.expander(f"### {principle['title']}", expanded=True):
                st.info(principle['description'])


def core_principles_page():
    """核心理论详解页面"""
    st.title("📚 核心理论详解")

    # 收入债券
    concept = CORE_THEORY["income_bond"]
    st.markdown(f"## {concept['title']}")
    st.markdown(f"**定义**: {concept['definition']}")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("核心特征")
        for i, feature in enumerate(concept["core_features"], 1):
            st.write(f"{i}. {feature}")
    with col2:
        st.subheader("风险与优势")
        st.write("**风险：**")
        for risk in concept["risks_advantages"]["风险"]:
            st.write(f"- {risk}")
        st.write("**优势：**")
        for advantage in concept["risks_advantages"]["优势"]:
            st.write(f"- {advantage}")
    st.warning(concept["graham_warning"])
    st.markdown("---")

    # 担保债券
    concept = CORE_THEORY["guaranteed_bond"]
    st.markdown(f"## {concept['title']}")
    st.markdown(f"**定义**: {concept['definition']}")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("核心特征")
        for i, feature in enumerate(concept["core_features"], 1):
            st.write(f"{i}. {feature}")
    with col2:
        st.subheader("风险与优势")
        st.write("**风险：**")
        for risk in concept["risks_advantages"]["风险"]:
            st.write(f"- {risk}")
        st.write("**优势：**")
        for advantage in concept["risks_advantages"]["advantages"]:
            st.write(f"- {advantage}")
    st.warning(concept["graham_warning"])
    st.markdown("---")

    # 隐形债务
    st.markdown(f"## {CORE_THEORY['hidden_liabilities']['title']}")
    st.markdown(CORE_THEORY['hidden_liabilities']['content'])
    st.error("⚠️ 格雷厄姆的警告：资产负债表之外的承诺，可能是真正的定时炸弹！")


def case_studies_page():
    """现代案例研究页面"""
    st.title("🔍 现代案例研究")
    st.markdown("""
    以下是格雷厄姆时代的概念在2020年代金融实践中的典型应用：
    """)
    st.markdown("---")

    for i, case_group in enumerate(MODERN_CASE_STUDIES, 1):
        with st.expander(f"### 案例{i}: {case_group['name']}", expanded=(i == 1)):
            st.markdown(f"**核心概念**: {case_group['concept']}")
            for c in case_group["cases"]:
                st.markdown(f"**{c['name']}**")
                st.markdown(c["description"])
                st.info(f"💡 **与格雷厄姆理论的联系**：{c['connection']}")
            st.markdown("---")


def quiz_page():
    """互动测验页面 (问答题形式)"""
    st.title("📝 互动测验")

    # 进度显示
    total_questions = len(QUIZ_QUESTIONS)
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


def conclusion_page():
    """总结与反思页面"""
    st.title("🎓 总结与反思")
    st.markdown("""
    ## 格雷厄姆智慧的永恒价值
    本杰明·格雷厄姆对收入债券和担保债券的分析，深刻揭示了债券投资中两个关键但常被误解的领域。
    他的核心原则——**穿透法律形式看经济实质、极度重视担保方信用、警惕隐形债务、对收入债券保持高度怀疑**——
    为投资者提供了抵御复杂金融工具诱惑的坚实盾牌。

    ### 这套方法的精髓
    1. **法律形式 ≠ 经济实质**：收入债券名为债，实为股；担保债券的安全性来自第三方，而非发行人。
    2. **细节决定成败**：担保条款的一个字，租赁合同的一个年限，都可能彻底改变投资的安全性。
    3. **保守是最高级的进攻**：将收入债券利息视为固定费用，是避免未来损失的最有效方法。
    4. **独立思考，拒绝幻觉**：“母公司支持”的故事很美，但只有白纸黑字的担保才作数。

    ### 在当今的应用
    格雷厄姆的原则在今天的高收益债、结构化产品和复杂的公司架构中依然闪耀着真理的光芒。
    它们提醒我们，无论金融工具如何创新，**安全边际、深入分析和保守原则**永远是价值投资的基石。
    """)

    st.markdown("---")
    st.markdown("## ⚠️ 格雷厄姆的关键警示")
    for i, warning in enumerate(GRAHAM_WARNINGS, 1):
        st.warning(f"**{i}.** {warning}")

    st.markdown("---")
    st.markdown("""
    ## 🤔 开放性问题
    请思考以下问题：
    - 你最近看到的某个“创新”债券产品，是否符合格雷厄姆对收入债券的描述？
    - 你投资的公司是否有重大的表外租赁负债？你是否将其纳入了偿债能力分析？
    - 一个由知名集团担保的债券，你是否深入研究过担保协议的每一个字？

    **记住格雷厄姆的智慧：在债券投资中，看清真相比追逐收益更重要。**
    """)

    st.success("""
    🎊 感谢你的学习！
    现在的你，已经掌握了格雷厄姆分析复杂债券的核心智慧。
    将这些原则应用到实践中，让你的投资更加稳健、更加理性。
    """)


# ============================================================================#
# 主程序
# ============================================================================#

def main():
    """主程序"""
    # 顶部导航 - 使用 pills 组件
    st.markdown("""
    <style>
    .top-nav-container {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 0.8rem 1rem;
        border-radius: 8px;
        margin-bottom: 1rem;
        box-shadow: 0 2px 8px rgba(240, 147, 251, 0.15);
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="top-nav-container">', unsafe_allow_html=True)
    # 章节导航按钮
    cols = st.columns(5)
    page_options = ["🏠 课程介绍", "📚 核心理论详解", "🔍 现代案例研究", "📝 互动测验", "🎓 总结与反思"]
    for i, option in enumerate(page_options):
        col_idx = i % 5
        with cols[col_idx]:
            is_selected = (st.session_state.page_4 == option)
            if st.button(option, key=f"nav_4_{i}", use_container_width=True,
                         type="primary" if is_selected else "secondary"):
                st.session_state.page_4 = option
                st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    # 路由到不同页面
    if st.session_state.page_4 == "🏠 课程介绍":
        home_page()
    elif st.session_state.page_4 == "📚 核心理论详解":
        core_principles_page()
    elif st.session_state.page_4 == "🔍 现代案例研究":
        case_studies_page()
    elif st.session_state.page_4 == "📝 互动测验":
        quiz_page()
    elif st.session_state.page_4 == "🎓 总结与反思":
        conclusion_page()


def render_chapter():
    """渲染本章节的主页面（供 main.py 调用）"""
    main()


if __name__ == "__main__":
    main()