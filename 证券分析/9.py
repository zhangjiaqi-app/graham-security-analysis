# -*- coding: utf-8 -*-
"""资产负债分析 - 交互式学习网站
基于本杰明·格雷厄姆《证券分析》资产负债分析章节
"""

import streamlit as st

# 设置页面配置
st.set_page_config(
    page_title="9.资产负债分析",
    page_icon="📊",
    layout="wide"
)

# 初始化会话状态
if "page_9" not in st.session_state:
    st.session_state.page_9 = "🏠 首页"

# 测验相关状态
if "current_question" not in st.session_state:
    st.session_state.current_question = 0
if "quiz_completed" not in st.session_state:
    st.session_state.quiz_completed = False
if "user_answers" not in st.session_state:
    st.session_state.user_answers = {}

# ============================================================================
# 数据定义 (完全保留自原9.py)
# ============================================================================

# 核心概念与案例库
CORE_CONCEPTS = [
    {
        "title": "1. 账面价值、清算价值与市场价值的背离",
        "core_theory": """原文核心：格雷厄姆强调，股票的账面价值（尤其是有形资产净值）和清算价值是其内在价值的底线，但市场价值常常与之严重背离。投资者应关注这种背离带来的机会或风险。""",
        "modern_case": {
            "company": "伯克希尔·哈撒韦 (Berkshire Hathaway)",
            "year": "2008-2009年",
            "context": """在2008-09年全球金融危机最严峻的时刻，伯克希尔·哈撒韦的股价曾短暂跌破其每股有形账面价值。尽管公司持有大量现金、国债等高流动性资产，且保险浮存金（float）成本极低，但市场恐慌情绪导致其股价被极度低估。""",
            "analysis": """这一时刻完美体现了格雷厄姆的理论。当一家基本面稳健、资产坚实的公司，其股价因市场非理性恐慌而跌至清算价值以下时，就为价值投资者提供了极高的安全边际和绝佳的买入机会。格雷厄姆会认为，此时公司的持续经营价值显然高于其清算价值，市场的定价是错误的。"""
        }
    },
    {
        "title": "2. 流动资产价值作为投资安全边际",
        "core_theory": """原文核心：格雷厄姆认为，净流动资产价值（Net Current Asset Value, NCAV），即流动资产减去所有负债，是衡量企业清算价值的一个粗略但有效的指标。以低于NCAV的价格买入股票，能提供极高的安全边际。""",
        "modern_case": {
            "company": "网飞 (Netflix)",
            "year": "2011年",
            "context": """2011年，网飞因分拆DVD业务和提价导致用户流失、股价暴跌近80%。市场恐慌性抛售使其市值一度非常接近其净流动资产价值。尽管其商业模式需要持续投入，但其账面上的现金和预付内容许可费构成了坚实的资产基础。""",
            "analysis": """虽然网飞并非格雷厄姆式的典型“烟蒂股”，但其股价在恐慌中被推至接近净流动资产价值的水平，清晰地展示了市场价格与内在价值的背离。对于理解其业务模式的投资者而言，这提供了一个观察格雷厄姆“安全边际”原则在现代市场中如何显现的窗口，即市场情绪可以导致优质资产被错误定价。"""
        }
    },
    {
        "title": "3. 资本结构与杠杆效应",
        "core_theory": """原文核心：格雷厄姆详细论述了资本结构（债务与股权的比例）如何放大收益和风险。高杠杆（投机性资本结构）在景气时能极大提升股东回报，但在萧条时会加速企业崩溃。""",
        "modern_case": {
            "company": "特斯拉 (Tesla) vs. 丰田 (Toyota)",
            "year": "2010年代",
            "context": """特斯拉在2010年代大部分时间都处于高杠杆、高增长、高亏损的状态，其资本结构极具投机性。而丰田则一直保持着极其稳健的资产负债表，拥有巨额现金储备和极低的净负债。""",
            "analysis": """在2020年新能源车大牛市中，特斯拉的股价一飞冲天，其高杠杆的资本结构将市场对其未来增长的乐观预期成倍地反映在股价上。相反，丰田的股价表现则相对平稳。这完美诠释了格雷厄姆关于不同资本结构在不同市场环境下表现差异的论断。当市场情绪转向悲观时（如2022年），特斯拉的股价波动也远大于丰田。"""
        }
    },
    {
        "title": "4. 收益来源的质量分析",
        "core_theory": """原文核心：格雷厄姆警告，必须分析收益的来源。来自核心业务的稳定收益与来自一次性资产出售或会计调整的收益，其质量和可持续性截然不同。""",
        "modern_case": {
            "company": "通用汽车 (General Motors) 的自动驾驶部门Cruise",
            "year": "近年",
            "context": """通用汽车在财报中曾将Cruise的估值变动计入收益。当软银等投资者以高估值注资Cruise时，通用汽车在账面上确认了巨额的未实现收益。""",
            "analysis": """这种收益并非来自汽车制造和销售的核心业务，而是源于其子公司股权的市场估值变动。格雷厄姆会认为这种收益质量很低，不应作为评估公司持续盈利能力的基础。一旦Cruise的发展不及预期（如2023年因安全事故暂停运营），这部分虚增的收益就会消失，甚至变成亏损。"""
        }
    },
    {
        "title": "5. 管理层与股东利益的一致性",
        "core_theory": """原文核心：格雷厄姆批判了管理层与股东利益不一致的问题，如过度的薪酬、不合理的股份回购、以及为了维护自身地位而拒绝有利的收购或清算。""",
        "modern_case": {
            "company": "苹果 (Apple)",
            "year": "2012年至今",
            "context": """自2012年起，苹果启动了史上规模最大的股份回购计划之一，动用了数千亿美元的现金储备。此举是在公司缺乏更高回报的内部投资机会的背景下进行的。""",
            "analysis": """这一举措可以被视为管理层与股东利益高度一致的典范。在缺乏更高回报的内部投资机会时，将巨额现金以回购的方式返还给股东，直接提升了每股收益和股东价值。这与格雷厄姆所批评的那些囤积现金、挥霍无度或进行低效并购的管理层形成了鲜明对比，符合格雷厄姆关于资本应有效配置以服务股东利益的原则。"""
        }
    }
]

