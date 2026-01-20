# -*- coding: utf-8 -*-
"""
总·格雷厄姆证券分析学习系统 - Streamlit Web应用
Graham Security Analysis Learning System - Interactive Web App
"""

import streamlit as st
from typing import Dict, List
import json


# ==================== 页面配置 ====================
st.set_page_config(
    page_title="总·格雷厄姆证券分析学习系统",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==================== 自定义CSS样式 ====================
st.markdown("""
<style>
    /* 全局样式 - 提高整体可读性 */
    body {
        color: #1a1a1a;
        line-height: 1.6;
        background-color: #ffffff !important;
    }

    /* 主内容区域背景 */
    .main .block-container {
        background-color: #ffffff !important;
    }

    /* 整个页面背景 */
    [data-testid="stAppViewContainer"] {
        background-color: #ffffff !important;
    }

    /* 侧边栏背景 */
    [data-testid="stSidebar"] {
        background-color: #ffffff !important;
    }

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

    /* 原则卡片 - 深色文字 */
    .principle-card {
        background: #ffffff;
        color: #1a1a1a !important;
        padding: 1.8rem;
        border-radius: 12px;
        box-shadow: 0 2px 15px rgba(0,0,0,0.08);
        margin-bottom: 1.5rem;
        border-left: 5px solid #667eea;
        line-height: 1.7;
    }

    .principle-card strong {
        color: #2c3e50 !important;
        font-weight: 600;
    }

    /* 案例框 - 浅灰背景，深色文字 */
    .case-box {
        background: #f0f2f5;
        color: #1a1a1a !important;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #28a745;
        margin: 1.5rem 0;
        line-height: 1.7;
    }

    .case-box strong {
        color: #1e7e34 !important;
        font-weight: 600;
    }

    /* 引用框 - 浅黄背景，深色文字 */
    .quote-box {
        background: #fff9e6;
        color: #1a1a1a !important;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #ffc107;
        margin: 1.5rem 0;
        font-style: italic;
        line-height: 1.7;
        border: 1px solid #ffeaa7;
    }

    .quote-box strong {
        color: #2c3e50 !important;
        font-weight: 600;
    }

    /* 公式框 - 浅蓝背景，深色文字 */
    .formula-box {
        background: #e3f2fd;
        color: #1a1a1a !important;
        padding: 2rem;
        border-radius: 12px;
        border: 3px solid #3498db;
        margin: 1.5rem 0;
        text-align: center;
        font-size: 1.2rem;
        font-weight: 600;
        font-family: 'Courier New', monospace;
        line-height: 1.8;
        box-shadow: 0 2px 10px rgba(52, 152, 219, 0.15);
    }

    /* 术语卡片 */
    .term-card {
        background: #ffffff;
        color: #1a1a1a !important;
        padding: 1.2rem;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
        margin-bottom: 0.8rem;
        line-height: 1.6;
    }

    .term-card strong {
        color: #2c3e50 !important;
        font-weight: 600;
    }

    /* 对比表格样式 */
    .comparison-table {
        margin: 1.5rem 0;
    }

    /* 进度条 */
    .progress-bar {
        height: 25px;
        border-radius: 12px;
        overflow: hidden;
    }

    /* 习题选项 */
    .quiz-option {
        margin: 0.8rem 0;
        padding: 1rem;
        border-radius: 8px;
        border: 1px solid #e0e0e0;
        background: #ffffff;
        color: #1a1a1a !important;
        line-height: 1.6;
    }

    /* 正确答案 */
    .correct-answer {
        background: #d4edda !important;
        color: #155724 !important;
        border-color: #28a745 !important;
    }

    /* 错误答案 */
    .wrong-answer {
        background: #f8d7da !important;
        color: #721c24 !important;
        border-color: #dc3545 !important;
    }

    /* 标题样式 */
    h1, h2, h3, h4 {
        color: #2c3e50 !important;
        font-weight: 600;
    }

    h3 {
        font-size: 1.4rem;
        margin: 1.5rem 0 1rem 0;
        color: #1a1a1a !important;
        border-bottom: 2px solid #e0e0e0;
        padding-bottom: 0.5rem;
    }

    /* 列表样式 */
    ul, ol {
        color: #2c3e50 !important;
        line-height: 1.8;
        margin: 1rem 0;
    }

    li {
        margin: 0.5rem 0;
        padding-left: 0.5rem;
    }

    /* 段落样式 */
    p {
        color: #1a1a1a !important;
        line-height: 1.8;
        margin: 1rem 0;
    }

    /* 提高markdown内容的可读性 */
    .stMarkdown {
        color: #1a1a1a !important;
    }

    /* 按钮样式 - 绿色背景 */
    /* 使用更激进的通用选择器 */
    button,
    .stButton button,
    div[class*="stButton"] button,
    div[data-testid*="stButton"] button,
    [class*="stButton"] button,
    div.stButton button,
    button[style*="background"] {
        background-color: #28a745 !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.5rem 1.5rem !important;
        font-weight: 600 !important;
        transition: all 0.2s ease !important;
        cursor: pointer !important;
    }

    /* 强制所有流式布局中的按钮 */
    .stButton > div > button,
    div[class*="stButton"] > div > button,
    [data-testid*="stButton"] > div > button {
        background-color: #28a745 !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.5rem 1.5rem !important;
        font-weight: 600 !important;
        transition: all 0.2s ease !important;
        cursor: pointer !important;
    }

    [class*="stButton"] button:hover,
    .stButton button:hover,
    div[data-testid="stButton"] button:hover,
    div.stButton button:hover,
    button[style*="background"]:hover {
        background-color: #218838 !important;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(40, 167, 69, 0.3) !important;
    }

    [class*="stButton"] button:active,
    .stButton button:active,
    div[data-testid="stButton"] button:active,
    div.stButton button:active,
    button[style*="background"]:active {
        transform: translateY(0px);
        background-color: #1e7e34 !important;
    }

    /* 次要按钮 - 浅绿色 */
    button[kind="secondary"],
    button[data-kind="secondary"] {
        background-color: #90ee90 !important;
        color: #ffffff !important;
    }

    button[kind="secondary"]:hover {
        background-color: #69c169 !important;
    }

    /* 终极通用按钮选择器 - 覆盖所有按钮 */
    * button,
    div button,
    .stButton button {
        background-color: #28a745 !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.5rem 1.5rem !important;
        font-weight: 600 !important;
        transition: all 0.2s ease !important;
        cursor: pointer !important;
    }

    * button:hover,
    div button:hover,
    .stButton button:hover {
        background-color: #218838 !important;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(40, 167, 69, 0.3) !important;
    }

    /* 单选框和复选框选中状态 - 白色背景 */
    .stRadio > div > label > div > div,
    .stCheckbox > div > label > div > div {
        background-color: #ffffff !important;
        border-color: #28a745 !important;
    }

    /* 输入框边框 */
    input[type="text"],
    textarea,
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        border-color: #28a745 !important;
    }

    input[type="text"]:focus,
    textarea:focus {
        border-color: #667eea !important;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.2) !important;
    }
</style>
""", unsafe_allow_html=True)


# ==================== 数据模块 ====================

class LearningData:
    """学习数据类"""

    @staticmethod
    def get_principles() -> Dict:
        """获取核心投资原则"""
        return {
            "1": {
                "name": "安全边际 (Margin of Safety)",
                "icon": "🛡️",
                "quote": "在华尔街，安全边际概念与分散化原则一样，都是投资的核心支柱。安全边际是指证券的市场价格与其内在价值之间的差额，这个差额为投资者提供了保护，使其能够在分析不完美或未来发生变化时仍然避免遭受重大损失。",
                "explanation": "安全边际就像买衣服时打折买到的价格。如果你判断一件商品值100元，但只花60元买下来，那40元的差额就是你的'安全边际'。万一你的判断有误（其实只值80元），你还是赚钱的。在股市中，安全边际就是用低于公司真实价值的价格买入股票，给自己留出犯错的空间。",
                "cases": [
                    {
                        "year": "2023年",
                        "case": "硅谷银行倒闭",
                        "detail": "SVB在高通胀环境下，将储户存款大量投资于长期国债和MBS。当储户恐慌取款时，被迫以亏损价格出售这些资产。",
                        "lesson": "SVB忽视了'资产流动性'这一安全边际要素。资产虽有价值，但无法在短期内以合理价格变现，导致资不抵债。"
                    },
                    {
                        "year": "2024年",
                        "case": "高估值科技股暴跌",
                        "detail": "AI热潮中，部分科技股市盈率高达100倍以上，远超历史平均水平。如某AI概念股从高点暴跌70%。",
                        "lesson": "投资者忽视了安全边际，在价格远高于内在价值时追高，当市场情绪反转时遭受巨大损失。"
                    },
                    {
                        "year": "2025年",
                        "case": "房地产信托基金危机",
                        "detail": "商业地产REITs因利率上升和办公需求下降，价格腰斩。许多投资者在收益率看似诱人时买入，但忽视了资本贬值风险。",
                        "lesson": "高收益率≠安全边际。投资者没有考虑租金下降和资产贬值对安全边际的侵蚀。"
                    }
                ]
            },
            "2": {
                "name": "内在价值 (Intrinsic Value)",
                "icon": "💎",
                "quote": "内在价值是指由资产、收益、股息等事实确定的价值，与市场价格无关。它不是一个精确的数字，而是一个大致的范围。确定内在价值需要全面分析企业的财务状况，包括资产负债表、损益表以及未来的盈利能力。",
                "explanation": "内在价值就像一家公司的'真实身价'，不是股市上每天波动的价格。比如一家公司每天股价在10-15元之间跳动，但它的内在价值可能是12元。格雷厄姆认为，内在价值不是一个精确数字，而是一个合理区间（比如11-13元），因为未来很难100%预测准确。",
                "cases": [
                    {
                        "year": "2023年",
                        "case": "英伟达股价波动",
                        "detail": "2023年初市值约4000亿，到年底突破1万亿美元，2024年继续暴涨至2万亿以上。",
                        "lesson": "短期内内在价值不可能增长5倍，这是市场情绪驱动。虽然AI前景光明，但股价已大幅透支未来多年的增长。"
                    },
                    {
                        "year": "2024年",
                        "case": "某中概股私有化",
                        "detail": "某公司在美股市场股价被严重低估，管理层决定以高于市场价30%的价格私有化。",
                        "lesson": "市场价格已远低于内在价值，管理层利用了这个错误定价机会，体现了内在价值的判断能力。"
                    },
                    {
                        "year": "2025-2026年",
                        "case": "A股'破净股'现象",
                        "detail": "许多银行、地产股股价低于每股净资产（市净率<1）。",
                        "lesson": "这可能代表市场过度悲观，但也可能反映真实的资产质量担忧。投资者需要深入分析内在价值才能判断是否是机会。"
                    }
                ]
            },
            "3": {
                "name": "盈利稳定性 (Earnings Stability)",
                "icon": "📈",
                "quote": "稳定的盈利记录是优质企业的标志。我们更倾向于选择那些在过去10年中持续盈利、且盈利波动较小的公司。盈利的稳定性比暂时的高盈利更重要。投资者应该警惕那些盈利突然大幅增长但缺乏历史支撑的公司。",
                "explanation": "盈利稳定性就像找工作时看一个人10年的收入记录，而不是只看某一年暴赚了多少。一家公司如果连续10年每年都能赚1-2亿，比某年突然赚了10亿但之前都在亏损的公司更可靠。稳定的盈利说明公司有持续的竞争力。",
                "cases": [
                    {
                        "year": "2023年",
                        "case": "某新能源车企",
                        "detail": "因政府补贴政策变动，从盈利转为巨额亏损，股价暴跌。",
                        "lesson": "过去盈利依赖补贴而非经营能力，盈利缺乏稳定性基础。"
                    },
                    {
                        "year": "2024年",
                        "case": "AI算力公司",
                        "detail": "数据中心需求激增导致短期盈利暴增，但竞争加剧后利润率迅速下降。",
                        "lesson": "短期盈利暴增不等于稳定盈利。投资者需要区分周期性增长和结构性增长。"
                    },
                    {
                        "year": "2025年",
                        "case": "消费龙头公司",
                        "detail": "即使在经济下行周期，某消费品牌仍保持稳定盈利。",
                        "lesson": "展示了真正的盈利稳定性，穿越经济周期的能力是其长期价值的核心。"
                    }
                ]
            },
            "4": {
                "name": "资产保障 (Asset Protection)",
                "icon": "🏛️",
                "quote": "对于债券投资者来说，资产价值是重要的安全保障。如果公司的有形资产净值大幅高于其债务，即使盈利暂时下降，债券持有人的利益也能得到保护。股票投资者也应该关注公司的资产质量，特别是流动资产和净营运资本。",
                "explanation": "资产保障就像买房时首付。如果你花50万买一套价值100万的房子，即使房价跌到80万，你还是安全的。投资也是一样，如果一家公司有大量有形资产（厂房、设备、现金等）作为支撑，即使遇到困难，这些资产也能提供保护。",
                "cases": [
                    {
                        "year": "2023年",
                        "case": "银行危机中的'大而不倒'",
                        "detail": "拥有强大资产负债表的大银行在危机中存活，而资产质量差的中小银行倒闭。",
                        "lesson": "充足的资本金和高质量资产提供了安全缓冲。"
                    },
                    {
                        "year": "2024年",
                        "case": "某科技公司破产",
                        "detail": "该公司轻资产运营，缺乏有形资产，业务一旦受阻就无法继续。",
                        "lesson": "缺乏资产保障使得公司抗风险能力极弱。"
                    },
                    {
                        "year": "2025-2026年",
                        "case": "制造业复苏",
                        "detail": "拥有大量固定资产的制造企业，在经济复苏时产能可以快速转化收益。",
                        "lesson": "闲置资产在经济周期下行时看似负担，但上行时成为价值来源。"
                    }
                ]
            },
            "5": {
                "name": "区分投资与投机 (Investment vs Speculation)",
                "icon": "⚖️",
                "quote": "投资是基于详尽的分析，承诺本金安全并获得满意回报的操作。不符合这些要求的都是投机。投资和投机并不总是被清晰区分，但区分它们至关重要。1929年大崩盘的根本原因是公众将投机行为误认为投资。",
                "explanation": "投资和投机的区别就像买房和炒房。买房是投资，因为你研究过地段、价格、未来价值，计划长期持有获得稳定回报。炒房是投机，因为你只是觉得'明天会涨'就买，不考虑房子值多少钱，只想着有人会用更高价格接盘。格雷厄姆认为，1929年股灾就是因为太多人把投机当成了投资。",
                "cases": []
            }
        }

    @staticmethod
    def get_formulas() -> Dict:
        """获取分析公式"""
        return {
            "1": {
                "name": "内在价值 - 市盈率法",
                "icon": "📊",
                "formula": "内在价值 = 正常每股收益 × 保守市盈率（8-12倍）",
                "notes": [
                    "适用于盈利稳定的企业",
                    "保守市盈率通常取8-10倍",
                    "对于高增长企业可调整至12-15倍"
                ]
            },
            "2": {
                "name": "内在价值 - 资产净值法",
                "icon": "📊",
                "formula": "每股内在价值 = （有形资产总值 - 总负债）/ 发行在外股数",
                "notes": [
                    "适用于资产型公司（如银行、地产）",
                    "需扣除无形资产商誉"
                ]
            },
            "3": {
                "name": "内在价值 - 净净资产法（格雷厄姆经典）",
                "icon": "📊",
                "formula": "净净价值 = 现金 + 应收账款×0.75 + 存货×0.66 - 流动负债\n安全买入价 = 净净价值 × 0.67",
                "notes": [
                    "适用于极度低估的'廉价证券'",
                    "是格雷厄姆最保守的估值方法",
                    "对应收账款和存货进行保守折扣"
                ]
            },
            "4": {
                "name": "安全边际计算",
                "icon": "🛡️",
                "formula": "安全边际 = （内在价值 - 市场价格）/ 内在价值 × 100%",
                "standards": [
                    "最低安全边际：33%以上",
                    "理想安全边际：50%以上"
                ]
            },
            "5": {
                "name": "债券安全系数",
                "icon": "💰",
                "formula": "利息保障倍数 = 税前利润 / 利息费用",
                "standards": [
                    "投资级债券：利息保障倍数 > 5倍",
                    "次级债券：利息保障倍数 > 3倍"
                ]
            },
            "6": {
                "name": "流动性比率",
                "icon": "💧",
                "formula": "流动比率 = 流动资产 / 流动负债\n速动比率 = （现金 + 有价证券 + 应收账款）/ 流动负债",
                "standards": [
                    "流动比率 > 2",
                    "速动比率 > 1"
                ]
            },
            "7": {
                "name": "股息收益率",
                "icon": "📈",
                "formula": "股息收益率 = 每股股息 / 每股价格 × 100%",
                "standards": [
                    "稳健投资组合平均股息率 > 3%",
                    "个股股息率至少应达到无风险利率的1.5倍"
                ]
            }
        }

    @staticmethod
    def get_terms() -> Dict:
        """获取术语词典"""
        return {
            "内在价值": {
                "definition": "由企业资产、收益、股息等事实确定的客观价值，与市场价格无关。",
                "application": "估值模型的基石，所有价值投资的核心概念。"
            },
            "安全边际": {
                "definition": "市场价格低于内在价值的差额，为分析错误和未来变化提供保护。",
                "application": "风险管理的核心思想，现代风险管理理论的基础。"
            },
            "市场先生": {
                "definition": "格雷厄姆将市场拟人化，比喻市场情绪如躁郁症患者，时而乐观时而悲观。",
                "application": "行为金融学的先驱思想，解释市场非理性波动。"
            },
            "廉价证券": {
                "definition": "价格远低于内在价值的证券，通常因暂时性问题被市场过度抛售。",
                "application": "价值投资者的主要目标来源。"
            },
            "盈利能力": {
                "definition": "企业持续创造盈利的能力，比单期盈利更重要。",
                "application": "ESG投资中'可持续性'概念的源头。"
            },
            "流动资产净值": {
                "definition": "流动资产减去流动负债，衡量短期偿债能力。",
                "application": "现代财务分析的基础指标。"
            },
            "投资": {
                "definition": "基于详尽分析、承诺本金安全并获得满意回报的操作。",
                "application": "与投机区分的黄金标准。"
            },
            "投机": {
                "definition": "不基于充分分析的操作，或承诺本金安全的操作。",
                "application": "高风险交易，应与投资明确区分。"
            },
            "分散化": {
                "definition": "将资金分散到多个不相关的投资中，降低整体风险。",
                "application": "现代投资组合理论的核心。"
            },
            "防御型投资者": {
                "definition": "追求安全、避免重大损失、不愿花大量时间研究市场的保守投资者。",
                "application": "指数基金的核心理念来源。"
            },
            "积极型投资者": {
                "definition": "愿意投入时间精力研究市场，寻求超越市场平均回报的投资者。",
                "application": "主动型投资者的原型。"
            }
        }

    @staticmethod
    def get_speculation_comparison() -> Dict:
        """获取投资与投机对比数据"""
        return {
            "historical": {
                "period": "1927-1933年市场",
                "points": [
                    {"title": "公众心态", "content": "公众被股市上涨的表象迷惑，将投机行为误认为是投资。他们相信股市永远上涨，忽视了基本面分析。"},
                    {"title": "金融媒体", "content": "金融媒体助长了投机氛围，不断强调股市的上涨，而对风险轻描淡写。"},
                    {"title": "专业机构", "content": "许多所谓的专业投资者也参与投机，失去了应有的审慎态度。"},
                    {"title": "市场估值", "content": "1929年的市场估值完全脱离了基本面，市盈率达到了天文数字。"}
                ]
            },
            "current": {
                "period": "2025-2026年AI股热潮",
                "comparisons": [
                    {"aspect": "新技术叙事", "historical": "'新时代经济理论' - 认为新技术让传统估值方法过时", "current": "'AI革命将改变一切' - AI公司估值不应受传统方法限制"},
                    {"aspect": "市场情绪", "historical": "股票买入'不问价格'", "current": "AI概念股'抢筹式'买入"},
                    {"aspect": "估值水平", "historical": "许多股票市盈率超100倍", "current": "部分AI股市销率超50倍，市盈率无法计算"},
                    {"aspect": "媒体角色", "historical": "媒体不断唱多", "current": "社交媒体大V、财经媒体持续炒作AI概念"},
                    {"aspect": "散户参与", "historical": "散户大规模入市", "current": "零佣金、社交媒体推动散户蜂拥至AI相关ETF和个股"},
                    {"aspect": "'这次不同'论调", "historical": "'这次不一样，经济进入新时代'", "current": "'AI是史无前例的技术革命，不能用旧眼光看待'"}
                ]
            }
        }

    @staticmethod
    def get_exercises() -> Dict:
        """获取习题数据"""
        return {
            "single_choice": [
                {
                    "id": "SC1",
                    "question": "根据格雷厄姆的定义，以下哪种行为符合'投资'的标准？",
                    "options": ["A. 听说某股要涨，立即买入", "B. 基于技术分析图表买入股票", "C. 经过财务分析，以低于内在价值的价格买入并承诺本金安全", "D. 因为所有媒体都在报道而买入热门股票"],
                    "correct": 2,
                    "explanation": """格雷厄姆在书中明确定义："投资是基于详尽的分析，承诺本金安全并获得满意回报的操作。"

- 选项A、B、D都缺乏"详尽分析"这一核心要素
- 选项A和B没有考虑"本金安全"
- 选项D是典型的"羊群效应"，格雷厄姆在书中特别警告这种行为是投机而非投资

**现实印证**：2023年硅谷银行倒闭前，许多储户和投资者没有分析银行的资产负债表结构，只是因为"大银行不会倒"的错觉而持有资产，最终遭受损失。"""
                },
                {
                    "id": "SC2",
                    "question": "格雷厄姆建议的理想安全边际至少是多少？",
                    "options": ["A. 10%", "B. 20%", "C. 33%", "D. 50%"],
                    "correct": 2,
                    "explanation": """格雷厄姆在书中建议，投资者应寻求至少33%的安全边际，理想情况下达到50%以上。

这个比例的依据是：
- 分析不可能完美，需要为错误留出空间
- 未来充满不确定性，需要为意外事件留出空间
- 50%的下跌需要100%的上涨才能回本

**现实印证**：2024年某科技股从高点下跌70%后，许多投资者以为"已经跌了很多"而抄底，但最终股价又腰斩。如果该股票有33%的安全边际，即使下跌50%，投资者仍有保护。"""
                },
                {
                    "id": "SC3",
                    "question": "根据格雷厄姆，判断一家公司是否为'廉价证券'时，最核心的指标是什么？",
                    "options": ["A. 股价是否跌了很多", "B. 市盈率是否低于市场平均", "C. 股价是否低于净净资产的67%", "D. 股价是否跌破发行价"],
                    "correct": 2,
                    "explanation": """格雷厄姆的"净净资产法"是最保守的估值方法：

**净净价值 = 现金 + 应收账款×0.75 + 存货×0.66 - 流动负债**
**安全买入价 = 净净价值 × 0.67**

这个标准极其严格，是格雷厄姆在1930年代股灾后总结的教训。

**现实印证**：2025年某可转债价格跌至面值的70%，经分析：
- 公司账上现金 50亿
- 应收账款 30亿（按0.75折扣后 = 22.5亿）
- 存货 20亿（按0.66折扣后 = 13.2亿）
- 流动负债 40亿
- 净净价值 = 50 + 22.5 + 13.2 - 40 = 45.7亿
- 安全买入价 = 45.7亿 × 0.67 = 30.6亿

如果可转债面值总额为40亿，当前价格28亿（70%）低于安全买入价，这符合格雷厄姆"廉价证券"的定义。"""
                },
                {
                    "id": "SC4",
                    "question": "格雷厄姆认为'盈利能力'的核心特征是什么？",
                    "options": ["A. 单期盈利越高越好", "B. 盈利增长率越高越好", "C. 盈利稳定性和持续性", "D. 盈利波动越大越有增长潜力"],
                    "correct": 2,
                    "explanation": """格雷厄姆在书中强调："稳定的盈利记录是优质企业的标志。我们更倾向于选择那些在过去10年中持续盈利、且盈利波动较小的公司。"

盈利能力 ≠ 高盈利，而是指：
- 持续创造盈利的能力
- 能够穿越经济周期
- 不依赖一次性收益或补贴

**现实印证**：
- 2023年某新能源车企因补贴变动从盈利转为巨额亏损，其过去的"盈利能力"实际上是虚假的，因为依赖外部政策而非自身经营
- 2025年某消费品牌在经济下行期仍保持稳定盈利，这才是真正的盈利能力"""
                }
            ],
            "true_false": [
                {
                    "id": "TF1",
                    "question": "格雷厄姆认为，内在价值是一个精确的数字。",
                    "correct": False,
                    "explanation": """格雷厄姆在书中明确指出："内在价值不是一个精确的数字，而是一个大致的范围。"

原因：
- 估值涉及未来预测，未来不可能100%准确
- 不同投资者对同一公司的判断可能有差异
- 只要价格在合理范围内，都可以接受

**现实印证**：2023年英伟达从4000亿市值涨到2万亿美元，短期内内在价值不可能变化这么剧烈。这说明市场价格经常偏离内在价值的合理范围，而内在价值本身是一个相对稳定的区间。"""
                },
                {
                    "id": "TF2",
                    "question": "根据格雷厄姆，市盈率高的股票一定是投机，市盈率低的股票一定是投资。",
                    "correct": False,
                    "explanation": """格雷厄姆从未说高市盈率就一定是投机，低市盈率就一定是投资。

判断投资/投机的标准是：
1. 是否经过详尽分析
2. 是否承诺本金安全
3. 是否能获得满意回报

高市盈率可能是合理的（如果盈利增长可持续），低市盈率可能是"价值陷阱"（如果企业基本面恶化）。

**现实印证**：
- 2024年某AI公司市盈率超过100倍，但因其技术护城河确实存在，长期持有者获得了丰厚回报
- 2025年某房地产公司市盈率只有5倍，但因资产负债表恶化、销售持续下滑，股价继续暴跌70%"""
                },
                {
                    "id": "TF3",
                    "question": "格雷厄姆认为分散化是降低风险的有效手段，但过度分散化会导致'平庸化'。",
                    "correct": True,
                    "explanation": """格雷厄姆在书中讨论了分散化的利弊：

**分散化的好处**：
- 降低单一公司风险
- 避免因分析错误导致的重大损失

**过度分散化的风险**：
- 无法深入研究每只股票
- 回归市场平均收益
- 失去集中投资的优势

格雷厄姆建议：
- 防御型投资者：持有10-30只股票
- 积极型投资者：持有5-15只经过深入研究的股票

**现实印证**：2023年散户大量买入AI相关ETF（分散化），虽然规避了单一股票的风险，但同时也错过了英伟达、AMD等龙头股的巨大涨幅（过度分散化的代价）。"""
                }
            ],
            "case_analysis": [
                {
                    "id": "CA1",
                    "question": "某公司市盈率高达80倍，但过去10年盈利不稳定。根据格雷厄姆，这是否构成'投资'？为什么？",
                    "reference": """根据格雷厄姆的定义，这**不构成'投资'**，而是**投机**。

理由分析：

1. 违反详尽分析原则
   - 高市盈率意味着价格远高于盈利
   - 没有分析清楚为何市场给予如此高的估值
   - 80倍市盈率暗示需要未来80年的盈利才能回本

2. 违反本金安全原则
   - 盈利不稳定意味着未来盈利无法保证
   - 高估值+不稳定盈利 = 高风险
   - 一旦盈利下降，股价会大幅下跌

3. 格雷厄姆书中观点
   - "我们更倾向于选择那些在过去10年中持续盈利、且盈利波动较小的公司"
   - "盈利的稳定性比暂时的高盈利更重要"

**2023-2026年现实案例印证**：

| 案例 | 类似特征 | 结果 |
|------|----------|------|
| 2023年某AI算力公司 | 市盈率超100倍，盈利波动大 | 竞争加剧后股价暴跌60%+ |
| 2024年某新能源公司 | 估值极高，盈利依赖补贴 | 补贴政策调整后亏损，股价腰斩 |"""
                },
                {
                    "id": "CA2",
                    "question": "2025年某可转债价格跌破面值70%，但公司账上现金覆盖全部债务。这是否符合'廉价证券'（bargain issue）特征？请用格雷厄姆的框架分析。",
                    "reference": """需要进一步分析，不能仅凭这两个条件判断。

**格雷厄姆的'廉价证券'框架**：

净净价值 = 现金 + 应收账款×0.75 + 存货×0.66 - 流动负债
安全买入价 = 净净价值 × 0.67

需要检查的因素：

1. 净净资产计算
   - 现金：是多少？是否受限？
   - 应收账款：质量如何？坏账率？
   - 存货：变现能力？是否过时？
   - 流动负债：到期时间？是否有表外负债？

2. 债务结构
   - 现金覆盖全部债务 = 是仅流动债务还是包括长期债务？
   - 利息负担是否可承受？
   - 未来是否有大额债务到期？

3. 盈利能力
   - 公司是否持续盈利？
   - 经营现金流是否为正？
   - 行业是否处于衰退期？

**现实案例对照**：

**案例A（2025年某制造公司）**：
- 可转债价格：70元（面值100元）
- 现金：50亿
- 应收账款：30亿（坏账率<3%）
- 存货：20亿（正常周转）
- 流动负债：40亿
- 净净价值 = 50 + 30×0.75 + 20×0.66 - 40 = 45.7亿
- 安全买入价 = 45.7 × 0.67 = 30.6亿
- 如果可转债面值40亿，当前价格28亿 < 30.6亿
- **结论：符合'廉价证券'特征**

**案例B（2025年某零售公司）**：
- 可转债价格：70元（面值100元）
- 现金：20亿
- 应收账款：5亿
- 存货：40亿（过季商品，可能需大幅打折）
- 流动负债：30亿
- 存货实际价值可能只有20亿（50%折扣）
- 净净价值 = 20 + 5×0.75 + 20×0.66 - 30 = 3.65亿
- **结论：不符合'廉价证券'特征，存货质量堪忧**"""
                },
                {
                    "id": "CA3",
                    "question": "格雷厄姆在书中反思了1927-1933年大崩盘的根本原因是'公众将投机行为误认为投资'。请分析2025-2026年AI股热潮中，是否存在类似现象？请举例说明。",
                    "reference": """是的，2025-2026年AI股热潮中存在类似现象。

**对比分析：1927-1933 vs 2025-2026**

| 维度 | 1927-1933 | 2025-2026 AI热潮 |
|------|-----------|-------------------|
| 技术叙事 | "新时代经济" - 汽车、电力改变一切 | "AI革命" - 人工智能改变一切 |
| "这次不同"论调 | 估值方法已过时，需要新标准 | AI公司不能用传统市盈率估值 |
| 市场情绪 | 不问价格买入 | 抢筹式买入，怕错过（FOMO） |
| 媒体角色 | 持续唱多，忽视风险 | 社交媒体、财经媒体疯狂炒作 |
| 散户参与 | 散户大规模入市 | 零佣金+社交媒体推动散户蜂拥 |
| 估值水平 | 市盈率100倍+ | 部分公司市销率50倍+，无市盈率 |
| "专家"背书 | "专家"持续看多 | 科技领袖持续唱多AI |

**具体案例：2025-2026 AI股热潮中的投机现象**

**案例1：某AI芯片公司**
- 现象：市盈率超过150倍，股价在一年内上涨300%
- 投资者行为：
  - 大量散户不看财务报表，只看新闻标题买入
  - 认为"AI是未来，价格不是问题"
  - 忽视竞争加剧、利润率下降的风险
- 是否符合格雷厄姆的"投资"定义？❌ 缺乏详尽分析，不承诺本金安全

**案例2：某AI应用软件公司**
- 现象：尚未盈利，但市值超过同行盈利公司
- 投资者逻辑："未来会盈利，当前亏损不重要"
- 格雷厄姆观点：没有盈利记录的公司，无法判断盈利能力
- 结论：投机行为

**案例3：散户买入AI ETF**
- 现象：大量散户买入包含数十家AI公司的ETF
- 看似"安全"的问题：
  - 投资者不了解持仓的任何一家公司
  - 没有进行任何财务分析
  - 只是跟随市场情绪
- 格雷厄姆观点：即使分散化，如果缺乏分析，仍然是投机
- 结论：投机行为，但有分散化保护

**哪些行为符合格雷厄姆的"投资"定义？**

**案例4：某传统公司转型AI**
- 分析要点：
  - 公司已有稳定盈利记录（10年）
  - 现金流强劲
  - AI转型有清晰战略和资源投入
  - 当前市盈率15倍（合理）
- 结论：这是投资行为

**案例5：等待AI泡沫破裂后买入**
- 投资者观察：
  - 2025年AI股估值过高
  - 等待价格回归合理区间
  - 计算内在价值后，以低于内在价值的价格买入
- 结论：这是投资行为

**核心结论**：

格雷厄姆的警告在今天依然适用：
- 技术革命本身不改变投资的基本原则
- "这次不同"历史上每次都被证明是错误的
- 投资的本质是：详尽分析 + 本金安全 + 满意回报
- 投机的本质是：缺乏分析或忽视本金安全

2025-2026年AI热潮中，大量行为符合1927-1933年的投机模式，而非投资模式。"""
                }
            ]
        }


# ==================== 页面函数 ====================

def show_top_navigation():
    """显示顶部导航和学习进度"""
    # 获取进度
    if "completed_principles" not in st.session_state:
        st.session_state.completed_principles = []
    if "completed_exercises" not in st.session_state:
        st.session_state.completed_exercises = []
    if "quiz_score" not in st.session_state:
        st.session_state.quiz_score = {"correct": 0, "total": 0}

    # 顶部导航使用pills（图标+文字）
    page_options = ["🏠 首页", "📚 核心原则", "📊 分析公式", "📖 术语词典", "✏️ 习题测试", "⚖️ 投资vs投机"]
    page_map = {
        "🏠 首页": "首页",
        "📚 核心原则": "核心原则",
        "📊 分析公式": "分析公式",
        "📖 术语词典": "术语词典",
        "✏️ 习题测试": "习题测试",
        "⚖️ 投资vs投机": "投资vs投机"
    }

    # 获取当前页面对应的选项
    current_page = st.session_state.get("current_page", "首页")
    default_option = next((k for k, v in page_map.items() if v == current_page), "🏠 首页")

    selected = st.pills(
        options=page_options,
        selection_mode="single",
        default=default_option,
        label="",
        label_visibility="collapsed"
    )

    # 转换到页面名称
    selected_page = page_map.get(selected, "首页")

    if selected_page != current_page:
        st.session_state.current_page = selected_page
        st.rerun()

    # 学习进度放在折叠区域
    with st.expander("📊 学习进度", expanded=False):
        principles = LearningData.get_principles()
        exercises = LearningData.get_exercises()

        # 计算进度
        principle_progress = len(st.session_state.completed_principles) / len(principles) * 100
        exercise_count = sum(len(v) for v in exercises.values())

        col1, col2 = st.columns(2)
        with col1:
            st.metric("核心原则", f"{len(st.session_state.completed_principles)}/{len(principles)}")
        with col2:
            st.metric("完成习题", f"{len(st.session_state.completed_exercises)}/{exercise_count}")

        if st.session_state.quiz_score["total"] > 0:
            accuracy = st.session_state.quiz_score["correct"] / st.session_state.quiz_score["total"] * 100
            st.metric("答题正确率", f"{accuracy:.1f}%")


def show_home():
    """显示首页"""
    st.markdown("""
    <div class="main-header">
        <h1>📚 总·格雷厄姆证券分析学习系统</h1>
        <p><strong>Benjamin Graham's Security Analysis Learning System</strong></p>
        <p>基于本杰明·格雷厄姆《证券分析》的交互式学习工具</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        ### 📚 核心原则
        - 安全边际
        - 内在价值
        - 盈利稳定性
        - 资产保障
        - 区分投资与投机
        """)

    with col2:
        st.markdown("""
        ### 📊 分析方法
        - 7大估值公式
        - 财务比率标准
        - 实战案例应用
        """)

    with col3:
        st.markdown("""
        ### ✏️ 习题测试
        - 单选题
        - 判断题
        - 案例分析题
        """)

    st.markdown("---")

    st.markdown("""
    ## 🎓 学习路径建议

    1. **核心原则** → 学习格雷厄姆的5大核心投资原则
    2. **投资vs投机** → 深入理解二者的区别，对比历史与当前市场
    3. **分析公式** → 掌握格雷厄姆的估值和分析方法
    4. **术语词典** → 熟悉专业术语
    5. **习题测试** → 检验学习成果
    """)

    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 2rem;">
        <p>本系统基于本杰明·格雷厄姆《证券分析》内容开发</p>
        <p>帮助投资者学习价值投资的核心原则和方法</p>
        <p>📖 每个原则都配有2023-2026年真实市场案例</p>
    </div>
    """, unsafe_allow_html=True)


def show_principles():
    """显示核心原则页面"""
    st.markdown("""
    <div class="main-header">
        <h1>📚 核心投资原则</h1>
        <p>格雷厄姆的5大核心投资原则</p>
    </div>
    """, unsafe_allow_html=True)

    principles = LearningData.get_principles()

    # 原则选择
    principle_keys = [f"{v['icon']} {v['name']}" for v in principles.values()]
    selected = st.selectbox("选择要学习的原则", principle_keys)

    selected_id = list(principles.keys())[principle_keys.index(selected)]
    principle = principles[selected_id]

    # 标记已学习
    if selected_id not in st.session_state.completed_principles:
        st.session_state.completed_principles.append(selected_id)

    st.markdown("---")

    # 原则内容
    st.markdown(f"### {principle['icon']} {principle['name']}")

    # 原文引述
    st.markdown("""
    <div class="quote-box">
        <strong>📖 原文关键引述</strong><br>
        {}
    </div>
    """.format(principle['quote']), unsafe_allow_html=True)

    # 白话解释
    st.markdown("### 💡 白话解释")
    st.write(principle['explanation'])

    # 案例分析
    if principle['cases']:
        st.markdown("### 📊 2023-2026年真实市场案例")

        for i, case in enumerate(principle['cases'], 1):
            st.markdown(f"""
            <div class="case-box">
                <strong>案例 {i} - {case['year']} {case['case']}</strong><br><br>
                <strong>事件:</strong> {case['detail']}<br><br>
                <strong>教训:</strong> {case['lesson']}
            </div>
            """, unsafe_allow_html=True)



def show_formulas():
    """显示分析公式页面"""
    st.markdown("""
    <div class="main-header">
        <h1>📊 格雷厄姆分析公式/方法</h1>
        <p>掌握格雷厄姆的估值和分析方法</p>
    </div>
    """, unsafe_allow_html=True)

    formulas = LearningData.get_formulas()

    # 公式选择
    formula_keys = [f"{v['icon']} {v['name']}" for v in formulas.values()]
    selected = st.selectbox("选择公式/方法", formula_keys)

    selected_id = list(formulas.keys())[formula_keys.index(selected)]
    formula = formulas[selected_id]

    st.markdown("---")

    # 公式内容
    st.markdown(f"### {formula['icon']} {formula['name']}")

    # 公式展示
    st.markdown(f"""
    <div class="formula-box">
        {formula['formula'].replace(chr(10), '<br>')}
    </div>
    """, unsafe_allow_html=True)

    # 说明
    if "notes" in formula:
        st.markdown("### 📝 说明")
        for note in formula["notes"]:
            st.markdown(f"• {note}")

    # 标准
    if "standards" in formula:
        st.markdown("### 🎯 格雷厄姆标准")
        for standard in formula["standards"]:
            st.markdown(f"• {standard}")


def show_terms():
    """显示术语词典页面"""
    st.markdown("""
    <div class="main-header">
        <h1>📖 投资术语词典</h1>
        <p>格雷厄姆投资术语详解</p>
    </div>
    """, unsafe_allow_html=True)

    terms = LearningData.get_terms()

    # 搜索功能
    search_term = st.text_input("🔍 搜索术语", placeholder="输入术语名称...")

    st.markdown("---")

    # 过滤显示
    filtered_terms = {k: v for k, v in terms.items()
                     if search_term.lower() in k.lower()}

    for term, info in filtered_terms.items():
        with st.expander(f"📌 {term}"):
            st.markdown(f"**定义**: {info['definition']}")
            st.markdown(f"**现代应用**: {info['application']}")


def show_speculation_comparison():
    """显示投资与投机对比页面"""
    st.markdown("""
    <div class="main-header">
        <h1>⚖️ 投资与投机深度对比</h1>
        <p>1927-1933 vs 2025-2026</p>
    </div>
    """, unsafe_allow_html=True)

    data = LearningData.get_speculation_comparison()

    # 历史反思
    st.markdown("---")
    st.markdown("### 📜 历史反思：1927-1933年市场")

    for point in data["historical"]["points"]:
        st.markdown(f"""
        <div class="principle-card">
            <strong>{point['title']}</strong><br>
            {point['content']}
        </div>
        """, unsafe_allow_html=True)

    # 当前对比
    st.markdown("---")
    st.markdown("### 🔄 当前对比：2025-2026年AI股热潮")

    comparison_data = []
    for comp in data["current"]["comparisons"]:
        comparison_data.append({
            "维度": comp["aspect"],
            "1927-1933": comp["historical"],
            "2025-2026": comp["current"]
        })

    st.table(comparison_data)

    # 深度分析
    st.markdown("---")
    st.markdown("### 💡 格雷厄姆的核心警告")

    st.markdown("""
    <div class="quote-box">
        <strong>技术革命本身不改变投资的基本原则</strong><br>
        <strong>"这次不同"历史上每次都被证明是错误的</strong><br><br>

        投资的本质是：
        • 详尽分析
        • 本金安全
        • 满意回报

        投机的本质是：
        • 缺乏分析
        • 忽视本金安全
        • 追逐短期价格波动
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 📋 2025-2026 AI热潮中的投机现象示例")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="case-box">
            <strong>🚨 投机行为</strong><br><br>
            <strong>AI芯片公司</strong>
            <ul>
                <li>市盈率 > 150倍</li>
                <li>股价一年涨300%</li>
                <li>散户不看财报买入</li>
                <li>结论：投机</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="case-box" style="border-left-color: #28a745;">
            <strong>✅ 投资行为</strong><br><br>
            <strong>传统公司转型AI</strong>
            <ul>
                <li>稳定盈利10年</li>
                <li>市盈率15倍（合理）</li>
                <li>有清晰转型战略</li>
                <li>结论：投资</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)


