# -*- coding: utf-8 -*-
"""所持投资的管理 - 交互式学习网站
基于本杰明·格雷厄姆《证券分析》第八章"""

import streamlit as st

# 设置页面配置
st.set_page_config(
    page_title="5.所持投资的管理",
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

# 首页核心原则
CORE_PRINCIPLES_HOME = [
    {
        "title": "摒弃永久性投资",
        "description": "没有任何证券是值得永久持有的，安全性会随时间变化。"
    },
    {
        "title": "定期审查与调换",
        "description": "必须主动管理持仓，在安全边际受损时果断调换。"
    },
    {
        "title": "初始预留安全边际",
        "description": "在买入时就应预留足够缓冲，以应对未来的不确定性。"
    }
]

# 核心理论详解
CORE_THEORY = {
    "permanent_myth": {
        "title": "永久性投资理念的破灭",
        "content": """
        **格雷厄姆的核心警告**
        在《证券分析》第八章中，格雷厄姆明确指出：“投资者绝不能将任何证券视为永久持有的资产。” 这一观点源于一个基本事实：**所有证券的安全性都是动态的，而非静态的**。

        **安全边际会随时间侵蚀**
        多种因素可以侵蚀最初看似坚固的安全边际：
        - **经济环境的变化**：如经济周期、利率变动、通货膨胀。
        - **公司经营的恶化**：如管理层失误、产品过时、成本失控。
        - **行业格局的转变**：如技术颠覆、新竞争者入场、监管政策改变。

        如果投资者采取“买入并遗忘”的策略，很可能会在不知不觉中从一项稳健的投资滑向一项高风险的投机，最终蒙受不可逆的损失。
        """
    },
    "review_necessity": {
        "title": "定期审查与调换的必要性",
        "content": """
        **主动管理是成功的关键**
        投资者必须建立一套**定期审查**所持证券的机制。这不是可选项，而是保障本金安全的必要措施。

        **关键的警示信号**
        审查过程中需要密切关注以下信号，它们预示着安全边际正在收窄：
        1. **盈利能力持续下降**
        2. **资产负债结构显著恶化**
        3. **所在行业前景明显转弱**
        4. **利息或股息的保障倍数持续低于安全水平**
        5. **自由现金流转为负值**

        **果断行动，克服心理障碍**
        一旦发现上述信号，格雷厄姆主张**果断调换**，即使这意味着要确认一笔账面亏损。投资者需要克服不愿承认错误、厌恶实现亏损以及对“昔日明星”企业的情感依恋等心理障碍。保护剩余资本比维护自尊心更重要。
        """
    },
    "initial_margin": {
        "title": "初始投资的安全边际",
        "content": """
        **为未来不确定性做准备**
        最好的防守是在进攻时就做好。格雷厄姆强调，在**初始投资决策**时，就必须为未来的不确定性预留充足的缓冲空间。

        **如何构建强大的初始安全边际？**
        - **股票**：以远低于其保守估算的内在价值的价格购入。
        - **债券**：选择盈利对利息的保障倍数远高于行业最低标准的债券。
        - **通用原则**：为极端但可能的风险事件（如BP漏油事件）预留覆盖空间。

        **安全边际是投资与投机的分水岭**
        没有安全边际的投资，无论其故事多么动听，本质上都是在进行一场没有保险的赌博。充足的安全边际是投资者抵御未知风暴的唯一可靠堡垒。
        """
    }
}

# 历史案例研究 (替代原现代案例)
HISTORICAL_CASES = [
    {
        "name": "通用电气（GE）的衰落",
        "time": "2017-2024",
        "description": "曾为道指蓝筹典范的GE，因金融子公司拖累及能源业务战略失误，导致盈利下滑、债务高企，最终被剔除出道指，股价暴跌。",
        "principles": ["摒弃永久性投资", "定期审查与调换"],
        "lesson": """
        **格雷厄姆的核心洞见**
        投资者不应被企业的历史光环所迷惑。当基本面出现持续恶化的迹象（如保障倍数不足、自由现金流转负）时，就必须启动审查程序，考虑调换，而不是寄希望于其能重现辉煌。
        """
    },
    {
        "name": "柯达（Kodak）错失数码转型",
        "time": "1990s-2012",
        "description": "胶片霸主柯达因未能有效应对数码摄影的崛起，其核心业务迅速萎缩，最终申请破产保护。",
        "principles": ["行业格局转变侵蚀安全边际", "调换的必要性"],
        "lesson": """
        **格雷厄姆的核心洞见**
        技术变革可以彻底摧毁一个行业的根基。投资者必须评估其持仓是否处于被颠覆的风险之中。一旦确认趋势不可逆转且公司无力应对，果断调换是唯一理性的选择。
        """
    },
    {
        "name": "英国石油（BP）深水地平线事故",
        "time": "2010",
        "description": "墨西哥湾漏油事故导致BP面临巨额罚款和声誉危机，股价一年内腰斩，股息暂停。",
        "principles": ["稳定性的假象", "安全边际的重要性"],
        "lesson": """
        **格雷厄姆的核心洞见**
        表面的稳定性可能是假象。真正的安全边际必须能够覆盖企业特有的、潜在的极端风险。投资者在买入前就应评估这些尾部风险，并确保价格已充分反映。
        """
    },
    {
        "name": "Meta元宇宙转型的市值蒸发",
        "time": "2021-2022",
        "description": "Meta大举投入元宇宙导致资本开支激增、主业增长放缓，2022年股价暴跌超70%，市值蒸发超7000亿美元。",
        "principles": ["长期叙事的陷阱", "基本面恶化的信号"],
        "lesson": """
        **格雷厄姆的核心洞见**
        “长期叙事”不能成为忽视当下基本面恶化的借口。当公司的资本配置效率（ROIC）显著下降、自由现金流承压时，投资者应立即重新评估其投资价值。
        """
    },
    {
        "name": "中国恒大债务危机",
        "time": "2021-至今",
        "description": "高杠杆房企恒大因流动性枯竭而实质性违约，其曾被视为高收益的美元债让投资者血本无归。",
        "principles": ["高收益的诱惑", "安全边际的缺失"],
        "lesson": """
        **格雷厄姆的核心洞见**
        高票息往往是危险的信号，而非安全的保障。投资者应警惕那些安全边际（如净负债率、现金短债比）已经非常薄弱的高收益证券，它们距离违约可能只差一次政策收紧。
        """
    }
]

# 互动测验问答
QUIZ_QUESTIONS = [
    {
        "question": "为什么格雷厄姆反对永久性投资这一理念？",
        "answer": """因为所有证券的安全性都可能随时间变化。经济环境的变迁、公司经营的恶化或行业格局的颠覆，都会不断侵蚀最初建立的安全边际。若投资者不主动管理持仓，可能会在不知不觉中将一项稳健投资变为高风险投机，最终蒙受不可逆的本金损失。"""
    },
    {
        "question": "在什么情况下，投资者应考虑将所持证券进行调换？",
        "answer": """当证券的基本面出现明确的恶化迹象，导致其原有的安全边际不再充足时。具体信号包括：盈利能力持续下滑、资产负债结构变差、所在行业前景转弱、利息或股息的保障倍数持续低于安全水平、自由现金流转为负等。此时，果断调换是保护资本的理性选择。"""
    },
    {
        "question": "执行调换策略时，投资者需要克服哪些主要的心理障碍？",
        "answer": """投资者需要克服三大心理障碍：1) **不愿承认错误**，认为调换等于承认自己当初买错了；2) **厌恶实现亏损**，宁愿持有账面浮亏也不愿将其变为实际亏损；3) **对过往成功企业的过度情感依恋**，被其历史光环所迷惑，忽视了当下的现实困境。"""
    },
    {
        "question": "为何近年来证券价格对负面消息反应更快，使得调换变得更加困难？",
        "answer": """因为信息传播速度极快，市场效率大大提高。一旦企业基本面恶化的事实被证实，其证券价格往往会迅速、猛烈地下跌至投机水平，留给投资者从容退出的时间窗口变得非常狭窄。这更凸显了定期审查和提前预警的重要性。"""
    },
    {
        "question": "如何通过初始投资策略为未来的不确定性预留缓冲？",
        "answer": """在买入时就要求极高的安全边际。对于股票，应以远低于其保守估算的内在价值的价格购入；对于债券，应选择盈利对利息的保障倍数远高于行业标准的标的。此外，还需为公司特有的极端风险（如环境责任、技术颠覆）预留额外的缓冲空间。"""
    },
    {
        "question": "以通用电气为例，说明忽视定期审查持仓可能带来什么后果？",
        "answer": """投资者可能因其作为道指成分股的“蓝筹”历史地位，而忽视了其金融业务的内在风险和能源板块的战略失误。这种忽视会导致他们在公司盈利持续下滑、债务不断攀升的过程中未能及时止损，最终承受了从近60美元到不足6美元的巨大本金损失。"""
    },
    {
        "question": "为什么高票息并不等同于高安全性？请以恒大美元债为例说明。",
        "answer": """高票息通常是对高风险的补偿，而非安全的证明。恒大美元债虽提供诱人的高收益率，但其背后是极高的净负债率、紧张的现金流和危险的现金短债比，安全边际实际上非常薄弱。投资者被高收益吸引而忽略了这些根本性的风险指标，最终在债务危机爆发时本金无法收回。"""
    },
    {
        "question": "格雷厄姆如何看待企业在遭遇突发危机（如BP漏油事件）后的投资价值？",
        "answer": """格雷厄姆会进行冷静的评估：该危机是暂时的冲击，还是永久性地损害了企业的核心盈利能力和资产价值？如果只是暂时冲击，且公司资产负债表依然稳健，那么可以继续持有。但如果危机暴露了其商业模式的根本缺陷或导致长期竞争力受损，则应果断调换。"""
    },
    {
        "question": "Meta大规模投资元宇宙的行为，从格雷厄姆视角看存在什么问题？",
        "answer": """格雷厄姆会质疑其资本配置的效率。将大量宝贵的自由现金流投入到一个未经验证、回报周期极长且充满不确定性的新业务（元宇宙）中，这严重削弱了其原有高ROIC（投入资本回报率）广告主业的资本基础，降低了整体投资组合的安全边际和可预测性。"""
    },
    {
        "question": "定期审查持仓的频率和深度应取决于哪些因素？",
        "answer": """审查的频率和深度并非一成不变，而应取决于：1) **证券类型**（债券需更频繁关注偿债能力，股票关注盈利稳定性）；2) **行业波动性**（高科技行业比公用事业需要更密集的审查）；3) **宏观经济环境**（在经济下行期需提高警惕）；4) **该证券在投资组合中的权重和重要性**（重仓股需重点关注）。"""
    }
]

# ============================================================================
# 页面函数
# ============================================================================

def home_page():
    """首页"""
    st.title("📈 5.所持投资的管理")
    st.markdown(""" --- """)

    # 简介部分
    st.markdown("""
    ## 关于本杰明·格雷厄姆
    本杰明·格雷厄姆不仅是价值投资之父，更是一位严谨的风险管理者。在《证券分析》第八章中，他深刻阐述了**投资组合的动态管理**哲学。

    他警告我们，投资不是一次性的购买行为，而是一个持续的、主动的管理过程。**没有任何证券值得被永久持有**，因为世界总是在变化。

    在本模块中，你将学习格雷厄姆关于持仓管理的核心原则，并通过近十年的真实案例，理解这些原则在当代市场的强大生命力。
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

    # 永久性投资理念的破灭
    st.markdown("## " + CORE_THEORY["permanent_myth"]["title"])
    st.markdown(CORE_THEORY["permanent_myth"]["content"])
    st.warning("⚠️ 格雷厄姆的警告：买入并遗忘是危险的幻觉")

    st.markdown("---")

    # 定期审查与调换的必要性
    st.markdown("## " + CORE_THEORY["review_necessity"]["title"])
    st.markdown(CORE_THEORY["review_necessity"]["content"])
    st.error("🔑 关键洞察：安全边际是动态的，需要持续监控")

    st.markdown("---")

    # 初始投资的安全边际
    st.markdown("## " + CORE_THEORY["initial_margin"]["title"])
    st.markdown(CORE_THEORY["initial_margin"]["content"])
    st.success("💡 核心要点：最好的防守是在买入时就构建强大的安全边际")

def case_studies_page():
    """历史案例研究页面"""
    st.title("🔍 历史案例研究")
    st.markdown("""
    以下内容基于2010年后的五个真实商业事件，展示了格雷厄姆的持仓管理原则如何解释这些公司的兴衰，并为投资者提供深刻的教训。
    每个案例都关联了一个或多个核心原则，帮助你将理论应用于实践。
    """)
    st.markdown("---")

    for i, case in enumerate(HISTORICAL_CASES, 1):
        with st.expander(f"### 案例{i}: {case['name']} ({case['time']})", expanded=(i == 1)):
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
    ## 格雷厄姆持仓管理智慧的永恒价值
    本杰明·格雷厄姆关于“所持投资的管理”的论述，为我们提供了一套对抗人性弱点和市场不确定性的强大武器。其核心——**摒弃永久性投资、坚持定期审查、预留初始安全边际**——是穿越任何市场周期的不二法门。

    ### 这套方法的精髓
    1. **动态优于静态**：投资组合需要像花园一样被精心打理，而非像雕像一样被供奉。
    2. **纪律战胜情绪**：用客观的标准和规则来指导调换决策，避免被恐惧和贪婪左右。
    3. **预防胜于治疗**：强大的初始安全边际是应对未来一切未知的最佳保险。

    ### 在当今的应用
    在信息爆炸、变化加速的今天，格雷厄姆的原则比以往任何时候都更加重要。它提醒我们，投资的成功不仅在于买得好，更在于管得好。

    格雷厄姆教导我们：**真正的投资智慧，在于认识到世界是变化的，并为此做好万全的准备。**
    """)
    st.markdown("---")
    st.markdown("""
    ## 🤔 开放性问题
    请思考以下问题：
    - 你的投资组合中，是否有你仅仅因为“曾经成功”而持有的证券？
    - 你是否建立了一套定期审查持仓的机制和标准？
    - 当面对一笔浮亏时，你的决策是基于事实还是情绪？
    - 你买入的每一项资产，其价格是否都为你预留了足够的安全边际？

    **记住格雷厄姆的智慧：管理好你的持仓，就是管理好你的未来财富。**
    """)
    st.info("""
    💡 **延伸思考**
    格雷厄姆的动态管理思想可以延伸到生活的方方面面：
    - **职业发展**：你的技能组合是否也需要定期“审查”和“调换”以适应市场？
    - **人际关系**：是否有些关系早已失去了“安全边际”，需要被重新评估？
    - **个人习惯**：那些曾经有效的习惯，在新的生活阶段是否依然适用？

    格雷厄姆的智慧不仅是一种投资哲学，更是一种积极、审慎的生活态度。
    """)
    st.success("""
    🎊 感谢你的学习！
    现在的你，已经掌握了格雷厄姆关于动态管理投资组合的核心智慧。
    将这些原则付诸实践，让你的财富在变化的世界中稳步增长。
    """)

# ============================================================================
# 主程序
# ============================================================================

def main():
    """主程序"""
    # 初始化会话状态
    if "page_5" not in st.session_state:
        st.session_state.page_5 = "🏠 首页"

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
    page_options = ["🏠 首页", "📚 核心理论详解", "🔍 历史案例研究", "📝 互动测验", "🎓 总结与反思"]
    for i, option in enumerate(page_options):
        col_idx = i % 5
        with cols[col_idx]:
            is_selected = (st.session_state.page_5 == option)
            if st.button(option, key=f"nav_5_{i}", use_container_width=True, type="primary" if is_selected else "secondary"):
                st.session_state.page_5 = option
                st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    # 路由到不同页面
    if st.session_state.page_5 == "🏠 首页":
        home_page()
    elif st.session_state.page_5 == "📚 核心理论详解":
        core_principles_page()
    elif st.session_state.page_5 == "🔍 历史案例研究":
        case_studies_page()
    elif st.session_state.page_5 == "📝 互动测验":
        quiz_page()
    elif st.session_state.page_5 == "🎓 总结与反思":
        conclusion_page()

def render_chapter():
    """渲染本章节的主页面（供 main.py 调用）"""
    main()

if __name__ == "__main__":
    main()