# -*- coding: utf-8 -*-
"""高级证券 - 交互式学习网站
基于本杰明·格雷厄姆《证券分析》高级证券章节"""

import streamlit as st

# 设置页面配置
st.set_page_config(
    page_title="6.高级证券",
    page_icon="📈",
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

# 首页核心原则 (从 THEORY_SUMMARY 中提炼)
CORE_PRINCIPLES_HOME = [
    {
        "title": "高级证券的双重属性",
        "description": "结合了固定收益的安全性与权益类资产的增长潜力。"
    },
    {
        "title": "纯粹性 vs. 投机性",
        "description": "固定收益投资者不应为特权牺牲本金安全，警惕模糊地带。"
    },
    {
        "title": "价值上限法则",
        "description": "高级证券的价值不可能超过其对应的普通股价值。"
    },
    {
        "title": "市场时机至关重要",
        "description": "价值被低估的证券往往在市场恐慌时出现，提供绝佳机会。"
    }
]

# 核心理论详解 (重组 THEORY_SUMMARY)
CORE_THEORY = {
    "primary_goal": {
        "title": "高级证券的本质：机遇与风险并存",
        "content": """
        **什么是高级证券？**
        本杰明·格雷厄姆将“高级证券”定义为那些具有特殊权利或属性的证券，超越了普通债券或普通股的范畴。它们通常巧妙地**结合了固定收益和权益的特征**，为投资者提供了独特的机遇，同时也伴随着复杂的风险。

        **核心挑战：平衡投资与投机**
        投资高级证券的核心挑战在于区分其**投资性**和**投机性**成分：
        - **投资性**：体现在其作为债券或优先股的固定收益部分，关注本金安全。
        - **投机性**：体现在其可转换权、认股权等特权上，关注未来股价上涨的潜力。

        格雷厄姆警告，成功的高级证券投资要求投资者清晰地认识到这两者的界限，并制定相应的策略。
        """
    },
    "four_principles": {
        "title": "四大核心原则",
        "principles": [
            {
                "name": "原则一：坚守固定收益的纯粹性",
                "explanation": """
                **核心观点**
                纯粹的固定收益投资者不应该为了追求可转换等特权而降低对本金安全性的要求。

                **为何重要？**
                这类特权本质上是一种**投机性特征**。如果为了获得潜在的额外收益而牺牲了投资的核心原则——本金安全，投资者就陷入了介于纯粹投资和完全投机之间的**模糊地带**。这种模糊性极易导致判断失误，在市场下行时造成重大损失。
                """
            },
            {
                "name": "原则二：理解转换平价与价值上限",
                "explanation": """
                **转换平价 (Conversion Parity)**
                指可转换证券的市场价格等于其转换成普通股后的价值时的价格水平。它是衡量可转债是否被高估或低估的关键基准。

                **高级证券最高价格法则**
                任何一种高级证券（如优先股、债券）的内在价值，都不可能超过与其代表相同企业所有权的普通股的价值。这是评估其合理价格的**绝对上限**。
                """
            },
            {
                "name": "原则三：重视营运资金与安全边际",
                "explanation": """
                **营运资金是最后防线**
                对于投机性较强的高级证券，充足的营运资金（流动资产减去流动负债）是公司在困境中偿还债务、避免破产的最后一道防线。

                **安全边际不可或缺**
                即使证券附带诱人的特权，也必须评估其基础的安全边际。恒大美元债危机就是忽视此原则的惨痛教训。
                """
            },
            {
                "name": "原则四：利用市场非有效性",
                "explanation": """
                **寻找价值洼地**
                发现并投资于价值被低估的证券的最佳时机通常出现在**市场极度恐慌**时期。此时，优质证券常被错杀，价格远低于内在价值。

                **套利与对冲**
                专业投资者可以通过**对冲操作**（买入可转债同时卖空正股）来锁定价差利润，这是一种利用市场非有效性进行套利的风险管理策略。
                """
            }
        ]
    },
    "critique": {
        "title": "对常见误区的批判",
        "sections": [
            {
                "name": "对「特权即价值」的批判",
                "content": """
                **误区**
                许多投资者认为，可转换、附带认股权证等“特权”直接增加了证券的价值，因此愿意为此支付溢价，甚至接受较低的安全标准。

                **格雷厄姆的洞见**
                这些特权本身是**零和甚至负和**的。它们的价值完全依赖于未来普通股的表现。一旦股价下跌，特权变得一文不值，而投资者却因降低了安全标准而面临本金损失。真正的价值在于基础证券本身的安全性和特权带来的不对称回报（下跌有限，上涨无限），而非特权本身。
                """
            },
            {
                "name": "对「牛市偏好参与型证券」的批判",
                "content": """
                **现象**
                在牛市中，参与型证券（如参与分红优先股）的市场价格表现往往不如可转换证券或附带认股权证的证券。

                **原因**
                参与型证券的交易通常**不如普通股活跃**。牛市中的投机者更倾向于交易流动性好、能快速获利的普通股，而不是长期持有、流动性较差的参与型证券。这导致其市场价格常常被低估，未能充分反映其内在价值。
                """
            }
        ]
    }
}

# 现代案例 (直接使用原 MODERN_CASES)
MODERN_CASES = [
    {
        "title": "特斯拉（Tesla）可转换债券",
        "year": "2014 & 2017",
        "theory": "可转换债券的投机性与投资性双重属性、转换溢价、强制转换条款",
        "description": """特斯拉在2014年和2017年分别发行了大规模的可转换债券。这些债券初始时因其高风险（公司尚未稳定盈利）而被视为投机性工具，但随着特斯拉股价的惊人上涨，债券价格也大幅攀升，充分体现了其上不封顶的投机潜力。同时，这些债券都包含强制转换条款（当股价在一定时期内超过转股价的130%时，公司可强制持有人转股），这正是文中所述的滑动转换比率或提前赎回条款的现代应用，旨在促使持有人在股价高涨时转股，从而免除公司的债务。"""
    },
    {
        "title": "IBM 附带认股权证的债券",
        "year": "2000年代初",
        "theory": "认股权证的价值、与普通股的分离交易",
        "description": """在2000年代初，科技巨头IBM曾发行过附带认股权证的债券。这些权证是债券发行的一部分，赋予持有人在未来以特定价格购买IBM股票的权利。在发行后，这些权证很快就在市场上与主体债券分离并独立交易。这使得投资者可以选择持有低风险的IBM债券以获取稳定利息，同时单独交易或持有认股权证以博取IBM股价上涨的潜在收益。这完美诠释了格雷厄姆所述的认股权证作为一种独立的、高杠杆的投机工具，可以与基础证券（债券）分离交易，为投资者提供了灵活的投机或对冲选择。"""
    },
    {
        "title": "软银集团（SoftBank Group）发行的可转换债券",
        "year": "2020",
        "theory": "可转换债券作为融资工具的优势、高息票率与转换期权的结合",
        "description": """2020年，软银为回购股票和充实流动性，发行了创纪录规模的可转换债券。这些债券提供了远高于市场平均水平的票息（约4.5%-5.5%），同时赋予持有人未来以溢价转换为软银股票的权利。这体现了文中所述的策略：公司通过提供有吸引力的转换期权，得以在困难时期以较低的直接融资成本（相比纯债券）获得资金，而投资者则获得了下跌有债底保护，上涨有股权收益的双重机会。"""
    },
    {
        "title": "恒大集团（Evergrande Group）美元债危机",
        "year": "2021-2022",
        "theory": "安全边际不足的债券、本金大幅损失的风险、营运资金的重要性",
        "description": """恒大在2010年代末至2020年代初发行了大量高收益美元债。这些债券在发行时看似提供了诱人的收益率，但其背后是公司极高的杠杆率和脆弱的现金流。当房地产市场下行、销售回款受阻时，其营运资金迅速枯竭，无法覆盖巨额债务，导致债券价格暴跌至面值的10%甚至更低，最终违约。这正是文中警告的安全边际存在问题的高级证券的典型反面教材，证明了仅看高收益率而忽视基本面和安全边际的巨大风险。"""
    },
    {
        "title": "经典对冲案例：可转换债券与正股的价差套利",
        "year": "持续存在的市场现象",
        "theory": "对冲、可转换证券与正股的价差关系",
        "description": """在成熟的资本市场中，专业套利者会持续监控可转换债券与其对应普通股之间的价差。当市场出现非理性波动，导致可转债价格相对于其转换价值（即转换平价）出现显著折价时，套利者会立即执行对冲操作：买入被低估的可转债，同时卖空相应数量的正股。这种操作锁定了两者之间的价差利润。无论后续股价如何变动，只要价差回归正常，套利者就能获利。这生动地展示了文中所述的对冲策略作为一种利用市场非有效性进行套利的风险管理策略，在现实市场中的常态化应用。"""
    }
]

# 测验问题 (直接使用原 QUIZ_QUESTIONS)
QUIZ_QUESTIONS = [
    {
        "question": "根据文中的观点，为什么作者认为纯粹的固定收益投资者不应该为了追求可转换等特权而降低对本金安全性的要求？",
        "answer": "因为这类特权（如可转换权）本质上是一种投机性特征。如果为了获得这种潜在的额外收益而牺牲了投资的核心原则——本金安全，那么投资者就陷入了介于纯粹投资和完全投机之间的模糊地带，这很容易导致判断失误和重大损失。"
    },
    {
        "question": "文中提到的转换平价是什么意思？请用一个简单的例子说明。",
        "answer": "转换平价是指可转换证券的市场价格等于其转换成普通股后的价值时的价格水平。例如，一张面值1000美元、可转换为20股普通股的债券，当该普通股股价为50美元时，转换平价就是1000美元（20股 x 50美元/股）。此时，债券的市场价格应大致等于1000美元。"
    },
    {
        "question": "为什么附带认股权证的债券（或优先股）在市场上通常比单纯的可转换债券更具吸引力？",
        "answer": "因为认股权证通常可以与主体债券（或优先股）分离并独立交易。这使得投资者可以灵活地处理其投资组合：他们可以在保留原有固定收益投资的同时，单独出售认股权证来锁定投机利润，或者将认股权证作为独立的高杠杆投机工具。这种灵活性是单纯的可转换债券所不具备的。"
    },
    {
        "question": "文中提出的高级证券最高价格法则的核心思想是什么？",
        "answer": "该法则的核心思想是，任何一种高级证券（如优先股、债券）的内在价值，都不可能超过与其代表相同企业所有权的普通股的价值。换句话说，如果将一家公司的所有高级证券都普通股化，那么新合成的普通股的价值，就是原高级证券价值的上限。"
    },
    {
        "question": "为什么作者认为，在牛市中，参与型证券的市场价格表现往往不如可转换证券或附带认股权证的证券？",
        "answer": "因为参与型证券（如参与分红的优先股）的交易通常不如普通股活跃。在牛市中，投机者更倾向于交易流动性好、能快速获利的普通股，而不是长期持有的、流动性较差的参与型证券。因此，即使其内在价值可能更高，其市场价格也可能被普通股超越。"
    },
    {
        "question": "什么是稀释保护条款？它在可转换证券中起到什么作用？",
        "answer": "稀释保护条款是一种合同约定，当公司进行可能导致每股价值下降的行为（如送股、低价发行新股）时，会相应调整可转换证券的转换价格，以保护原持有人的权益不被稀释。它的作用是确保可转换证券持有人在公司资本结构变动时，其转换期权的实际价值不会被意外侵蚀。"
    },
    {
        "question": "作者将可转换证券的持有者在股价大涨后所处的位置，比喻为什么？这个比喻想说明什么问题？",
        "answer": "作者将其比喻为一个普通的股票持有者。这个比喻想说明，一旦可转换证券的市场价格远远超过其作为债券的投资价值区间，其价格走势就完全由对应的普通股价格决定，持有人实质上承担了与股票投机者相同的风险和回报，失去了债券的安全垫优势。"
    },
    {
        "question": "文中提到的对冲操作具体是如何进行的？其目的是什么？",
        "answer": "对冲操作是指投资者买入可转换证券的同时，卖空与之对应的普通股。其目的是锁定两者之间的价差利润。无论未来股价是涨还是跌，只要价差朝着有利的方向变动，投资者都能获利。这是一种利用市场非有效性进行套利的风险管理策略。"
    },
    {
        "question": "为什么营运资金对于评估投机性高级证券的安全性至关重要？",
        "answer": "因为充足的营运资金（流动资产减去流动负债）是公司在遭遇经营困境时偿还短期债务、避免破产的最后一道防线。对于投机性高级证券而言，即使公司当前收益不佳，但只要其账上拥有远超债务总额的现金和可变现资产，就能为债券本金提供有力的保障，大大降低了投资者血本无归的风险。"
    },
    {
        "question": "作者认为，发现并投资于价值被低估的证券的最佳时机通常出现在什么时候？为什么？",
        "answer": "最佳时机通常出现在市场极度恐慌和混乱的时期，例如1931-1933年的大萧条时期。因为在这样的时期，投资者情绪极度悲观，会不加区分地抛售所有证券，导致许多基本面依然稳健、财务指标完全符合安全标准的优质证券也被错误定价，价格跌至远低于其内在价值的水平，从而创造出绝佳的投资机会。"
    }
]


# ============================================================================
# 页面函数
# ============================================================================

def home_page():
    """首页"""
    st.title("📈 6.高级证券")
    st.markdown(""" --- """)

    # 简介部分
    st.markdown("""
    ## 关于本杰明·格雷厄姆与高级证券
    在《证券分析》中，本杰明·格雷厄姆深入探讨了“高级证券”这一复杂领域。这些证券——如可转换债券、认股权证——打破了传统投资与投机的界限，为投资者提供了独特的机遇与挑战。

    **本模块的目标**是帮助你理解格雷厄姆对高级证券的深刻洞察，掌握其核心原则，并学会在实践中识别真正的价值与潜在的陷阱。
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
    st.success("💡 核心要点：高级证券是投资与投机的混合体，需谨慎对待")
    st.markdown("---")

    # 四大基本原则
    st.markdown("## " + CORE_THEORY["four_principles"]["title"])
    for i, principle in enumerate(CORE_THEORY["four_principles"]["principles"], 1):
        with st.expander(f"### {i}. {principle['name']}", expanded=(i == 1)):
            st.markdown(principle['explanation'])
            if i == 1:
                st.warning("🔑 关键洞察：特权不能成为降低安全标准的理由")
            elif i == 2:
                st.warning("🔑 关键洞察：转换平价是锚，价值上限是天花板")
            elif i == 3:
                st.warning("🔑 关键洞察：营运资金是安全边际的最后堡垒")
            elif i == 4:
                st.warning("🔑 关键洞察：恐慌是朋友，非有效性是机会")
    st.markdown("---")

    # 对传统观念的批判
    st.markdown("## " + CORE_THEORY["critique"]["title"])
    tabs = st.tabs([section['name'] for section in CORE_THEORY["critique"]["sections"]])
    for i, (tab, section) in enumerate(zip(tabs, CORE_THEORY["critique"]["sections"])):
        with tab:
            st.markdown(section["content"])
            st.error("⚠️ 格雷厄姆的警告：不要被表面的特权迷惑")


def case_studies_page():
    """现代案例研究页面"""
    st.title("🔍 现代案例研究")
    st.markdown("""
    以下内容展示了格雷厄姆关于高级证券的理论在21世纪的真实市场中的应用与验证。
    每个案例都关联了一个或多个核心原则，帮助理解其理论的现实意义。
    """)
    st.markdown("---")

    for i, case in enumerate(MODERN_CASES, 1):
        with st.expander(f"### 案例{i}: {case['title']} ({case['year']})", expanded=(i == 1)):
            st.markdown(f"**关联理论**: {case['theory']}")
            st.markdown("---")
            st.markdown("**案例说明**:")
            st.markdown(case['description'])


def quiz_page():
    """互动测验页面 (直接复用2.py的逻辑，仅替换问题数据)"""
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
    ## 格雷厄姆高级证券智慧的现代启示
    格雷厄姆对高级证券的分析，其精髓在于**穿透复杂结构，直击本质**。他教导我们：

    1. **警惕模糊地带**：不要让投机的诱惑侵蚀投资的根基。
    2. **尊重价值法则**：任何证券的价值都有其客观上限。
    3. **拥抱市场先生**：他的恐慌是理性投资者的朋友。
    4. **善用工具**：对冲等策略是管理复杂风险的有效手段。

    ### 在当今的应用
    今天的金融市场充满了各种结构化产品和衍生品，它们都是“高级证券”的现代变种。格雷厄姆的原则为我们提供了一套强大的思维框架，帮助我们在纷繁复杂的金融世界中保持清醒，做出理性的决策。

    **记住：真正的投资智慧，在于理解风险，并在风险可控的前提下捕捉不对称的回报机会。**
    """)
    st.markdown("---")
    st.markdown("""
    ## 🤔 开放性问题
    请思考以下问题：
    - 你能否清晰界定你所持高级证券中的“投资”与“投机”成分？
    - 该证券的转换平价是多少？当前价格是否合理？
    - 如果市场再次陷入恐慌，这只证券的安全边际是否足够？
    - 你是否有能力执行文中提到的对冲策略？

    💡 **延伸思考**
    格雷厄姆的这套分析方法，同样适用于分析REITs、优先股、甚至一些复杂的ETF。关键在于，永远问自己：它的底层价值是什么？我的安全边际在哪里？
    """)
    st.success("""
    🎊 感谢你的学习！
    现在的你，已经掌握了格雷厄姆分析高级证券的核心框架。
    将这些原则应用到实践中，让你的投资更加睿智、更加从容。
    """)


# ============================================================================
# 主程序
# ============================================================================

def main():
    """主程序"""
    # 初始化会话状态
    if "page_6" not in st.session_state:
        st.session_state.page_6 = "🏠 首页"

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
    page_options = ["🏠 首页", "📚 核心理论详解", "🔍 现代案例研究", "📝 互动测验", "🎓 总结与反思"]
    for i, option in enumerate(page_options):
        col_idx = i % 5
        with cols[col_idx]:
            is_selected = (st.session_state.page_6 == option)
            if st.button(option, key=f"nav_6_{i}", use_container_width=True,
                         type="primary" if is_selected else "secondary"):
                st.session_state.page_6 = option
                st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    # 路由到不同页面
    if st.session_state.page_6 == "🏠 首页":
        home_page()
    elif st.session_state.page_6 == "📚 核心理论详解":
        core_principles_page()
    elif st.session_state.page_6 == "🔍 现代案例研究":
        case_studies_page()
    elif st.session_state.page_6 == "📝 互动测验":
        quiz_page()
    elif st.session_state.page_6 == "🎓 总结与反思":
        conclusion_page()


def render_chapter():
    """渲染本章节的主页面（供 main.py 调用）"""
    main()


if __name__ == "__main__":
    main()