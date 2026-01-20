"""格雷厄姆的固定价值投资智慧一个交互式学习网站，基于本杰明·格雷厄姆《证券分析》中的债券投资理论"""
import streamlit as st

# 设置页面配置
st.set_page_config(
    page_title="2.格雷厄姆的固定价值投资智慧",
    page_icon="💰",
    layout="wide"
)

# 初始化会话状态
if "current_question" not in st.session_state:
    st.session_state.current_question = 0
if "quiz_completed" not in st.session_state:
    st.session_state.quiz_completed = False
if "user_answers" not in st.session_state:
    st.session_state.user_answers = {}

# ============================================================================
# 数据定义
# ============================================================================

# 首页核心原则
CORE_PRINCIPLES_HOME = [
    {
        "title": "首要目标：避免损失",
        "description": "固定价值投资的核心不是追求高收益，而是确保本金安全。"
    },
    {
        "title": "支付能力 > 抵押品",
        "description": "债券的安全性取决于发行人的盈利和现金流，而非资产抵押。"
    },
    {
        "title": "以萧条期为基准",
        "description": "必须确保企业在经济最困难时期也能偿付利息和本金。"
    },
    {
        "title": "高收益 ≠ 高价值",
        "description": "高收益率无法弥补安全性的缺失，不要被高票息诱惑。"
    }
]

# 核心理论详解
CORE_THEORY = {
    "primary_goal": {
        "title": "首要目标：避免损失",
        "content": """
        **固定价值投资的本质**
        格雷厄姆明确指出，固定价值类投资（主要是债券）的首要目标是避免本金损失，而非追求高收益。这一根本目标决定了投资者的决策方式。

        **为什么是"排除法"而非"选择法"？**
        在债券投资中，投资者的工作是一个**否定/排除的过程**。与股票投资不同：
        - 股票投资是寻找赢家（肯定法）
        - 债券投资是避免输家（排除法）

        这意味着：
        - 如果不买入任何劣质债券，你就能成功
        - 排除掉100个好债券也没关系，关键是不能买入1个劣质债券
        - 只要避免了错误，就实现了目标

        这一哲学颠覆了许多人的传统认知：投资不是要"抓住机会"，而是要"避免陷阱"。
        """
    },
    "four_principles": {
        "title": "四大基本原则",
        "principles": [
            {
                "name": "原则一：安全性基于支付能力，而非抵押品",
                "explanation": """
                **传统观念的错误**
                许多人认为债券有抵押品就是安全的，这完全错了。格雷厄姆用大量事实证明：
                1. 当企业经营失败时，其资产价值（包括抵押品）会同步贬值
                2. 行使留置权的过程复杂、漫长且成本高昂
                3. 清算等待期带来的心理和机会成本无法忽视

                **正确的观念**
                债券的安全性唯一决定因素是：发行人是否有**持续的盈利能力**来履行义务。一家盈利能力强劲的企业，即使没有抵押品，其债券也更安全。
                """
            },
            {
                "name": "原则二：以萧条期为考察基础",
                "explanation": """
                **繁荣期的假象**
                在经济繁荣期，几乎所有企业都能支付利息，这无法区分优劣。格雷厄姆强调：
                "萧条期是检验债券安全性的唯一有效标准"

                **压力测试的重要性**
                投资者必须问自己：在最坏的情况下——经济萧条、行业衰退、企业遭遇困境时，这个债券能否安然度过？
                能够经受住萧条期考验的债券，才是真正安全的。那些只在好时候表现良好的债券，在危机中会让投资者损失惨重。
                """
            },
            {
                "name": "原则三：高收益率不能弥补安全性的不足",
                "explanation": """
                **高收益的陷阱**
                许多投资者被高票息吸引，认为"高收益可以补偿高风险"。格雷厄姆对此嗤之以鼻：
                - 投资风险（尤其是系统性风险）并非均匀分布
                - 风险集中在经济萧条期爆发
                - 个人投资者无法像保险公司那样通过大数法则分散风险

                **得不偿失的赌注**
                追求高收益往往是"捡了芝麻丢了西瓜"。当危机来临时，本金损失的痛苦远远超过之前获得的高票息。
                格雷厄姆的名言："用高收益来补偿安全性的不足是得不偿失的。"
                """
            },
            {
                "name": "原则四：遵循排除法原则",
                "explanation": """
                **排除法的实践**
                投资者应该：
                1. 设定严格的安全标准
                2. 将所有不符合标准的债券直接排除
                3. 不在边缘案例上浪费时间

                **不要找"可能还行"的债券**
                格雷厄姆建议投资者采用严格的"二元"思维：要么完全符合安全标准，要么完全排除。不存在"可能安全"的中间地带。
                这听起来很保守，但正是这种保守让投资者避开了无数陷阱。
                """
            }
        ]
    },
    "critique": {
        "title": "对传统观念的批判",
        "sections": [
            {
                "name": "对「抵押品」观念的批判",
                "content": """
                格雷厄姆对传统债券投资中的"抵押品迷信"进行了猛烈抨击。

                **抵押品为何不可靠？**
                1. **价值同步贬值**：当企业陷入困境时，其资产（包括抵押的土地、设备、存货）价值会同步下跌。你以为有担保，实际上担保物也贬值了。
                2. **处置成本高昂**：行使抵押权涉及法律程序，需要大量时间、金钱和精力。等到最终清算完成，投资者拿回的可能只是原本价值的一小部分。
                3. **流动性危机**：在需要快速变现时，抵押品可能难以找到买家，或者只能以极低价格出售。

                **无担保债券反而可能更安全**
                格雷厄姆指出：一家能够成功发行无担保长期信用债券的企业，本身就证明了其强大的资信和盈利能力。这比一个弱势企业的"有抵押"债券更可靠。

                因此，投资者应将注意力集中在企业的**盈利能力**上，而非抵押品。
                """
            },
            {
                "name": "对「商人式投资」谬误的批判",
                "content": """
                **什么是"商人式投资"？**
                "商人式投资"是一种看似合理的投资理念：商人愿意承担一定风险以换取更高收益，所以投资者也应该这样。
                这种理念常被用来推销高收益但安全性存疑的债券。

                **为何这是谬误？**
                1. **目标不同**：商人的核心目标是盈利，而固定价值投资的首要目标是保本。混淆这两者会让普通投资者暴露在无法承受的风险下。
                2. **风险认知不同**：专业商人有风险管理能力，而普通投资者往往无法准确评估债券的风险。
                3. **后果不同**：商人失败可能只是损失一部分资本，而退休者或普通投资者的本金损失可能是灾难性的。

                **格雷厄姆的警告**
                "把投资和投机混为一谈，是导致无数投资者失败的根本原因。"
                在固定价值投资中，必须恪守"保本第一"的原则，任何试图通过承担风险来追求高收益的行为，本质上都是投机。
                """
            }
        ]
    }
}