# 格雷厄姆原则速查
GRAHAM_CHEAT_SHEET = """格雷厄姆资产负债分析核心原则速查

安全边际原则
- 核心：永远以远低于内在价值的价格买入
- 应用：当股价低于净流动资产价值时，提供极高安全边际
- 警示：避免支付超过内在价值的高价

资产价值优先
- 关注资产而非仅仅收益：清算价值是重要的估值底线
- 账面价值：有形资产净值是保守的估值基准
- 流动资产：净流动资产价值（NCAV）是粗略但有效的清算指标

警惕高杠杆
- 投机性资本结构：过高的债务比例会放大风险
- 繁荣期陷阱：高杠杆在景气时看似提升回报
- 萧条期风险：会加速企业崩溃，普通股可能归零

收益质量分析
- 核心业务收益：具有可持续性和可预测性
- 非经常性损益：一次性资产出售收益质量低
- 避免误导：不应依赖会计调整或估值变动

管理层问责
- 股东是所有者：管理层是股东的代理人
- 积极行使权利：通过投票、沟通确保经营策略符合股东利益
- 拒绝平庸：要求合理的分红、回购和资本配置

投资与投机界限
- 16倍市盈率上限：超过此值本质是投机行为
- 基于历史：真正的投资基于资产价值和历史平均盈利
- 避免预期陷阱：不过度依赖未来增长预期

资本结构调整
- 追溯调整：根据当前股本调整历史每股收益
- 比较有效性：确保跨年度盈利趋势的可比性
- 关注股本变化：新股发行、股票分割、债转股等

"廉价股"警示
- 虚假廉价：低股价不等于价值低估
- 基本面前提：健康的资产负债表和可持续盈利能力
- 避免陷阱：业务萎缩、财务恶化或欺诈导致的低价

股票即所有权
- 核心理念：股票是对公司一部分所有权的凭证
- 资产含金量：通过分析资产质量判断所有权价值
- 安全底线：清算价值保护股东免受极端损失
"""