def show_exercises():
    """显示习题测试页面"""
    st.markdown("""
    <div class="main-header">
        <h1>✏️ 习题测试</h1>
        <p>检验你的学习成果</p>
    </div>
    """, unsafe_allow_html=True)

    exercises = LearningData.get_exercises()

    # 题型选择
    col1, col2, col3 = st.columns(3)

    with col1:
        single_choice_count = len(exercises["single_choice"])
        st.metric("单选题", f"{single_choice_count}道")

    with col2:
        true_false_count = len(exercises["true_false"])
        st.metric("判断题", f"{true_false_count}道")

    with col3:
        case_count = len(exercises["case_analysis"])
        st.metric("案例分析", f"{case_count}道")

    st.markdown("---")

    # 题型选择
    exercise_type = st.selectbox(
        "选择题型",
        ["单选题", "判断题", "案例分析题"]
    )

    if exercise_type == "单选题":
        show_single_choice(exercises["single_choice"])
    elif exercise_type == "判断题":
        show_true_false(exercises["true_false"])
    else:
        show_case_analysis(exercises["case_analysis"])


def show_single_choice(questions):
    """显示单选题"""
    # 随机选择题目
    question = st.selectbox("选择题目", [f"题目 {q['id']}: {q['question'][:40]}..." for q in questions])

    q_idx = [q['id'] for q in questions].index(question.split(": ")[0].replace("题目 ", ""))
    q = questions[q_idx]

    st.markdown("---")
    st.markdown(f"### {q['question']}")

    # 选项
    selected_option = st.radio("选择答案", q["options"])

    # 提交按钮
    if st.button("提交答案"):
        selected_idx = q["options"].index(selected_option)

        # 更新统计
        st.session_state.quiz_score["total"] += 1

        if selected_idx == q["correct"]:
            st.session_state.quiz_score["correct"] += 1
            st.success("✓ 回答正确！")
            if q['id'] not in st.session_state.completed_exercises:
                st.session_state.completed_exercises.append(q['id'])
        else:
            st.error(f"✗ 回答错误。正确答案是：{q['options'][q['correct']]}")

        st.markdown("---")
        st.markdown("### 📖 详细解析")
        st.markdown(q['explanation'])