# 格雷厄姆经典论述 (替代原现代案例)
Graham_Classic_Arguments = [
    {
        "name": "论抵押品的虚幻安全性",
        "time": "《证券分析》",
        "description": "格雷厄姆指出，当企业破产时，其资产价值通常会大幅缩水，使得抵押品的实际回收价值远低于账面价值。此外，行使抵押权的过程漫长且昂贵，投资者最终所得甚微。",
        "principles": [
            "安全性基于支付能力，而非抵押品",
            "抵押品价值不可靠"
        ],
        "lesson": """
        **格雷厄姆的核心洞见**
        投资者不应被“有抵押”所迷惑。真正的安全来自于企业持续经营并产生足够现金流的能力。一个强大企业的无担保债券，远比一个弱小企业的有抵押债券更值得信赖。
        """
    },
    {
        "name": "论萧条期是唯一有效的检验标准",
        "time": "《证券分析》",
        "description": "格雷厄姆强调，在经济繁荣期，几乎所有公司都能支付利息，这无法区分债券的优劣。只有在经济萧条、行业衰退的压力测试下，企业的真实财务韧性和偿债能力才会暴露无遗。",
        "principles": [
            "以萧条期为考察基础",
            "必须以萧条期（压力期）为基准"
        ],
        "lesson": """
        **格雷厄姆的核心洞见**
        投资者必须进行逆向思考，假设自己处于最糟糕的经济环境中。如果该债券在此情境下仍能保障本金和利息，那么它才配得上“安全”的称号。
        """
    },
    {
        "name": "论高收益的致命诱惑",
        "time": "《证券分析》",
        "description": "格雷厄姆坚决反对“高收益可以补偿高风险”的观点。他认为，对于个人投资者而言，本金的永久性损失是无法接受的，而高票息带来的额外收益在巨大的本金损失面前微不足道。",
        "principles": [
            "高收益率不能弥补安全性的不足",
            "高收益是危险的诱惑"
        ],
        "lesson": """
        **格雷厄姆的核心洞见**
        追求高收益的固定价值投资者，本质上是在进行投机。真正的投资智慧在于识别并避开那些看似诱人实则危险的“高收益”陷阱。
        """
    },
    {
        "name": "论债券投资是一门“否定的艺术”",
        "time": "《证券分析》",
        "description": "格雷厄姆将成功的债券投资描述为一个系统性的排除过程。投资者的成功不在于找到了多少好债券，而在于成功地避开了所有劣质债券。",
        "principles": [
            "遵循排除法原则",
            "排除胜于选择"
        ],
        "lesson": """
        **格雷厄姆的核心洞见**
        采用严格的量化标准（如最低收益覆盖倍数、最低规模等）来筛选债券。任何不满足这些硬性标准的债券，无论其故事多么动听，都应被立即排除。这是一种防御性的、以规避风险为首要目标的策略。
        """
    }
]