# 测验问题
QUIZ_QUESTIONS = [
    {
        "question": "根据格雷厄姆的理论，为什么一家公司的股票市场价格长期低于其净流动资产价值（流动资产减去所有负债）是不合理的？",
        "answer": "因为净流动资产价值近似于公司的清算价值底线。如果公司持续经营的价值低于其关门清算的价值，理性的股东应要求公司进行清算或资产出售，从而将价值返还给股东。因此，长期低于此价值的市场价格要么反映了市场对公司未来极度悲观的预期，要么就是一个错误定价，为价值投资者提供了安全边际。"
    },
    {
        "question": "格雷厄姆将'收益来源'视为分析的关键。请解释为什么来自核心业务运营的收益比来自出售固定资产或金融资产的收益更受重视？",
        "answer": "因为核心业务运营产生的收益具有可持续性和可预测性，它反映了公司商业模式的健康程度和竞争力。而出售资产获得的收益是一次性的、不可持续的，它消耗了公司的资产基础，并不能保证未来还能产生同等水平的利润。依赖非经常性损益的公司，其真实盈利能力被高估了。"
    },
    {
        "question": "在格雷厄姆的框架下，一个'投机性资本结构'具体指什么？它在经济繁荣和萧条时期分别会对普通股股东产生什么影响？",
        "answer": """"投机性资本结构"指的是公司使用了过高的债务比例，特别是相对于其盈利能力和资产价值而言。在经济繁荣期，由于固定利息成本不变，公司利润的增加会以更高的倍数放大到普通股股东的每股收益上，从而推高股价。但在经济萧条期，利润下滑甚至亏损时，高额的固定利息支出会加速侵蚀股东权益，甚至可能导致公司破产，使普通股变得一文不值。"""
    },
    {
        "question": "格雷厄姆认为，仅仅因为一家公司不想清算，其股票的清算价值就毫无意义，这种观点正确吗？为什么？",
        "answer": "不正确。格雷厄姆认为，清算价值是衡量公司内在价值的重要基准和安全边际。即使公司不打算清算，但如果其股价长期远低于清算价值，这本身就说明公司的持续经营未能为股东创造价值。理性的股东有权质疑管理层的经营策略，并可能推动公司改变，例如通过出售部分资产、分红或回购股票等方式，将被市场低估的价值释放出来。"
    },
    {
        "question": "在分析一家拥有大量现金和短期投资的科技公司时，格雷厄姆的'净流动资产价值'指标可能会遇到什么局限性？",
        "answer": "该指标的局限性在于它忽略了公司的未来盈利能力。对于像早期的亚马逊或现在的英伟达这样的公司，其价值主要来自于未来的增长潜力和无形资产（如技术、网络效应、品牌），而非当前的账面资产。如果机械地套用NCAV标准，可能会错过这些伟大的成长型公司，因为它们的市值通常远高于其净流动资产价值。"
    },
    {
        "question": "格雷厄姆区分了'投资性'和'投机性'的股票估值。他认为，以超过过去七年平均收益16倍的价格买入一只股票，本质上是一种什么行为？",
        "answer": "格雷厄姆认为，这本质上是一种投机行为，而非投资行为。他主张，真正的投资应基于对公司资产价值和历史平均盈利能力的保守评估，16倍的市盈率是他为谨慎投资者设定的上限。超过这个界限，价格就过多地依赖于对未来增长的乐观预期，而这超出了严谨证券分析的范畴。"
    },
    {
        "question": "为什么格雷厄姆特别强调要对财务报表中的每股收益数据进行'资本结构变化调整'？",
        "answer": "因为公司在考察期内可能会发行新股、进行股票分割或反向分割、或债转股等操作，这些都会改变流通股的数量。如果不根据当前的股本结构对历史每股收益进行追溯调整，就无法进行跨年度的有效比较，也无法准确评估公司真实的盈利趋势和稳定性。"
    },
    {
        "question": "格雷厄姆指出，许多'廉价股'（股价低于10美元）的投资者最终亏钱，主要原因是什么？",
        "answer": "主要原因是他们投资的并非真正意义上的'廉价股'，而是基本面糟糕的公司。这些公司的低股价是其业务萎缩、财务状况恶化或存在欺诈的结果，其低股价是'虚假的廉价'。真正的廉价股应该具备健康的资产负债表和可持续的盈利能力，只是暂时被市场低估。"
    },
    {
        "question": "格雷厄姆如何看待管理层的角色？他认为股东应该如何应对管理层与自身利益不一致的情况？",
        "answer": "格雷厄姆认为管理层是股东的代理人，其首要职责是维护股东的利益。但他观察到现实中管理层常为自身利益行事。股东不应被动接受，而应积极行使所有权，通过投票、沟通甚至更换管理层等方式，确保公司的经营策略（如分红、回购、投资决策）符合股东的最佳利益。"
    },
    {
        "question": "格雷厄姆的整个分析框架建立在一个核心理念之上，即'股票不仅仅是一个交易代码，更是代表了对公司一部分所有权的凭证'。这一理念如何体现在他对资产负债表的重视上？",
        "answer": "这一理念直接体现在他对资产负债表的深度剖析上。他关注账面价值、流动资产价值和清算价值，就是在评估作为公司所有者，股东在理论上能够分得多少实实在在的资产。他通过分析资产的质量和负债的结构，来判断这份'所有权'的真实含金量和安全性，而不是仅仅关注其在市场上的交易价格。"
    }
]