def show_true_false(questions):
    """显示判断题"""
    # 随机选择题目
    question = st.selectbox("选择题目", [f"题目 {q['id']}: {q['question'][:40]}..." for q in questions])

    q_idx = [q['id'] for q in questions].index(question.split(": ")[0].replace("题目 ", ""))
    q = questions[q_idx]

    st.markdown("---")
    st.markdown(f"### {q['question']}")

    # 选项
    selected = st.radio("选择答案", ["✅ 正确", "❌ 错误"])

    # 提交按钮
    if st.button("提交答案"):
        user_answer = selected == "✅ 正确"

        # 更新统计
        st.session_state.quiz_score["total"] += 1

        if user_answer == q["correct"]:
            st.session_state.quiz_score["correct"] += 1
            st.success("✓ 回答正确！")
            if q['id'] not in st.session_state.completed_exercises:
                st.session_state.completed_exercises.append(q['id'])
        else:
            correct_text = "✅ 正确" if q["correct"] else "❌ 错误"
            st.error(f"✗ 回答错误。正确答案是：{correct_text}")

        st.markdown("---")
        st.markdown("### 📖 详细解析")
        st.markdown(q['explanation'])



def show_case_analysis(questions):
    """显示案例分析题"""
    # 随机选择题目
    question = st.selectbox("选择题目", [f"题目 {q['id']}: {q['question'][:40]}..." for q in questions])

    q_idx = [q['id'] for q in questions].index(question.split(": ")[0].replace("题目 ", ""))
    q = questions[q_idx]

    st.markdown("---")
    st.markdown(f"### {q['question']}")

    # 用户输入
    st.markdown("#### 请输入你的分析：")
    user_answer = st.text_area("你的答案", height=200, placeholder="请用格雷厄姆的框架进行分析...")

    # 提交按钮
    if st.button("查看参考答案"):
        st.markdown("---")
        st.markdown("### 📖 参考答案")
        st.markdown(q['reference'])

        if q['id'] not in st.session_state.completed_exercises:
            st.session_state.completed_exercises.append(q['id'])



# ==================== 主函数 ====================

def main():
    """主函数"""
    # 初始化session state
    if "current_page" not in st.session_state:
        st.session_state.current_page = "首页"
    if "completed_principles" not in st.session_state:
        st.session_state.completed_principles = []
    if "completed_exercises" not in st.session_state:
        st.session_state.completed_exercises = []
    if "quiz_score" not in st.session_state:
        st.session_state.quiz_score = {"correct": 0, "total": 0}

    # 显示顶部导航和学习进度
    show_top_navigation()

    # 页面路由
    if st.session_state.current_page == "首页":
        show_home()
    elif st.session_state.current_page == "核心原则":
        show_principles()
    elif st.session_state.current_page == "分析公式":
        show_formulas()
    elif st.session_state.current_page == "术语词典":
        show_terms()
    elif st.session_state.current_page == "习题测试":
        show_exercises()
    elif st.session_state.current_page == "投资vs投机":
        show_speculation_comparison()


def render_chapter():
    """渲染本章节的主页面（供 main.py 调用）"""
    main()

if __name__ == "__main__":
    main()