# 互动测验问答
QUIZ_QUESTIONS = [
    {
        "question": "根据本章内容,作者认为评估债券安全性的首要因素是什么,为什么传统的抵押品观念是错误的?",
        "answer": """
        **首要因素**
        债券发行人履行义务的能力，即其真实的、可持续的盈利能力。

        **"抵押品"观念为何错误**
        1. 当企业经营失败时，其资产价值（包括抵押品）通常会同步大幅贬值
        2. 债券持有人在行使留置权时会面临法律程序复杂、耗时漫长且成本高昂的困难
        3. 在清算过程中，即使最终能获得部分补偿，漫长的等待期也会给投资者带来巨大的心理和机会成本压力
        """
    },
    {
        "question": """"固定价值类投资"的首要目标是什么？这如何影响了投资者的选股（券）方法？""",
        "answer": """
        **首要目标**
        避免损失（Avoidance of loss）。

        **对选券方法的影响**
        这使得投资者的选股（券）方法成为一个**否定/排除的过程**。投资者的工作不是积极地去寻找"好"债券，而是要严格地排除所有存在任何疑虑或不符合安全标准的债券。
        只要不买入劣质债券，就不会产生损失。
        """
    },
    {
        "question": "作者提出的挑选债券的四个基本原则是什么？请简要解释每个原则。",
        "answer": """
        1. **安全性基于支付能力，而非抵押品**：核心是企业的盈利和现金流
        2. **以萧条期为考察基础**：必须确保企业在经济最困难时期也能支付利息和本金
        3. **高收益率不能弥补安全性的不足**：不要被高票息诱惑而去承担无法承受的本金风险
        4. **遵循排除法原则**：只投资于那些能经受住最严格审查的债券
        """
    },
    {
        "question": "为什么作者认为无担保的信用债券有时可能比有抵押的债券更具投资价值？",
        "answer": """
        因为一家企业能够成功发行无担保的长期信用债券，本身就证明了它在市场上拥有极高的资信等级和强大的财务实力。
        相比之下，一个弱势企业即使有抵押品，其整体经营状况和偿债能力也值得怀疑。
        因此，一个强大企业的无担保债券，可能比一个弱小企业的有抵押债券更安全。
        """
    },
    {
        "question": "文中提到的商人式投资（Businessman's Investment）指的是什么？作者为何认为这是一种谬误？",
        "answer": """
        **什么是"商人式投资"**
        指的是一种愿意承担一定风险以换取更高收益的投资理念，常被用来推销高收益但安全性存疑的债券。

        **为何是谬误**
        作者认为真正的投资（尤其是固定价值投资）的首要目标是保本，而不是投机获利。混淆投资与投机的界限，会让普通投资者暴露在无法承受的风险之下。
        """
    },
    {
        "question": "根据本章理论，投资者应该如何看待不同行业（如铁路、公用事业、制造业）的债券？",
        "answer": """
        投资者应认识到不同行业的内在稳定性不同。
        例如，公用事业（如电力、煤气）因其业务的必需性和垄断性，通常被认为比制造业更稳定。
        因此，对于稳定性较差的行业（如制造业），投资者必须要求更高的安全边际（例如，盈利对利息的覆盖倍数要大得多），才能将其视为合格的固定价值投资。
        """
    },
    {
        "question": "为什么作者强调萧条期是检验债券安全性的唯一有效标准？",
        "answer": """
        因为在经济繁荣期，几乎所有企业都能表现出良好的盈利能力和偿债能力，这无法区分优劣。
        只有在经济萧条、行业衰退或企业遭遇困境的压力测试下，企业的真实财务韧性和管理层的应对能力才会暴露出来。
        能够安然度过萧条期的债券，才是真正安全的。
        """
    },
    {
        "question": "作者如何看待高收益债券（High-Yield Bonds）？他认为投资者可以从高收益中获得什么补偿？",
        "answer": """
        作者对高收益债券持高度怀疑和排斥的态度。
        他认为，高票息本身并不能有效补偿潜在的本金损失风险。因为投资风险（尤其是系统性风险）并非均匀分布，而是在经济萧条期集中爆发，个人投资者没有能力像保险公司那样通过大数法则来分散和对冲这种风险。
        因此，追求高收益往往是得不偿失的。
        """
    },
    {
        "question": "本章提出的债券选择方法与股票选择方法有何根本不同？",
        "answer": """
        **根本不同在于决策的性质**
        * **债券选择是一个"排除法"（Negative Process）**：目标是避免错误，只要不买坏的，就是成功的。排除多少好债券都没关系，关键是不能买入任何一个劣质债券。
        * **股票选择是一个"肯定法"（Positive Process）**：目标是找到赢家。错过一个好股票和买错一个坏股票，对投资者的损失是同等的。
        """
    },
    {
        "question": "格雷厄姆的哪些核心观点解释了为什么在繁荣期表现良好的债券在萧条期可能会让投资者损失惨重？",
        "answer": """
        这主要由以下核心观点解释：
        1. **"以萧条期为考察基础"**：繁荣期的良好表现具有欺骗性，无法反映债券在压力下的真实韧性。
        2. **"支付能力 > 抵押品"**：许多在繁荣期看似安全的债券，其安全性可能建立在虚高的资产价值上。一旦经济下行，这些资产价值会同步崩溃，而企业的真实盈利能力不足以支撑债务。
        3. **"高收益 ≠ 高价值"**：一些在繁荣期提供高票息的债券，其高收益本身就是对其内在高风险的警示，当萧条期来临时，这些风险就会兑现为本金损失。
        """
    }
]