# ============================================================================
# 页面函数 (按照2.py的结构重写)
# ============================================================================

def home_page():
    """首页"""
    st.title("📊 9. 资产负债分析")
    st.markdown(""" --- """)

    # 简介部分
    st.markdown("""
    ## 关于本杰明·格雷厄姆
    本杰明·格雷厄姆被誉为"价值投资之父"，他是沃伦·巴菲特的导师，也是现代证券分析的奠基人。

    在他的经典著作《证券分析》中，格雷厄姆将资产负债表视为评估企业内在价值的基石。他教导我们，股票首先代表的是对公司资产的一部分所有权，其价值应由资产的质量和数量来锚定。

    在本模块中，你将学习格雷厄姆如何从资产负债表出发，构建安全边际，识别市场错误定价，并理解资本结构、收益质量和管理层行为对投资价值的影响。
    """)
    st.markdown(""" --- """)

    # 核心思想摘要
    st.markdown("## 📌 核心思想摘要")
    core_principles_home = [
        {"title": "资产价值优先", "description": "关注账面价值、清算价值和净流动资产价值（NCAV）。"},
        {"title": "安全边际", "description": "以远低于内在价值（尤其是NCAV）的价格买入，提供下行保护。"},
        {"title": "警惕高杠杆", "description": "高杠杆在繁荣期放大收益，在萧条期加速毁灭。"},
        {"title": "股票即所有权", "description": "投资前先问：作为所有者，我能分到什么实实在在的资产？"}
    ]

    cols = st.columns(2)
    for i, principle in enumerate(core_principles_home):
        with cols[i % 2]:
            with st.expander(f"### {principle['title']}", expanded=True):
                st.info(principle['description'])


def concepts_cases_page():
    """核心概念与案例库页面"""
    st.title("📚 核心概念与案例库")
    st.markdown("---")
    st.info("以下5个核心概念来自格雷厄姆的资产负债分析理论，每个概念都配有2010年后的真实案例")
    for i, concept in enumerate(CORE_CONCEPTS, 1):
        with st.expander(f"### {concept['title']}", expanded=(i == 1)):
            st.markdown("#### 原文核心")
            st.markdown(concept['core_theory'])
            st.markdown("---")
            st.markdown(f"#### 2010年后案例 - {concept['modern_case']['company']} ({concept['modern_case']['year']})")
            st.markdown("案例情境：")
            st.markdown(concept['modern_case']['context'])
            st.markdown("---")
            st.markdown("格雷厄姆理论分析：")
            st.markdown(concept['modern_case']['analysis'])


def cheat_sheet_page():
    """格雷厄姆原则速查页面"""
    st.title("🔍 格雷厄姆原则速查")
    st.markdown("---")
    st.info("这是格雷厄姆资产负债分析章节中最重要的可操作原则的快速参考")
    st.markdown(GRAHAM_CHEAT_SHEET)