# ============================================================================
# 页面函数
# ============================================================================

def home_page():
    """首页"""
    st.title("💰 2.格雷厄姆的固定价值投资智慧")
    st.markdown(""" --- """)

    # 简介部分
    st.markdown("""
    ## 关于本杰明·格雷厄姆
    本杰明·格雷厄姆被誉为"价值投资之父"，他是沃伦·巴菲特的导师，也是现代证券分析的奠基人。
    在他的经典著作《证券分析》中，格雷厄姆详细阐述了一套严谨、保守的债券投资哲学。这套哲学的核心不是追求高收益，而是——**避免本金损失**。

    在本模块中，你将深入了解格雷厄姆关于固定价值类投资的核心原则，并通过其原著中的经典论述理解这些原则的永恒价值。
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

    # 首要目标
    st.markdown("## " + CORE_THEORY["primary_goal"]["title"])
    st.markdown(CORE_THEORY["primary_goal"]["content"])
    st.success("💡 核心要点：债券投资是排除法，不是选择法")
    st.markdown("---")

    # 四大基本原则
    st.markdown("## " + CORE_THEORY["four_principles"]["title"])
    for i, principle in enumerate(CORE_THEORY["four_principles"]["principles"], 1):
        with st.expander(f"### {i}. {principle['name']}", expanded=(i == 1)):
            st.markdown(principle['explanation'])
            if i == 1:
                st.warning("🔑 关键洞察：抵押品只是心理安慰，真正的安全在于企业盈利能力")
            elif i == 2:
                st.warning("🔑 关键洞察：不要看繁荣期的表现，要看萧条期能否生存")
            elif i == 3:
                st.warning("🔑 关键洞察：高收益是陷阱，不是补偿")
            elif i == 4:
                st.warning("🔑 关键洞察：严格的排除法让你避开所有陷阱")

    st.markdown("---")

    # 对传统观念的批判
    st.markdown("## " + CORE_THEORY["critique"]["title"])
    tabs = st.tabs([section['name'] for section in CORE_THEORY["critique"]["sections"]])
    for i, (tab, section) in enumerate(zip(tabs, CORE_THEORY["critique"]["sections"])):
        with tab:
            st.markdown(section["content"])
    st.error("⚠️ 格雷厄姆的警告：不要被传统观念误导")

def case_studies_page():
    """格雷厄姆经典论述页面 (替代原现代案例研究页面)"""
    st.title("🔍 格雷厄姆经典论述")
    st.markdown("""
    以下内容直接源自格雷厄姆在《证券分析》中的核心论点。
    每个“案例”都关联了一个或多个核心原则，帮助理解其理论的内在逻辑。
    """)
    st.markdown("---")
    for i, case in enumerate(Graham_Classic_Arguments, 1):
        with st.expander(f"### 论述{i}: {case['name']} ({case['time']})", expanded=(i == 1)):
            st.markdown(f"**出处**: {case['time']}")
            st.markdown(f"**核心观点**:")
            st.markdown(case['description'])
            st.markdown("---")
            st.markdown("**关联的格雷厄姆原理**:")
            for principle in case['principles']:
                st.info(f"• {principle}")
            st.markdown("---")
            st.markdown("**格雷厄姆的核心洞见**:")
            st.markdown(case['lesson'])

def quiz_page():
    """互动测验页面"""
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
    本杰明·格雷厄姆在《证券分析》中阐述的固定价值投资理论，虽然写于近一个世纪之前，但其核心原则——**避免损失、关注支付能力、以萧条期为基准、警惕高收益、采用排除法**——构成了穿越牛熊周期的坚实基础。

    ### 这套方法的精髓
    1. **保守不是懦弱**：在固定价值投资中，"避免损失"是最理性的策略
    2. **排除胜于选择**：严格的排除法让你避开所有陷阱
    3. **压力测试必不可少**：只看繁荣期，不看萧条期，是最大的危险
    4. **高收益是危险的诱惑**：不要被表面收益迷惑，要看真实的风险

    ### 在当今的应用
    格雷厄姆的原则提供了一套清晰、客观、可量化的框架，帮助投资者在任何时代都能识别出真正安全的固定价值投资标的，远离投机的陷阱。

    格雷厄姆教导我们：**简单、保守、严格的原则，才是穿越牛熊周期的唯一可靠指南**。
    """)
    st.markdown("---")
    st.markdown("""
    ## 🤔 开放性问题
    请思考以下问题：
    - 你是否能清晰地区分“投资”与“投机”？
    - 你所考虑的债券，在最严苛的萧条期压力测试下能否生存？
    - 你是否被高收益诱惑而忽视了安全边际？
    - 你是否采用了严格的"排除法"，而不是在边缘案例上冒险？

    **记住格雷厄姆的智慧：在固定价值投资中，避免损失就是最好的收益。**
    """)
    st.info("""
    💡 **延伸思考**
    你是否可以将格雷厄姆的这些原则应用到其他投资领域？
    - 在股票投资中，什么是你的"安全边际"？
    - 在房地产投资中，你如何进行"萧条期压力测试"？
    - 在企业投资中，你如何运用"排除法"来避免糟糕的选择？

    格雷厄姆的智慧不仅适用于债券，更是一种通用的风险管理哲学。
    """)
    st.success("""
    🎊 感谢你的学习！
    现在的你，已经掌握了格雷厄姆固定价值投资的核心智慧。
    将这些原则应用到实践中，让你的投资更加稳健、更加理性。
    """)

# ============================================================================
# 主程序
# ============================================================================

def main():
    """主程序"""
    # 初始化会话状态
    if "page_2" not in st.session_state:
        st.session_state.page_2 = "🏠 首页"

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
    page_options = ["🏠 首页", "📚 核心理论详解", "🔍 格雷厄姆经典论述", "📝 互动测验", "🎓 总结与反思"]
    for i, option in enumerate(page_options):
        col_idx = i % 5
        with cols[col_idx]:
            is_selected = (st.session_state.page_2 == option)
            if st.button(option, key=f"nav_2_{i}", use_container_width=True, type="primary" if is_selected else "secondary"):
                st.session_state.page_2 = option
                st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    # 路由到不同页面
    if st.session_state.page_2 == "🏠 首页":
        home_page()
    elif st.session_state.page_2 == "📚 核心理论详解":
        core_principles_page()
    elif st.session_state.page_2 == "🔍 格雷厄姆经典论述":
        case_studies_page()
    elif st.session_state.page_2 == "📝 互动测验":
        quiz_page()
    elif st.session_state.page_2 == "🎓 总结与反思":
        conclusion_page()

def render_chapter():
    """渲染本章节的主页面（供 main.py 调用）"""
    main()

if __name__ == "__main__":
    main()