def quiz_page():
    """互动问答测验页面"""
    st.title("📝 互动知识测验")
    total_questions = len(QUIZ_QUESTIONS)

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
        # 进度显示
        progress = (st.session_state.current_question + 1) / total_questions
        st.progress(progress, text=f"问题 {st.session_state.current_question + 1} / {total_questions}")
        st.markdown("---")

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
    本杰明·格雷厄姆在《证券分析》中阐述的资产负债分析框架，虽然写于近一个世纪之前，但其核心原则——**资产价值优先、安全边际、警惕杠杆、穿透数字、股东至上**——构成了价值投资的坚固基石。

    ### 这套方法的精髓
    1. **回归本源**：股票首先是所有权凭证，其价值根植于公司的资产负债表。
    2. **安全第一**：通过购买价格与内在价值（尤其是清算价值）之间的巨大差距来保护自己。
    3. **穿透表象**：不仅要看数字，更要分析数字背后的资产质量和管理层意图。
    4. **逆向思维**：在市场恐慌导致优质资产被错误定价时，勇敢行动。

    ### 在当今的应用
    格雷厄姆的原则提供了一套清晰、客观的框架，帮助投资者在任何时代都能识别出真正被低估的资产，远离那些依靠高杠杆和故事驱动的投机泡沫。

    格雷厄姆教导我们：**投资不是关于预测未来，而是关于在当下用合理的价格购买实实在在的价值。**
    """)
    st.markdown("---")
    st.markdown("""
    ## 🤔 开放性问题
    请思考以下问题：
    - 你最近关注的一家公司，其市值与其有形资产净值相比如何？是否存在巨大的溢价或折价？
    - 如果这家公司明天就清算，作为股东你能拿回多少钱？这个数字和你买入的价格相比如何？
    - 该公司的资本结构是稳健的还是激进的？在经济下行周期中，它的债务水平是否构成威胁？
    - 公司的管理层是在为股东创造价值，还是在追求自身的利益？

    **记住格雷厄姆的智慧：市场短期是投票机，长期是称重机。你的任务是找到那些重量远超其当前价格的资产。**
    """)
    st.info("""
    💡 **延伸思考**
    你是否可以将格雷厄姆的这些原则应用到其他领域？
    - 在购买房产时，你是看它的“故事”（学区、概念），还是看它的租金回报率和重置成本？
    - 在个人财务管理中，你的“资产负债表”健康吗？你的净资产是否在稳步增长？
    - 在做职业选择时，你是在追逐短期高薪（高杠杆），还是在积累长期可复用的技能和资产（有形资产）？

    格雷厄姆的智慧不仅适用于投资，更是一种通用的、基于价值的决策哲学。
    """)
    st.success("""
    🎊 感谢你的学习！
    现在的你，已经掌握了格雷厄姆资产负债分析的核心智慧。
    将这些原则应用到实践中，让你的投资更加稳健、更加理性。
    """)


# ============================================================================
# 主程序
# ============================================================================

def main():
    """主程序"""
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
    page_options = ["🏠 首页", "📚 核心概念与案例库", "🔍 格雷厄姆原则速查", "📝 互动知识测验", "🎓 总结与反思"]
    for i, option in enumerate(page_options):
        col_idx = i % 5
        with cols[col_idx]:
            is_selected = (st.session_state.page_9 == option)
            if st.button(option, key=f"nav_9_{i}", use_container_width=True,
                         type="primary" if is_selected else "secondary"):
                st.session_state.page_9 = option
                # 重置测验状态当离开测验页时（可选）
                if option != "📝 互动知识测验":
                    st.session_state.current_question = 0
                    st.session_state.quiz_completed = False
                st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

    # 路由到不同页面
    if st.session_state.page_9 == "🏠 首页":
        home_page()
    elif st.session_state.page_9 == "📚 核心概念与案例库":
        concepts_cases_page()
    elif st.session_state.page_9 == "🔍 格雷厄姆原则速查":
        cheat_sheet_page()
    elif st.session_state.page_9 == "📝 互动知识测验":
        quiz_page()
    elif st.session_state.page_9 == "🎓 总结与反思":
        conclusion_page()


def render_chapter():
    """渲染本章节的主页面（供 main.py 调用）"""
    main()


if __name__ == "__main__":
    main()