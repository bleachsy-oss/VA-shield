import streamlit as st
import yfinance as yf
import pandas as pd
import altair as alt
from datetime import datetime, timedelta
import json
import os

# 页面配置
st.set_page_config(
    page_title="VA-Shield 投资管理系统",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 现代化金融暗色主题CSS
st.markdown("""
<style>
    /* 全局样式 */
    .main {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
        color: #f1f5f9;
    }
    
    /* 标题样式 */
    h1 {
        background: linear-gradient(90deg, #60a5fa, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 2.8rem;
        margin-bottom: 0.8rem;
        text-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    h2 {
        color: #f8fafc;
        border-bottom: 2px solid #475569;
        padding-bottom: 0.6rem;
        margin-top: 2.2rem;
        font-weight: 700;
    }
    
    h3 {
        color: #e2e8f0;
        font-weight: 600;
    }
    
    /* Metric卡片样式 */
    [data-testid="stMetricValue"] {
        font-size: 2.2rem;
        font-weight: 700;
        color: #ffffff;
        text-shadow: 0 1px 2px rgba(0,0,0,0.2);
    }
    
    [data-testid="stMetricLabel"] {
        font-size: 1rem;
        color: #cbd5e1;
        font-weight: 600;
    }
    
    [data-testid="stMetricDelta"] {
        font-weight: 700;
        font-size: 1rem;
    }
    
    /* 卡片容器 */
    .metric-card {
        background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid #64748b;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.4);
        transition: transform 0.2s, box-shadow 0.2s;
    }
    
    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.5);
        border-color: #94a3b8;
    }
    
    /* 按钮样式 */
    .stButton>button {
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
        color: white;
        border-radius: 10px;
        border: none;
        padding: 12px 28px;
        font-weight: 700;
        font-size: 1rem;
        transition: all 0.3s;
        box-shadow: 0 4px 6px -1px rgba(59, 130, 246, 0.3);
        letter-spacing: 0.5px;
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
        transform: translateY(-2px);
        box-shadow: 0 6px 12px -2px rgba(59, 130, 246, 0.5);
        border: 1px solid #60a5fa;
    }
    
    /* 输入框样式 */
    .stNumberInput>div>div>input {
        background-color: #1e293b;
        color: #ffffff;
        border: 1px solid #64748b;
        border-radius: 8px;
        font-weight: 500;
    }

    .stNumberInput>div>div>input:focus {
        border-color: #3b82f6;
        box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
    }
    
    .stSelectbox>div>div>div {
        background-color: #1e293b;
        color: #ffffff;
        border: 1px solid #64748b;
    }
    
    /* 表格样式 */
    .dataframe {
        background-color: #1e293b;
        border-radius: 8px;
        overflow: hidden;
        border: 1px solid #475569;
    }
    
    /* Streamlit原生表格增强 */
    [data-testid="stDataFrame"] {
        border: 1px solid #475569;
        border-radius: 8px;
    }

    /* 警告框 */
    .alert-box {
        background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);
        border-left: 5px solid #d97706;
        padding: 1.2rem;
        border-radius: 8px;
        margin: 1rem 0;
        color: #92400e;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        font-weight: 500;
    }
    
    /* 成功框 */
    .success-box {
        background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
        border-left: 5px solid #059669;
        padding: 1.2rem;
        border-radius: 8px;
        margin: 1rem 0;
        color: #065f46;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        font-weight: 500;
    }
    
    /* 信息框 */
    .info-box {
        background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 100%);
        border-left: 5px solid #2563eb;
        padding: 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
        color: #1e40af;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    /* 侧边栏样式 */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #020617 0%, #0f172a 100%);
        border-right: 1px solid #334155;
    }
    
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #f1f5f9;
    }
    
    [data-testid="stSidebar"] label {
        color: #e2e8f0;
    }
    
    /* 分隔线 */
    hr {
        border: none;
        height: 1px;
        background: linear-gradient(90deg, transparent, #64748b, transparent);
        margin: 2.5rem 0;
    }
    
    /* 响应式设计 */
    @media (max-width: 768px) {
        h1 {
            font-size: 2rem;
        }
        [data-testid="stMetricValue"] {
            font-size: 1.8rem;
        }
    }
    
    /* 标签页样式 */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: transparent;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: #1e293b;
        color: #94a3b8;
        border-radius: 8px 8px 0 0;
        padding: 0.8rem 1.5rem;
        border: 1px solid transparent;
        font-weight: 600;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #334155;
        color: #f8fafc;
        border-bottom: 2px solid #3b82f6;
    }
    
    /* 初始持仓页面样式优化 */
    .setup-section {
        background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
        padding: 1.8rem;
        border-radius: 12px;
        border: 2px solid #64748b;
        margin: 1.5rem 0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.2);
    }
    
    .setup-section h3, .setup-section h4 {
        color: #ffffff !important;
        font-weight: 700;
        letter-spacing: 0.5px;
    }
    
    .setup-section p, .setup-section label {
        color: #f1f5f9 !important;
        font-size: 1.05rem;
    }
    
    .setup-section strong {
        color: #60a5fa !important;
        font-size: 1.15rem;
        font-weight: 700;
    }
    
    /* 输入框标签文字 */
    .stNumberInput label, .stSelectbox label {
        color: #f1f5f9 !important;
        font-weight: 600;
        font-size: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# 数据文件路径
DATA_FILE = "portfolio_data.json"

# 初始化数据
def init_data():
    """初始化投资组合数据"""
    default_data = {
        "账户A_增长区": {
            "QLD": {"持仓": 0, "成本": 0, "目标价值": 600000},
            "IBIT": {"持仓": 0, "成本": 0, "目标价值": 600000}
        },
        "账户A_对冲压舱": {
            "BRK.B": {"持仓": 0, "成本": 0, "目标价值": 600000},
            "黄金": {"持仓": 0, "成本": 0},
            "日股": {"持仓": 0, "成本": 0},
            "沪深300ETF": {"持仓": 0, "成本": 0}
        },
        "账户B_现金流": {
            "QQQI": {"持仓": 0, "成本": 0, "目标价值": 320000},
            "现金": {"持仓": 320000, "成本": 320000}
        },
        "账户C_手痒": {
            "个股": {"持仓": 0, "成本": 0},
            "投资记录": []
        },
        "VA计划": {
            "总定投金额": 1200000,
            "定投月数": 18,
            "已定投月数": 0,
            "定投双周数": 39,
            "已定投双周数": 0,
            "last_execution_date": None,
            "last_execution_week": None,
            "QLD目标价值": 600000,
            "IBIT目标价值": 600000,
            "BRK.B目标价值": 600000,
            "QQQI目标价值": 320000,
            "执行记录": []
        },
        "价格历史": {},
        "资产历史": [],  # 记录总资产和各账户资产的历史变化
        "已初始化": False,
        "再平衡记录": [],
        "执行记录": []
    }
    return default_data

def load_data():
    """加载数据"""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                # 数据迁移: AVUV -> BRK.B
                if "账户A_对冲压舱" in data and "AVUV" in data["账户A_对冲压舱"]:
                    data["账户A_对冲压舱"]["BRK.B"] = data["账户A_对冲压舱"].pop("AVUV")
                if "再平衡记录" not in data:
                    data["再平衡记录"] = []
                if "执行记录" not in data:
                    data["执行记录"] = []
                if "VA计划" in data:
                    vp = data["VA计划"]
                    if "BRK.B目标价值" not in vp:
                        vp["BRK.B目标价值"] = 600000
                    if "QQQI目标价值" not in vp:
                        vp["QQQI目标价值"] = 320000
                    if "定投双周数" not in vp:
                        vp["定投双周数"] = max(1, int(vp.get("定投月数", 12) * 26 / 12))
                    if "已定投双周数" not in vp:
                        vp["已定投双周数"] = 0
                    if "last_execution_date" not in vp:
                        vp["last_execution_date"] = None
                    if "last_execution_week" not in vp:
                        vp["last_execution_week"] = None
                    if "迁移版本" not in vp:
                        vp["迁移版本"] = "biweekly_v1"
                        data["执行记录"] = []
                        data["资产历史"] = []
                        data["价格历史"] = {}
                if "账户A_对冲压舱" in data and "BRK.B" in data["账户A_对冲压舱"]:
                    if "目标价值" not in data["账户A_对冲压舱"]["BRK.B"]:
                        data["账户A_对冲压舱"]["BRK.B"]["目标价值"] = 600000
                if "账户B_现金流" in data and "QQQI" in data["账户B_现金流"]:
                    if "目标价值" not in data["账户B_现金流"]["QQQI"]:
                        data["账户B_现金流"]["QQQI"]["目标价值"] = 320000
                return data
        except:
            return init_data()
    return init_data()

def save_data(data):
    """保存数据"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# 获取股票价格
@st.cache_data(ttl=60)  # 缓存60秒
def get_price(ticker, market="US"):
    """获取股票价格"""
    try:
        if market == "CN":
            ticker_symbol = f"{ticker}.SS" if ticker.startswith("51") else f"{ticker}.SZ"
        elif ticker == "BRK.B":
            ticker_symbol = "BRK-B"
        else:
            ticker_symbol = ticker
        
        stock = yf.Ticker(ticker_symbol)
        
        # 尝试使用 history 获取数据 (最可靠的方法)
        info = stock.history(period="1d")
        if len(info) > 0:
            return float(info['Close'].iloc[-1])
            
        # 如果1d没有数据，尝试5d (应对节假日或非交易时间)
        info = stock.history(period="5d")
        if len(info) > 0:
            return float(info['Close'].iloc[-1])
            
        return None
    except Exception as e:
        return None

def get_all_prices():
    """获取所有股票价格"""
    prices = {}
    
    # 美股
    us_tickers = ["QLD", "IBIT", "QQQI", "BRK.B"]
    for ticker in us_tickers:
        price = get_price(ticker, "US")
        if price:
            prices[ticker] = price
    
    # A股
    cn_ticker = "510310"
    price = get_price(cn_ticker, "CN")
    if price:
        prices[cn_ticker] = price
    
    # 黄金（使用GLD作为代理）
    gold_price = get_price("GLD", "US")
    if gold_price:
        prices["黄金"] = gold_price
    
    # 日股（使用EWJ作为代理）
    japan_price = get_price("EWJ", "US")
    if japan_price:
        prices["日股"] = japan_price
    
    return prices

# VA计算器
def calculate_va_investment(current_value, target_value, biweekly_target_increase):
    """计算VA定投金额"""
    if current_value >= target_value:
        return 0
    
    needed_increase = target_value - current_value
    investment = min(needed_increase, biweekly_target_increase)
    return max(0, investment)
 
def is_thursday(dt=None):
    d = dt or datetime.now()
    return d.weekday() == 3
 
def week_key(dt=None):
    d = dt or datetime.now()
    iso = d.isocalendar()
    return f"{iso[0]}-{iso[1]}"
 
def is_biweekly_ok(last_date_str, now_dt=None):
    if not last_date_str:
        return True
    d_now = now_dt or datetime.now()
    try:
        d_last = datetime.strptime(last_date_str, "%Y-%m-%d %H:%M:%S")
    except:
        return True
    return (d_now.date() - d_last.date()).days >= 14
 
def per_cycle_target(monthly_target):
    return monthly_target * 12 / 26

def compute_target_adjustments(qld_val, ibit_val, brkb_val, ratio_qld, ratio_ibit, ratio_brkb, trade_type):
    total = qld_val + ibit_val + brkb_val
    target_qld = round(total * ratio_qld, 2)
    target_ibit = round(total * ratio_ibit, 2)
    target_brkb = round(total * ratio_brkb, 2)
    adj_qld = round(target_qld - qld_val, 2)
    adj_ibit = round(target_ibit - ibit_val, 2)
    adj_brkb = round(target_brkb - brkb_val, 2)
    if trade_type == "买入":
        adj_qld = max(adj_qld, 0.0)
        adj_ibit = max(adj_ibit, 0.0)
        adj_brkb = max(adj_brkb, 0.0)
    elif trade_type == "卖出":
        adj_qld = min(adj_qld, 0.0)
        adj_ibit = min(adj_ibit, 0.0)
        adj_brkb = min(adj_brkb, 0.0)
    return {
        "总金额": round(total, 2),
        "目标": {"QLD": target_qld, "IBIT": target_ibit, "BRK.B": target_brkb},
        "调整": {"QLD": adj_qld, "IBIT": adj_ibit, "BRK.B": adj_brkb}
    }

def check_price_alert(ticker, current_price, data):
    """检查价格异动预警"""
    if ticker not in ["IBIT", "QLD"]:
        return None
    
    if "价格历史" not in data or ticker not in data["价格历史"]:
        return None
    
    price_history = data["价格历史"][ticker]
    if len(price_history) < 2:
        return None
    
    last_price = price_history[-1]["price"]
    change_pct = ((current_price - last_price) / last_price) * 100
    
    if abs(change_pct) > 5:
        return {
            "ticker": ticker,
            "change_pct": change_pct,
            "old_price": last_price,
            "new_price": current_price
        }
    
    return None
 
def format_currency(amount, decimals=0):
    try:
        return f"¥{float(amount):,.{decimals}f}"
    except:
        return "¥0"
 
def compute_rebalance_amounts(qld_val, ibit_val, brkb_val):
    v_max = max(qld_val, ibit_val)
    v_min = min(qld_val, ibit_val)
    eq_amount = v_max - v_min
    invest_qld = eq_amount if qld_val < ibit_val else 0
    invest_ibit = eq_amount if ibit_val < qld_val else 0
    new_qld = qld_val + invest_qld
    new_ibit = ibit_val + invest_ibit
    combo = new_qld + new_ibit
    brkb_target = combo / 1.2 if combo > 0 else brkb_val
    invest_brkb = brkb_target - brkb_val if brkb_target > brkb_val else 0
    return {
        "QLD": invest_qld,
        "IBIT": invest_ibit,
        "BRK.B": invest_brkb,
        "combo_after": combo,
        "ratio_current": (qld_val + ibit_val) / brkb_val if brkb_val > 0 else float("inf")
    }

# 记录资产历史
def record_asset_history(data, prices):
    """记录当前资产状态到历史记录"""
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    current_date = datetime.now().strftime("%Y-%m-%d")
    
    # 计算各账户资产
    qld_value = data["账户A_增长区"]["QLD"]["持仓"] * prices.get("QLD", 0)
    ibit_value = data["账户A_增长区"]["IBIT"]["持仓"] * prices.get("IBIT", 0)
    account_a_growth = qld_value + ibit_value
    
    avuv_value = data["账户A_对冲压舱"].get("AVUV", {}).get("持仓", 0) * prices.get("AVUV", 0)
    brkb_value = data["账户A_对冲压舱"].get("BRK.B", {}).get("持仓", 0) * prices.get("BRK.B", 0)
    gold_value = data["账户A_对冲压舱"]["黄金"]["持仓"] * prices.get("黄金", 0)
    japan_value = data["账户A_对冲压舱"]["日股"]["持仓"] * prices.get("日股", 0)
    cn300_value = data["账户A_对冲压舱"]["沪深300ETF"]["持仓"] * prices.get("510310", 0)
    account_a_hedge = avuv_value + brkb_value + gold_value + japan_value + cn300_value
    
    qqqi_value = data["账户B_现金流"]["QQQI"]["持仓"] * prices.get("QQQI", 0)
    cash_value = data["账户B_现金流"]["现金"]["持仓"]
    account_b = qqqi_value + cash_value
    
    account_c = data["账户C_手痒"]["个股"]["持仓"]
    
    total_assets = account_a_growth + account_a_hedge + account_b + account_c
    
    # 计算各持仓的价值
    holdings_value = {}
    holdings_value["QLD"] = qld_value
    holdings_value["IBIT"] = ibit_value
    holdings_value["BRK.B"] = brkb_value
    if avuv_value > 0:
        holdings_value["AVUV"] = avuv_value
    holdings_value["黄金"] = gold_value
    holdings_value["日股"] = japan_value
    holdings_value["沪深300ETF"] = cn300_value
    holdings_value["QQQI"] = qqqi_value
    holdings_value["现金"] = cash_value
    holdings_value["账户C个股"] = account_c
    
    # 计算成本
    total_cost = (
        data["账户A_增长区"]["QLD"]["成本"] +
        data["账户A_增长区"]["IBIT"]["成本"] +
        data["账户A_对冲压舱"].get("BRK.B", {}).get("成本", 0) +
        data["账户A_对冲压舱"].get("AVUV", {}).get("成本", 0) +
        data["账户A_对冲压舱"]["黄金"]["成本"] +
        data["账户A_对冲压舱"]["日股"]["成本"] +
        data["账户A_对冲压舱"]["沪深300ETF"]["成本"] +
        data["账户B_现金流"]["QQQI"]["成本"] +
        data["账户B_现金流"]["现金"]["成本"] +
        data["账户C_手痒"]["个股"]["成本"]
    )
    
    # 记录到历史
    if "资产历史" not in data:
        data["资产历史"] = []
    
    # 清理历史数据：每天只保留最后一条记录
    if data["资产历史"]:
        cleaned_history = {}
        for entry in data["资产历史"]:
            # 提取日期 YYYY-MM-DD
            date_key = entry["日期"].split(" ")[0]
            cleaned_history[date_key] = entry
        
        # 转换回列表并按时间排序
        data["资产历史"] = sorted(list(cleaned_history.values()), key=lambda x: x["日期"])
    
    history_entry = {
        "日期": current_time,
        "总资产": total_assets,
        "总成本": total_cost,
        "总盈利": total_assets - total_cost,
        "账户A_增长区": account_a_growth,
        "账户A_对冲压舱": account_a_hedge,
        "账户B_现金流": account_b,
        "账户C_手痒": account_c,
        "持仓": holdings_value
    }
    
    # 检查最后一条记录是否是今天的
    if data["资产历史"] and data["资产历史"][-1]["日期"].startswith(current_date):
        # 如果是今天的记录，则更新它
        data["资产历史"][-1] = history_entry
    else:
        # 如果不是今天的记录，则追加新记录
        data["资产历史"].append(history_entry)
    
    # 只保留最近100条记录
    if len(data["资产历史"]) > 100:
        data["资产历史"] = data["资产历史"][-100:]
    
    return history_entry

# 绘制资产变化图表
def plot_asset_charts(data):
    """绘制资产变化图表"""
    if "资产历史" not in data or len(data["资产历史"]) < 2:
        st.info("📊 资产历史数据不足，请先使用一段时间后再查看图表。")
        return
    
    history = data["资产历史"]
    
    # 准备数据 - 使用英文列名避免编码问题
    df = pd.DataFrame(history)
    df['date'] = pd.to_datetime(df['日期']).dt.date
    df['total_assets'] = df['总资产']
    df['total_cost'] = df['总成本']
    df['account_a_growth'] = df['账户A_增长区']
    df['account_a_hedge'] = df['账户A_对冲压舱']
    df['account_b'] = df['账户B_现金流']
    df['account_c'] = df['账户C_手痒']
    
    # 归并为每日一条
    df = df.groupby('date').last().reset_index()
    df['date'] = pd.to_datetime(df['date'])
    
    # 准备交易点标记数据
    markers_list = []
    
    if "执行记录" in data:
        for record in data["执行记录"]:
            try:
                date_obj = pd.to_datetime(record.get("执行时间") or record.get("日期"))
                date_str = date_obj.strftime('%Y-%m-%d')
                
                # 查找历史数据中对应的日期
                mask = df['date'].dt.strftime('%Y-%m-%d') == date_str
                if mask.any() and record.get('执行结果状态') == '成功':
                    # 获取当天的总资产值作为Y轴坐标
                    y_value = df.loc[mask, 'total_assets'].iloc[-1]
                    match_date = df.loc[mask, 'date'].iloc[-1]
                    
                    markers_list.append({
                        'date': match_date,
                        'amount': y_value,
                        'type': record.get('交易类型', '买入'),
                        'detail': record.get('操作详情', '')
                    })
            except Exception as e:
                continue
    
    markers_chart = None
    if markers_list:
        markers_df = pd.DataFrame(markers_list)
        markers_chart = alt.Chart(markers_df).mark_point(
            filled=True,
            size=100,
            stroke='white',
            strokeWidth=2,
            opacity=1
        ).encode(
            x='date:T',
            y='amount:Q',
            color=alt.Color('type:N', 
                           scale=alt.Scale(domain=['买入', '卖出'], range=['#ef4444', '#10b981']),
                           legend=alt.Legend(title='交易类型')),
            tooltip=[
                alt.Tooltip('date:T', title='日期', format='%Y-%m-%d'),
                alt.Tooltip('type:N', title='类型'),
                alt.Tooltip('detail:N', title='详情')
            ]
        )
    
    # 图表1: 总资产和总成本趋势
    st.subheader("📈 总资产趋势")
    
    chart1_data = pd.melt(
        df[['date', 'total_assets', 'total_cost']],
        id_vars=['date'],
        value_vars=['total_assets', 'total_cost'],
        var_name='type',
        value_name='amount'
    )
    
    # 添加中文标签列用于显示
    chart1_data['type_label'] = chart1_data['type'].map({
        'total_assets': '总资产',
        'total_cost': '总成本'
    })
    
    base_chart1 = alt.Chart(chart1_data).mark_line(point=True, strokeWidth=3).encode(
        x=alt.X('date:T', title='日期', axis=alt.Axis(format='%Y-%m-%d')),
        y=alt.Y('amount:Q', title='金额 (¥)', axis=alt.Axis(format=',.0f')),
        color=alt.Color('type_label:N', 
                       scale=alt.Scale(domain=['总资产', '总成本'], range=['#3b82f6', '#10b981']),
                       legend=alt.Legend(title='类型')),
        tooltip=[
            alt.Tooltip('date:T', title='日期', format='%Y-%m-%d'),
            alt.Tooltip('type_label:N', title='类型'),
            alt.Tooltip('amount:Q', title='金额', format=',.0f')
        ]
    ).properties(
        width=700,
        height=300
    )
    
    # 组合图表1
    if markers_chart:
        chart1 = (base_chart1 + markers_chart).resolve_scale(color='independent')
    else:
        chart1 = base_chart1
        
    chart1 = chart1.configure(
        background='#1e293b',
        padding=20
    ).configure_axis(
        labelColor='#e2e8f0',
        titleColor='#f1f5f9',
        gridColor='#475569'
    ).configure_legend(
        labelColor='#e2e8f0',
        titleColor='#f1f5f9'
    )
    
    st.altair_chart(chart1, width="stretch")
    
    # 图表2: 各账户资产分布（堆叠面积图）
    st.subheader("📊 各账户资产分布")
    
    chart2_data = pd.melt(
        df[['date', 'account_a_growth', 'account_a_hedge', 'account_b', 'account_c']],
        id_vars=['date'],
        value_vars=['account_a_growth', 'account_a_hedge', 'account_b', 'account_c'],
        var_name='account',
        value_name='amount'
    )
    
    # 添加中文标签
    chart2_data['account_label'] = chart2_data['account'].map({
        'account_a_growth': '账户A-增长区',
        'account_a_hedge': '账户A-对冲压舱',
        'account_b': '账户B-现金流',
        'account_c': '账户C-手痒'
    })
    
    base_chart2 = alt.Chart(chart2_data).mark_area(opacity=0.7).encode(
        x=alt.X('date:T', title='日期', axis=alt.Axis(format='%Y-%m-%d')),
        y=alt.Y('amount:Q', title='金额 (¥)', stack='zero', axis=alt.Axis(format=',.0f')),
        color=alt.Color('account_label:N', 
                       scale=alt.Scale(
                           domain=['账户A-增长区', '账户A-对冲压舱', '账户B-现金流', '账户C-手痒'],
                           range=['#3b82f6', '#8b5cf6', '#10b981', '#f59e0b']
                       ),
                       legend=alt.Legend(title='账户')),
        tooltip=[
            alt.Tooltip('date:T', title='日期', format='%Y-%m-%d'),
            alt.Tooltip('account_label:N', title='账户'),
            alt.Tooltip('amount:Q', title='金额', format=',.0f')
        ]
    ).properties(
        width=700,
        height=300
    )
    
    # 组合图表2
    if markers_chart:
        chart2 = (base_chart2 + markers_chart).resolve_scale(color='independent')
    else:
        chart2 = base_chart2
        
    chart2 = chart2.configure(
        background='#1e293b',
        padding=20
    ).configure_axis(
        labelColor='#e2e8f0',
        titleColor='#f1f5f9',
        gridColor='#475569'
    ).configure_legend(
        labelColor='#e2e8f0',
        titleColor='#f1f5f9'
    )
    
    st.altair_chart(chart2, width="stretch")
    
    # 图表3: 各持仓盈利情况（最新数据）
    st.subheader("💰 各持仓盈利情况")
    
    latest = history[-1]
    holdings = latest["持仓"]
    
    # 持仓名称映射
    holding_name_map = {
        "QLD": "QLD",
        "IBIT": "IBIT",
        "AVUV": "AVUV",
        "BRK.B": "BRK.B",
        "黄金": "黄金",
        "日股": "日股",
        "沪深300ETF": "沪深300ETF",
        "QQQI": "QQQI",
        "现金": "现金",
        "账户C个股": "账户C-个股"
    }
    
    holdings_list = []
    for name, value in holdings.items():
        # 计算成本
        if name == "QLD":
            cost = data["账户A_增长区"]["QLD"]["成本"]
        elif name == "IBIT":
            cost = data["账户A_增长区"]["IBIT"]["成本"]
        elif name == "BRK.B":
            cost = data["账户A_对冲压舱"]["BRK.B"]["成本"]
        elif name == "AVUV":
            cost = data["账户A_对冲压舱"].get("AVUV", {}).get("成本", 0)
        elif name == "黄金":
            cost = data["账户A_对冲压舱"]["黄金"]["成本"]
        elif name == "日股":
            cost = data["账户A_对冲压舱"]["日股"]["成本"]
        elif name == "沪深300ETF":
            cost = data["账户A_对冲压舱"]["沪深300ETF"]["成本"]
        elif name == "QQQI":
            cost = data["账户B_现金流"]["QQQI"]["成本"]
        elif name == "现金":
            cost = data["账户B_现金流"]["现金"]["成本"]
        elif name == "账户C个股":
            cost = data["账户C_手痒"]["个股"]["成本"]
        else:
            cost = 0
        
        profit = value - cost
        display_name = holding_name_map.get(name, name)
        holdings_list.append({
            "holding": display_name,
            "value": value,
            "cost": cost,
            "profit": profit
        })
    
    holdings_df = pd.DataFrame(holdings_list)
    holdings_df = holdings_df[holdings_df['value'] > 0]  # 只显示有持仓的
    
    if len(holdings_df) > 0:
        chart3 = alt.Chart(holdings_df).mark_bar().encode(
            x=alt.X('holding:N', title='持仓', sort='-y', axis=alt.Axis(labelAngle=-45)),
            y=alt.Y('profit:Q', title='盈利 (¥)', axis=alt.Axis(format=',.0f')),
            color=alt.Color('profit:Q', 
                           scale=alt.Scale(
                               domain=[holdings_df['profit'].min(), 0, holdings_df['profit'].max()],
                               range=['#ef4444', '#94a3b8', '#10b981']
                           ),
                           legend=None),
            tooltip=[
                alt.Tooltip('holding:N', title='持仓'),
                alt.Tooltip('value:Q', title='当前价值', format=',.0f'),
                alt.Tooltip('cost:Q', title='成本', format=',.0f'),
                alt.Tooltip('profit:Q', title='盈利', format=',.0f')
            ]
        ).properties(
            width=700,
            height=400
        ).configure(
            background='#1e293b',
            padding=20
        ).configure_axis(
            labelColor='#e2e8f0',
            titleColor='#f1f5f9',
            gridColor='#475569'
        )
        
        st.altair_chart(chart3, width="stretch")
    else:
        st.info("暂无持仓数据")

# 初始持仓设置页面
def show_initial_setup(data):
    """显示初始持仓设置界面"""
    st.markdown('<div class="setup-section">', unsafe_allow_html=True)
    st.markdown("### 🎯 初始持仓设置")
    st.markdown("请填写您的初始持仓信息，这将作为VA定投计划的起始点。")
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("---")
    
    # 账户A - 增长区
    st.markdown('<div class="setup-section">', unsafe_allow_html=True)
    st.markdown("#### 📈 账户A - 增长区（VA定投目标）")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**QLD**")
        qld_shares = st.number_input("持仓数量（股）", key="qld_shares", value=float(data["账户A_增长区"]["QLD"]["持仓"]), step=0.01, format="%.2f")
        qld_cost = st.number_input("总成本（¥）", key="qld_cost", value=float(data["账户A_增长区"]["QLD"]["成本"]), step=1000.0, format="%.0f")
    
    with col2:
        st.markdown("**IBIT**")
        ibit_shares = st.number_input("持仓数量（股）", key="ibit_shares", value=float(data["账户A_增长区"]["IBIT"]["持仓"]), step=0.01, format="%.2f")
        ibit_cost = st.number_input("总成本（¥）", key="ibit_cost", value=float(data["账户A_增长区"]["IBIT"]["成本"]), step=1000.0, format="%.0f")
    
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("---")
    
    # 账户A - 对冲压舱
    st.markdown('<div class="setup-section">', unsafe_allow_html=True)
    st.markdown("#### 🛡️ 账户A - 对冲压舱")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("**BRK.B**")
        brkb_shares = st.number_input("持仓数量", key="brkb_shares", value=float(data["账户A_对冲压舱"]["BRK.B"]["持仓"]), step=0.01, format="%.2f")
        brkb_cost = st.number_input("总成本（¥）", key="brkb_cost", value=float(data["账户A_对冲压舱"]["BRK.B"]["成本"]), step=1000.0, format="%.0f")
    
    with col2:
        st.markdown("**黄金**")
        gold_shares = st.number_input("持仓数量", key="gold_shares", value=float(data["账户A_对冲压舱"]["黄金"]["持仓"]), step=0.01, format="%.2f")
        gold_cost = st.number_input("总成本（¥）", key="gold_cost", value=float(data["账户A_对冲压舱"]["黄金"]["成本"]), step=1000.0, format="%.0f")
    
    with col3:
        st.markdown("**日股**")
        japan_shares = st.number_input("持仓数量", key="japan_shares", value=float(data["账户A_对冲压舱"]["日股"]["持仓"]), step=0.01, format="%.2f")
        japan_cost = st.number_input("总成本（¥）", key="japan_cost", value=float(data["账户A_对冲压舱"]["日股"]["成本"]), step=1000.0, format="%.0f")
    
    with col4:
        st.markdown("**沪深300ETF**")
        cn300_shares = st.number_input("持仓数量", key="cn300_shares", value=float(data["账户A_对冲压舱"]["沪深300ETF"]["持仓"]), step=0.01, format="%.2f")
        cn300_cost = st.number_input("总成本（¥）", key="cn300_cost", value=float(data["账户A_对冲压舱"]["沪深300ETF"]["成本"]), step=1000.0, format="%.0f")
    
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("---")
    
    # 账户B - 现金流
    st.markdown('<div class="setup-section">', unsafe_allow_html=True)
    st.markdown("#### 💰 账户B - 现金流与安全垫")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**QQQI**")
        qqqi_shares = st.number_input("持仓数量", key="qqqi_shares", value=float(data["账户B_现金流"]["QQQI"]["持仓"]), step=0.01, format="%.2f")
        qqqi_cost = st.number_input("总成本（¥）", key="qqqi_cost", value=float(data["账户B_现金流"]["QQQI"]["成本"]), step=1000.0, format="%.0f")
    
    with col2:
        st.markdown("**现金**")
        cash_amount = st.number_input("现金金额（¥）", key="cash_amount", value=float(data["账户B_现金流"]["现金"]["持仓"]), step=10000.0, format="%.0f")
    
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("---")
    
    # 账户C - 手痒
    st.markdown('<div class="setup-section">', unsafe_allow_html=True)
    st.markdown("#### 🎲 账户C - 手痒账户")
    stock_value = st.number_input("个股总价值（¥）", key="stock_value", value=float(data["账户C_手痒"]["个股"]["持仓"]), step=10000.0, format="%.0f")
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # 保存按钮
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("💾 保存初始持仓", type="primary", width="stretch"):
            # 更新数据
            data["账户A_增长区"]["QLD"]["持仓"] = qld_shares
            data["账户A_增长区"]["QLD"]["成本"] = qld_cost
            data["账户A_增长区"]["IBIT"]["持仓"] = ibit_shares
            data["账户A_增长区"]["IBIT"]["成本"] = ibit_cost
            
            data["账户A_对冲压舱"]["BRK.B"]["持仓"] = brkb_shares
            data["账户A_对冲压舱"]["BRK.B"]["成本"] = brkb_cost
            data["账户A_对冲压舱"]["黄金"]["持仓"] = gold_shares
            data["账户A_对冲压舱"]["黄金"]["成本"] = gold_cost
            data["账户A_对冲压舱"]["日股"]["持仓"] = japan_shares
            data["账户A_对冲压舱"]["日股"]["成本"] = japan_cost
            data["账户A_对冲压舱"]["沪深300ETF"]["持仓"] = cn300_shares
            data["账户A_对冲压舱"]["沪深300ETF"]["成本"] = cn300_cost
            
            data["账户B_现金流"]["QQQI"]["持仓"] = qqqi_shares
            data["账户B_现金流"]["QQQI"]["成本"] = qqqi_cost
            data["账户B_现金流"]["现金"]["持仓"] = cash_amount
            data["账户B_现金流"]["现金"]["成本"] = cash_amount
            
            data["账户C_手痒"]["个股"]["持仓"] = stock_value
            data["账户C_手痒"]["个股"]["成本"] = stock_value
            
            # 初始化账户C的投资记录
            if "投资记录" not in data["账户C_手痒"]:
                data["账户C_手痒"]["投资记录"] = []
            # 如果有初始持仓，记录第一条
            if stock_value > 0:
                initial_record = {
                    "日期": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "持仓价值": stock_value,
                    "成本": stock_value,
                    "盈利": 0,
                    "盈利变化": 0,
                    "盈利变化率": "0%"
                }
                data["账户C_手痒"]["投资记录"].append(initial_record)
            
            data["已初始化"] = True
            save_data(data)
            
            st.markdown('<div class="success-box">', unsafe_allow_html=True)
            st.success("✅ 初始持仓已保存！")
            st.markdown('</div>', unsafe_allow_html=True)
            st.rerun()

# 主程序
def main():
    # 标题区域
    col1, col2 = st.columns([3, 1])
    with col1:
        st.title("📊 VA-Shield 投资管理系统")
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        st.caption(f"更新时间: {current_time}")
    
    st.markdown("---")
    
    # 加载数据
    data = load_data()
    
    # 检查是否需要初始化
    if not data.get("已初始化", False):
        st.info("👋 欢迎使用 VA-Shield！请先设置您的初始持仓。")
        show_initial_setup(data)
        return
    
    # 获取价格
    with st.spinner("正在获取最新价格..."):
        prices = get_all_prices()
    
    if not prices:
        st.error("⚠️ 无法获取价格数据，请检查网络连接。持仓信息仍可正常查看。")
        prices = {}
    
    # 更新价格历史
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    if "价格历史" not in data:
        data["价格历史"] = {}
    
    alerts = []
    for ticker in ["IBIT", "QLD"]:
        if ticker in prices:
            if ticker not in data["价格历史"]:
                data["价格历史"][ticker] = []
            
            alert = check_price_alert(ticker, prices[ticker], data)
            if alert:
                alerts.append(alert)
            
            data["价格历史"][ticker].append({
                "time": current_time,
                "price": prices[ticker]
            })
            if len(data["价格历史"][ticker]) > 30:
                data["价格历史"][ticker] = data["价格历史"][ticker][-30:]
    
    # 显示异动预警
    if alerts:
        st.markdown('<div class="alert-box">', unsafe_allow_html=True)
        st.warning("⚠️ **价格异动预警**")
        for alert in alerts:
            direction = "📈 大幅上涨" if alert["change_pct"] > 0 else "📉 大幅下跌"
            st.markdown(f"""
            **{alert['ticker']}** {direction}
            - 变化幅度: {alert['change_pct']:.2f}%
            - 上次价格: ${alert['old_price']:.2f}
            - 当前价格: ${alert['new_price']:.2f}
            """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # 资产概览
    st.header("💰 资产概览")
    
    # 计算各项资产
    # 账户A-增长区
    qld_value = data["账户A_增长区"]["QLD"]["持仓"] * prices.get("QLD", 0)
    ibit_value = data["账户A_增长区"]["IBIT"]["持仓"] * prices.get("IBIT", 0)
    account_a_growth = qld_value + ibit_value
    
    # 账户A-对冲压舱
    brkb_value = data["账户A_对冲压舱"].get("BRK.B", {}).get("持仓", 0) * prices.get("BRK.B", 0)
    avuv_value = data["账户A_对冲压舱"].get("AVUV", {}).get("持仓", 0) * prices.get("AVUV", 0)
    gold_value = data["账户A_对冲压舱"]["黄金"]["持仓"] * prices.get("黄金", 0)
    japan_value = data["账户A_对冲压舱"]["日股"]["持仓"] * prices.get("日股", 0)
    cn300_value = data["账户A_对冲压舱"]["沪深300ETF"]["持仓"] * prices.get("510310", 0)
    account_a_hedge = brkb_value + avuv_value + gold_value + japan_value + cn300_value
    
    # 账户B-现金流
    qqqi_value = data["账户B_现金流"]["QQQI"]["持仓"] * prices.get("QQQI", 0)
    cash_value = data["账户B_现金流"]["现金"]["持仓"]
    account_b = qqqi_value + cash_value
    
    # 账户C-手痒
    account_c = data["账户C_手痒"]["个股"]["持仓"]
    
    # 总资产
    total_assets = account_a_growth + account_a_hedge + account_b + account_c
    
    # 计算变动
    delta_value = total_assets - 4820000
    delta_percent = (delta_value / 4820000 * 100) if 4820000 > 0 else 0
    delta_color = "#10b981" if delta_value >= 0 else "#ef4444"
    delta_icon = "↑" if delta_value >= 0 else "↓"
    
    # 自定义CSS样式
    st.markdown("""
        <style>
        .metrics-container {
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 16px;
            margin-bottom: 20px;
        }
        
        .metric-card-custom {
            background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
            padding: 16px;
            border-radius: 12px;
            border: 1px solid #475569;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            transition: transform 0.2s;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }
        
        .metric-card-custom:hover {
            transform: translateY(-2px);
            border-color: #60a5fa;
        }
        
        .metric-label {
            color: #94a3b8;
            font-size: 0.9rem;
            font-weight: 600;
            margin-bottom: 8px;
        }
        
        .metric-value {
            color: #f8fafc;
            font-size: 1.5rem;
            font-weight: 700;
            margin-bottom: 4px;
        }
        
        .metric-delta {
            font-size: 0.85rem;
            font-weight: 500;
            display: flex;
            align-items: center;
            gap: 4px;
        }
        
        /* 响应式布局：小屏幕 3+2 排列 */
        @media (max-width: 1200px) {
            .metrics-container {
                grid-template-columns: repeat(3, 1fr);
            }
        }
        
        @media (max-width: 768px) {
            .metrics-container {
                grid-template-columns: repeat(2, 1fr);
            }
        }
        
        @media (max-width: 480px) {
            .metrics-container {
                grid-template-columns: 1fr;
            }
        }
        </style>
    """, unsafe_allow_html=True)
    
    # 构建HTML
    safe_total = total_assets if total_assets > 0 else 1
    
    metrics_html = f"""
<div class="metrics-container">
<!-- 总资产 -->
<div class="metric-card-custom" style="background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%); border-color: #3b82f6;">
<div class="metric-label">总资产</div>
<div class="metric-value">¥{total_assets:,.0f}</div>
<div class="metric-delta" style="color: {delta_color}">
{delta_icon} ¥{abs(delta_value):,.0f} ({delta_percent:.1f}%)
</div>
</div>

<!-- 账户A-增长区 -->
<div class="metric-card-custom">
<div class="metric-label">账户A-增长区</div>
<div class="metric-value">¥{account_a_growth:,.0f}</div>
<div class="metric-delta" style="color: #94a3b8">
占比 {(account_a_growth/safe_total*100):.1f}%
</div>
</div>

<!-- 账户A-对冲压舱 -->
<div class="metric-card-custom">
<div class="metric-label">账户A-对冲压舱</div>
<div class="metric-value">¥{account_a_hedge:,.0f}</div>
<div class="metric-delta" style="color: #94a3b8">
占比 {(account_a_hedge/safe_total*100):.1f}%
</div>
</div>

<!-- 账户B-现金流 -->
<div class="metric-card-custom">
<div class="metric-label">账户B-现金流</div>
<div class="metric-value">¥{account_b:,.0f}</div>
<div class="metric-delta" style="color: #94a3b8">
占比 {(account_b/safe_total*100):.1f}%
</div>
</div>

<!-- 账户C-手痒 -->
<div class="metric-card-custom">
<div class="metric-label">账户C-手痒</div>
<div class="metric-value">¥{account_c:,.0f}</div>
<div class="metric-delta" style="color: #94a3b8">
占比 {(account_c/safe_total*100):.1f}%
</div>
</div>
</div>
"""
    
    st.html(metrics_html)
    
    # 记录资产历史
    record_asset_history(data, prices)
    save_data(data)  # 保存历史记录
    
    st.markdown("---")
    
    # 资产变化图表
    st.header("📊 资产变化分析")
    plot_asset_charts(data)
    
    st.markdown("---")
    
    # VA计算器
    st.header("🧮 VA定投计算器")
    
    va_plan = data["VA计划"]
    monthly_target = va_plan["总定投金额"] / va_plan["定投月数"]
    biweekly_target = per_cycle_target(monthly_target)
    biweekly_target_per_ticker = biweekly_target / 4
    
    st.subheader("⚙️ VA计划设置")
    s1, s2 = st.columns(2)
    with s1:
        new_qld_target = st.number_input("QLD目标价值（¥）", value=float(va_plan.get("QLD目标价值", 600000)), step=10000.0, format="%.0f")
        new_ibit_target = st.number_input("IBIT目标价值（¥）", value=float(va_plan.get("IBIT目标价值", 600000)), step=10000.0, format="%.0f")
    with s2:
        new_brkb_target = st.number_input("BRK.B目标价值（¥）", value=float(va_plan.get("BRK.B目标价值", 600000)), step=10000.0, format="%.0f")
        new_qqqi_target = st.number_input("QQQI目标价值（¥）", value=float(va_plan.get("QQQI目标价值", 320000)), step=10000.0, format="%.0f")
    sv_col1, sv_col2, sv_col3 = st.columns([1,2,1])
    with sv_col2:
        if st.button("保存 VA 目标价值设置", type="primary", width="stretch"):
            va_plan["QLD目标价值"] = new_qld_target
            va_plan["IBIT目标价值"] = new_ibit_target
            va_plan["BRK.B目标价值"] = new_brkb_target
            va_plan["QQQI目标价值"] = new_qqqi_target
            data["账户A_增长区"]["QLD"]["目标价值"] = new_qld_target
            data["账户A_增长区"]["IBIT"]["目标价值"] = new_ibit_target
            data["账户A_对冲压舱"]["BRK.B"]["目标价值"] = new_brkb_target
            data["账户B_现金流"]["QQQI"]["目标价值"] = new_qqqi_target
            save_data(data)
            st.success("✅ 已保存 VA 目标价值设置")
            st.rerun()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 QLD")
        qld_current_value = data["账户A_增长区"]["QLD"]["持仓"] * prices.get("QLD", 0)
        qld_target_value = va_plan["QLD目标价值"]
        qld_investment = calculate_va_investment(
            qld_current_value,
            qld_target_value,
            biweekly_target_per_ticker
        )
        
        col1a, col1b = st.columns(2)
        with col1a:
            st.metric("当前价值", f"¥{qld_current_value:,.0f}")
        with col1b:
            st.metric("目标价值", f"¥{qld_target_value:,.0f}")
        
        st.markdown('<div class="info-box">', unsafe_allow_html=True)
        st.metric("💰 本周应买入", f"¥{qld_investment:,.0f}")
        if prices.get("QLD"):
            qld_shares = qld_investment / prices["QLD"]
            st.caption(f"约 {qld_shares:.2f} 股 @ ${prices['QLD']:.2f}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.subheader("📊 IBIT")
        ibit_current_value = data["账户A_增长区"]["IBIT"]["持仓"] * prices.get("IBIT", 0)
        ibit_target_value = va_plan["IBIT目标价值"]
        ibit_investment = calculate_va_investment(
            ibit_current_value,
            ibit_target_value,
            biweekly_target_per_ticker
        )
        
        col2a, col2b = st.columns(2)
        with col2a:
            st.metric("当前价值", f"¥{ibit_current_value:,.0f}")
        with col2b:
            st.metric("目标价值", f"¥{ibit_target_value:,.0f}")
        
        st.markdown('<div class="info-box">', unsafe_allow_html=True)
        st.metric("💰 本周应买入", f"¥{ibit_investment:,.0f}")
        if prices.get("IBIT"):
            ibit_shares = ibit_investment / prices["IBIT"]
            st.caption(f"约 {ibit_shares:.2f} 股 @ ${prices['IBIT']:.2f}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    col3, col4 = st.columns(2)
    with col3:
        st.subheader("📊 BRK.B")
        brkb_current_value = data["账户A_对冲压舱"]["BRK.B"]["持仓"] * prices.get("BRK.B", 0)
        brkb_target_value = va_plan.get("BRK.B目标价值", 600000)
        brkb_investment = calculate_va_investment(
            brkb_current_value,
            brkb_target_value,
            biweekly_target_per_ticker
        )
        col3a, col3b = st.columns(2)
        with col3a:
            st.metric("当前价值", f"¥{brkb_current_value:,.0f}")
        with col3b:
            st.metric("目标价值", f"¥{brkb_target_value:,.0f}")
        st.markdown('<div class="info-box">', unsafe_allow_html=True)
        st.metric("💰 本周应买入", f"¥{brkb_investment:,.0f}")
        if prices.get("BRK.B"):
            brkb_shares = brkb_investment / prices["BRK.B"]
            st.caption(f"约 {brkb_shares:.4f} 股 @ ${prices['BRK.B']:.2f}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.subheader("📊 QQQI")
        qqqi_current_value = data["账户B_现金流"]["QQQI"]["持仓"] * prices.get("QQQI", 0)
        qqqi_target_value = va_plan.get("QQQI目标价值", 320000)
        qqqi_investment = calculate_va_investment(
            qqqi_current_value,
            qqqi_target_value,
            biweekly_target_per_ticker
        )
        col4a, col4b = st.columns(2)
        with col4a:
            st.metric("当前价值", f"¥{qqqi_current_value:,.0f}")
        with col4b:
            st.metric("目标价值", f"¥{qqqi_target_value:,.0f}")
        st.markdown('<div class="info-box">', unsafe_allow_html=True)
        st.metric("💰 本周应买入", f"¥{qqqi_investment:,.0f}")
        if prices.get("QQQI"):
            qqqi_shares = qqqi_investment / prices["QQQI"]
            st.caption(f"约 {qqqi_shares:.2f} 股 @ ${prices['QQQI']:.2f}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    current_dt = datetime.now()
    current_week = week_key(current_dt)
    executed_this_week = va_plan.get("last_execution_week") == current_week
    if executed_this_week:
        qld_investment = 0
        ibit_investment = 0
        brkb_investment = 0
        qqqi_investment = 0
        st.info("本周已定投")
    
    st.markdown("---")
    
    # 执行记录
    st.header("📝 执行记录")
    
    all_records = data.get("执行记录", [])
    if all_records:
        df_rec = pd.DataFrame(all_records)
        if "执行时间" in df_rec.columns:
            df_rec["执行时间"] = pd.to_datetime(df_rec["执行时间"])
            df_rec = df_rec.sort_values("执行时间", ascending=False)
        st.dataframe(df_rec, width="stretch", hide_index=True)
    else:
        st.info("暂无执行记录，本周执行或跳过将显示在这里。")
    
    st.markdown("---")
    
    # 执行操作
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("✅ 一键执行本周定投", type="primary", width="stretch"):
            if prices.get("QLD") and prices.get("IBIT"):
                if not is_thursday(current_dt):
                    data["执行记录"].append({
                        "操作类型": "定投",
                        "交易类型": "跳过",
                        "执行时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "操作详情": "跳过：非周四",
                        "执行结果状态": "跳过",
                        "跳过原因": "非周四"
                    })
                    save_data(data)
                    st.error("仅周四执行")
                    st.rerun()
                if executed_this_week:
                    data["执行记录"].append({
                        "操作类型": "定投",
                        "交易类型": "跳过",
                        "执行时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "操作详情": "跳过：本周已定投",
                        "执行结果状态": "跳过",
                        "跳过原因": "本周已定投"
                    })
                    save_data(data)
                    st.info("本周已定投，跳过执行")
                    st.rerun()
                if not is_biweekly_ok(va_plan.get("last_execution_date"), current_dt):
                    data["执行记录"].append({
                        "操作类型": "定投",
                        "交易类型": "跳过",
                        "执行时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "操作详情": "跳过：未到双周周期",
                        "执行结果状态": "跳过",
                        "跳过原因": "未到双周周期"
                    })
                    save_data(data)
                    st.info("未到双周周期，跳过执行")
                    st.rerun()
                # 更新持仓
                if qld_investment > 0:
                    qld_shares_to_add = qld_investment / prices["QLD"]
                    data["账户A_增长区"]["QLD"]["持仓"] += qld_shares_to_add
                    data["账户A_增长区"]["QLD"]["成本"] += qld_investment
                
                if ibit_investment > 0:
                    ibit_shares_to_add = ibit_investment / prices["IBIT"]
                    data["账户A_增长区"]["IBIT"]["持仓"] += ibit_shares_to_add
                    data["账户A_增长区"]["IBIT"]["成本"] += ibit_investment
                
                if prices.get("BRK.B") and brkb_investment > 0:
                    brkb_shares_to_add = brkb_investment / prices["BRK.B"]
                    data["账户A_对冲压舱"]["BRK.B"]["持仓"] += brkb_shares_to_add
                    data["账户A_对冲压舱"]["BRK.B"]["成本"] += brkb_investment
                
                if prices.get("QQQI") and qqqi_investment > 0:
                    qqqi_shares_to_add = qqqi_investment / prices["QQQI"]
                    data["账户B_现金流"]["QQQI"]["持仓"] += qqqi_shares_to_add
                    data["账户B_现金流"]["QQQI"]["成本"] += qqqi_investment
                
                va_plan["已定投双周数"] += 1
                cycles_remaining = va_plan["定投双周数"] - va_plan["已定投双周数"]
                if cycles_remaining > 0:
                    va_plan["QLD目标价值"] += biweekly_target_per_ticker
                    va_plan["IBIT目标价值"] += biweekly_target_per_ticker
                    va_plan["BRK.B目标价值"] = va_plan.get("BRK.B目标价值", 600000) + biweekly_target_per_ticker
                    va_plan["QQQI目标价值"] = va_plan.get("QQQI目标价值", 320000) + biweekly_target_per_ticker
                va_plan["last_execution_week"] = current_week
                va_plan["last_execution_date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                # 添加执行记录
                record = {
                    "日期": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "QLD买入金额": f"¥{qld_investment:,.0f}",
                    "IBIT买入金额": f"¥{ibit_investment:,.0f}",
                    "QLD价格": f"${prices.get('QLD', 0):.2f}",
                    "IBIT价格": f"${prices.get('IBIT', 0):.2f}",
                    "BRK.B买入金额": f"¥{brkb_investment:,.0f}",
                    "QQQI买入金额": f"¥{qqqi_investment:,.0f}",
                    "BRK.B价格": f"${prices.get('BRK.B', 0):.2f}",
                    "QQQI价格": f"${prices.get('QQQI', 0):.2f}",
                    "已定投双周数": va_plan["已定投双周数"]
                }
                va_plan["执行记录"].append(record)
                data["执行记录"].append({
                    "操作类型": "定投",
                    "交易类型": "买入",
                    "执行时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "操作详情": f"QLD ¥{qld_investment:,.0f}, IBIT ¥{ibit_investment:,.0f}, BRK.B ¥{brkb_investment:,.0f}, QQQI ¥{qqqi_investment:,.0f}",
                    "执行结果状态": "成功"
                })
                
                save_data(data)
                
                st.markdown('<div class="success-box">', unsafe_allow_html=True)
                st.success("✅ 定投执行成功！数据已保存。")
                st.markdown('</div>', unsafe_allow_html=True)
                st.rerun()
            else:
                st.error("无法获取价格数据，无法执行定投。")
    
    st.markdown("---")
    
    # 再平衡主模块已移除
    
    st.markdown("---")
    st.subheader("🔧 再平衡计算器（自定义比例）")
    calc_c1, calc_c2 = st.columns(2)
    qld_val_calc = data["账户A_增长区"]["QLD"]["持仓"] * prices.get("QLD", 0)
    ibit_val_calc = data["账户A_增长区"]["IBIT"]["持仓"] * prices.get("IBIT", 0)
    brkb_val_calc = data["账户A_对冲压舱"]["BRK.B"]["持仓"] * prices.get("BRK.B", 0)
    auto_total = round(qld_val_calc + ibit_val_calc + brkb_val_calc, 2)
    with calc_c1:
        st.text_input("总金额（¥）", value=f"{auto_total:,.2f}", disabled=True)
    with calc_c2:
        trade_type = st.radio("交易类型", ["买入", "卖出"], index=0)
    r1, r2, r3 = st.columns(3)
    with r1:
        ratio_qld = st.number_input("QLD目标比例", min_value=0.0, max_value=1.0, value=0.33, step=0.01, format="%.2f")
    with r2:
        ratio_ibit = st.number_input("IBIT目标比例", min_value=0.0, max_value=1.0, value=0.33, step=0.01, format="%.2f")
    with r3:
        ratio_brkb = st.number_input("BRK.B目标比例", min_value=0.0, max_value=1.0, value=0.34, step=0.01, format="%.2f")
    st.caption(f"比例合计: {ratio_qld + ratio_ibit + ratio_brkb:.2f}")
    rc1, rc2, rc3 = st.columns([1,2,1])
    with rc2:
        if st.button("重新计算", type="primary", width="stretch"):
            with st.spinner("计算中..."):
                result = compute_target_adjustments(qld_val_calc, ibit_val_calc, brkb_val_calc, ratio_qld, ratio_ibit, ratio_brkb, trade_type)
                adj = result["调整"]
                cards = st.columns(3)
                with cards[0]:
                    st.html(f"""
                    <div class="metric-card-custom" style="border-color:#3b82f6;">
                        <div class="metric-label">QLD</div>
                        <div class="metric-value">{format_currency(adj['QLD'], 0)}</div>
                        <div class="metric-delta" style="color:#94a3b8">比例 {ratio_qld:.2f}</div>
                    </div>
                    """)
                with cards[1]:
                    st.html(f"""
                    <div class="metric-card-custom" style="border-color:#8b5cf6;">
                        <div class="metric-label">IBIT</div>
                        <div class="metric-value">{format_currency(adj['IBIT'], 0)}</div>
                        <div class="metric-delta" style="color:#94a3b8">比例 {ratio_ibit:.2f}</div>
                    </div>
                    """)
                with cards[2]:
                    st.html(f"""
                    <div class="metric-card-custom" style="border-color:#10b981;">
                        <div class="metric-label">BRK.B</div>
                        <div class="metric-value">{format_currency(adj['BRK.B'], 0)}</div>
                        <div class="metric-delta" style="color:#94a3b8">比例 {ratio_brkb:.2f}</div>
                    </div>
                    """)
                total_adj = round(adj['QLD'] + adj['IBIT'] + adj['BRK.B'], 2)
                if abs(total_adj) <= 0.01:
                    st.success(f"校验通过：调整合计 ¥{total_adj:,.2f}，类型 {trade_type}")
                else:
                    st.info(f"调整合计 ¥{total_adj:,.2f}（买入显示正值，卖出显示负值）")
                st.caption(f"计算时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                st.session_state["rebalance_calc"] = {
                    "交易类型": trade_type,
                    "调整": adj,
                    "比例": {"QLD": ratio_qld, "IBIT": ratio_ibit, "BRK.B": ratio_brkb},
                    "时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
    if st.session_state.get("rebalance_calc"):
        @st.dialog("⚠️ 确认执行再平衡")
        def confirm_rebalance():
            calc = st.session_state.get("rebalance_calc")
            detail = f"QLD {format_currency(calc['调整']['QLD'],0)}, IBIT {format_currency(calc['调整']['IBIT'],0)}, BRK.B {format_currency(calc['调整']['BRK.B'],0)}"
            st.write(f"交易类型：{calc['交易类型']}")
            st.write(f"调整明细：{detail}")
            c1, c2 = st.columns(2)
            with c1:
                if st.button("确认执行", type="primary", width="stretch"):
                    try:
                        adj = calc["调整"]
                        tt = calc["交易类型"]
                        for tk in ["QLD", "IBIT", "BRK.B"]:
                            amt = adj.get(tk, 0)
                            if amt == 0:
                                continue
                            px = prices.get(tk)
                            if not px:
                                raise Exception("价格缺失")
                            if tk in ["QLD", "IBIT"]:
                                info = data["账户A_增长区"][tk]
                            else:
                                info = data["账户A_对冲压舱"][tk]
                            if tt == "买入" and amt > 0:
                                shares_add = amt / px
                                info["持仓"] += shares_add
                                info["成本"] += amt
                            elif tt == "卖出" and amt < 0:
                                sell_amt = -amt
                                shares_dec = sell_amt / px
                                if info["持仓"] < shares_dec:
                                    shares_dec = info["持仓"]
                                    sell_amt = shares_dec * px
                                cost_dec = min(sell_amt, info["成本"])
                                info["持仓"] -= shares_dec
                                info["成本"] -= cost_dec
                        data["再平衡记录"].append({
                            "日期": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "交易类型": tt,
                            "调整": adj,
                            "结果": "成功"
                        })
                        data["执行记录"].append({
                            "操作类型": "再平衡",
                            "交易类型": tt,
                            "执行时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "操作详情": detail,
                            "执行结果状态": "成功"
                        })
                        save_data(data)
                        st.success("✅ 再平衡执行成功")
                        st.rerun()
                    except Exception as e:
                        data["执行记录"].append({
                            "操作类型": "再平衡",
                            "交易类型": calc["交易类型"],
                            "执行时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "操作详情": detail,
                            "执行结果状态": f"失败: {str(e)}"
                        })
                        save_data(data)
                        st.error(f"执行失败：{str(e)}")
            with c2:
                if st.button("取消", type="secondary", width="stretch"):
                    st.rerun()
        if st.button("执行再平衡", width="stretch"):
            confirm_rebalance()
    
    # 独立资金池分配模块已移除
    
    # 持仓详情
    st.header("💼 持仓详情")
    
    # 使用标签页组织不同账户
    tab1, tab2, tab3, tab4 = st.tabs(["📈 账户A-增长区", "🛡️ 账户A-对冲压舱", "💰 账户B-现金流", "🎲 账户C-手痒"])
    
    with tab1:
        holdings_a_growth = []
        for ticker, info in data["账户A_增长区"].items():
            if ticker in prices:
                current_price = prices[ticker]
                shares = info["持仓"]
                current_value = shares * current_price
                cost = info["成本"]
                profit = current_value - cost
                profit_pct = (profit / cost * 100) if cost > 0 else 0
                
                holdings_a_growth.append({
                    "代码": ticker,
                    "持仓数量": f"{shares:.2f}",
                    "当前价格": f"${current_price:.2f}",
                    "当前价值": f"¥{current_value:,.0f}",
                    "成本": f"¥{cost:,.0f}",
                    "盈亏": f"¥{profit:,.0f}",
                    "盈亏率": f"{profit_pct:.2f}%"
                })
        
        if holdings_a_growth:
            st.dataframe(pd.DataFrame(holdings_a_growth), width="stretch", hide_index=True)
        else:
            st.info("暂无持仓数据")
    
    with tab2:
        holdings_a_hedge = []
        hedge_map = {"BRK.B": "BRK.B", "黄金": "黄金", "日股": "日股", "沪深300ETF": "510310"}
        
        # 检查是否还有AVUV持仓
        if data["账户A_对冲压舱"].get("AVUV", {}).get("持仓", 0) > 0:
             hedge_map["AVUV"] = "AVUV"
        
        for ticker_key, ticker_code in hedge_map.items():
            info = data["账户A_对冲压舱"][ticker_key]
            if ticker_code in prices:
                current_price = prices[ticker_code]
                shares = info["持仓"]
                current_value = shares * current_price
                cost = info["成本"]
                profit = current_value - cost
                profit_pct = (profit / cost * 100) if cost > 0 else 0
                
                holdings_a_hedge.append({
                    "代码": ticker_key,
                    "持仓数量": f"{shares:.2f}",
                    "当前价格": f"${current_price:.2f}" if ticker_code != "510310" else f"¥{current_price:.2f}",
                    "当前价值": f"¥{current_value:,.0f}",
                    "成本": f"¥{cost:,.0f}",
                    "盈亏": f"¥{profit:,.0f}",
                    "盈亏率": f"{profit_pct:.2f}%"
                })
        
        if holdings_a_hedge:
            st.dataframe(pd.DataFrame(holdings_a_hedge), width="stretch", hide_index=True)
        else:
            st.info("暂无持仓数据")
    
    with tab3:
        holdings_b = []
        
        # QQQI
        if "QQQI" in prices:
            qqqi_info = data["账户B_现金流"]["QQQI"]
            qqqi_price = prices["QQQI"]
            qqqi_shares = qqqi_info["持仓"]
            qqqi_value = qqqi_shares * qqqi_price
            qqqi_cost = qqqi_info["成本"]
            qqqi_profit = qqqi_value - qqqi_cost
            qqqi_profit_pct = (qqqi_profit / qqqi_cost * 100) if qqqi_cost > 0 else 0
            
            holdings_b.append({
                "代码": "QQQI",
                "持仓数量": f"{qqqi_shares:.2f}",
                "当前价格": f"${qqqi_price:.2f}",
                "当前价值": f"¥{qqqi_value:,.0f}",
                "成本": f"¥{qqqi_cost:,.0f}",
                "盈亏": f"¥{qqqi_profit:,.0f}",
                "盈亏率": f"{qqqi_profit_pct:.2f}%"
            })
        
        # 现金
        cash_info = data["账户B_现金流"]["现金"]
        holdings_b.append({
            "代码": "现金",
            "持仓数量": "-",
            "当前价格": "-",
            "当前价值": f"¥{cash_info['持仓']:,.0f}",
            "成本": f"¥{cash_info['成本']:,.0f}",
            "盈亏": "-",
            "盈亏率": "-"
        })
        
        if holdings_b:
            st.dataframe(pd.DataFrame(holdings_b), width="stretch", hide_index=True)
    
    with tab4:
        stock_info = data["账户C_手痒"]["个股"]
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("个股总价值", f"¥{stock_info['持仓']:,.0f}")
        with col2:
            st.metric("成本", f"¥{stock_info['成本']:,.0f}")
        with col3:
            profit = stock_info['持仓'] - stock_info['成本']
            profit_pct = (profit / stock_info['成本'] * 100) if stock_info['成本'] > 0 else 0
            st.metric("盈亏", f"¥{profit:,.0f}", delta=f"{profit_pct:.2f}%")
        
        # 显示投资记录
        if "投资记录" in data["账户C_手痒"] and len(data["账户C_手痒"]["投资记录"]) > 0:
            st.markdown("---")
            st.subheader("📝 投资记录")
            records_df = pd.DataFrame(data["账户C_手痒"]["投资记录"])
            st.dataframe(records_df, width="stretch", hide_index=True)
            
            # 绘制账户C的价值变化图表
            if len(data["账户C_手痒"]["投资记录"]) > 1:
                st.markdown("---")
                st.subheader("📈 账户C价值变化趋势")
                chart_data = pd.DataFrame(data["账户C_手痒"]["投资记录"])
                chart_data['date'] = pd.to_datetime(chart_data['日期'])
                chart_data['value'] = chart_data['持仓价值']
                chart_data['profit'] = chart_data['盈利']
                
                chart = alt.Chart(chart_data).mark_line(point=True, strokeWidth=3, color='#f59e0b').encode(
                    x=alt.X('date:T', title='日期', axis=alt.Axis(format='%Y-%m-%d')),
                    y=alt.Y('value:Q', title='持仓价值 (¥)', format=',.0f'),
                    tooltip=[
                        alt.Tooltip('date:T', title='日期', format='%Y-%m-%d'),
                        alt.Tooltip('value:Q', title='持仓价值', format=',.0f'),
                        alt.Tooltip('profit:Q', title='盈利', format=',.0f')
                    ]
                ).properties(
                    width=700,
                    height=300
                ).configure(
                    background='#1e293b',
                    padding=20
                ).configure_axis(
                    labelColor='#e2e8f0',
                    titleColor='#f1f5f9',
                    gridColor='#475569'
                )
                
                st.altair_chart(chart, width="stretch")
    
    # 侧边栏 - 数据管理
    with st.sidebar:
        st.header("⚙️ 数据管理")
        
        st.markdown("---")
        
        st.subheader("📝 更新持仓")
        
        account_option = st.selectbox("选择账户", ["账户A-增长区", "账户A-对冲压舱", "账户B-现金流", "账户C-手痒"])
        
        if account_option == "账户A-增长区":
            ticker_to_update = st.selectbox("选择代码", ["QLD", "IBIT"])
            new_shares = st.number_input("持仓数量", value=0.0, step=0.01, format="%.2f")
            new_cost = st.number_input("总成本（¥）", value=0.0, step=1000.0, format="%.0f")
            
            if st.button("更新持仓", width="stretch"):
                data["账户A_增长区"][ticker_to_update]["持仓"] = new_shares
                data["账户A_增长区"][ticker_to_update]["成本"] = new_cost
                save_data(data)
                st.success("✅ 持仓已更新！")
                st.rerun()
        
        elif account_option == "账户A-对冲压舱":
            ticker_to_update = st.selectbox("选择代码", ["BRK.B", "黄金", "日股", "沪深300ETF"])
            new_shares = st.number_input("持仓数量", value=0.0, step=0.01, format="%.2f")
            new_cost = st.number_input("总成本（¥）", value=0.0, step=1000.0, format="%.0f")
            
            if st.button("更新持仓", width="stretch"):
                data["账户A_对冲压舱"][ticker_to_update]["持仓"] = new_shares
                data["账户A_对冲压舱"][ticker_to_update]["成本"] = new_cost
                save_data(data)
                st.success("✅ 持仓已更新！")
                st.rerun()
        
        elif account_option == "账户B-现金流":
            asset_option = st.selectbox("选择资产", ["QQQI", "现金"])
            if asset_option == "QQQI":
                new_shares = st.number_input("持仓数量", value=0.0, step=0.01, format="%.2f")
                new_cost = st.number_input("总成本（¥）", value=0.0, step=1000.0, format="%.0f")
            else:
                new_shares = 0
                new_cost = st.number_input("现金金额（¥）", value=0.0, step=10000.0, format="%.0f")
            
            if st.button("更新持仓", width="stretch"):
                if asset_option == "QQQI":
                    data["账户B_现金流"]["QQQI"]["持仓"] = new_shares
                    data["账户B_现金流"]["QQQI"]["成本"] = new_cost
                else:
                    data["账户B_现金流"]["现金"]["持仓"] = new_cost
                    data["账户B_现金流"]["现金"]["成本"] = new_cost
                save_data(data)
                st.success("✅ 持仓已更新！")
                st.rerun()
        
        else:  # 账户C-手痒
            current_value = data["账户C_手痒"]["个股"]["持仓"]
            current_cost = data["账户C_手痒"]["个股"]["成本"]
            
            st.info(f"当前持仓价值: ¥{current_value:,.0f}\n当前成本: ¥{current_cost:,.0f}")
            
            new_value = st.number_input("个股总价值（¥）", value=float(current_value), step=10000.0, format="%.0f")
            
            if st.button("更新持仓", width="stretch"):
                old_value = current_value
                old_cost = current_cost
                
                # 计算盈利
                profit = new_value - old_cost
                profit_change = new_value - old_value
                
                # 更新持仓
                data["账户C_手痒"]["个股"]["持仓"] = new_value
                # 成本保持不变，除非是首次设置
                if old_cost == 0 and old_value == 0:
                    data["账户C_手痒"]["个股"]["成本"] = new_value
                else:
                    data["账户C_手痒"]["个股"]["成本"] = old_cost
                
                # 记录投资记录
                if "投资记录" not in data["账户C_手痒"]:
                    data["账户C_手痒"]["投资记录"] = []
                
                record = {
                    "日期": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "持仓价值": new_value,
                    "成本": data["账户C_手痒"]["个股"]["成本"],
                    "盈利": profit,
                    "盈利变化": profit_change,
                    "盈利变化率": f"{(profit_change / old_value * 100):.2f}%" if old_value > 0 else "0%"
                }
                data["账户C_手痒"]["投资记录"].append(record)
                
                save_data(data)
                st.success(f"✅ 持仓已更新！盈利变化: ¥{profit_change:,.0f}")
                st.rerun()
        
        st.markdown("---")
        
        st.subheader("🔄 重新设置初始持仓")
        if st.button("打开初始持仓设置", width="stretch"):
            data["已初始化"] = False
            save_data(data)
            st.rerun()
        
        st.markdown("---")
        
        st.subheader("🗑️ 重置数据")
        
        @st.dialog("⚠️ 确认重置")
        def reset_confirmation():
            st.write("确定要清空所有数据吗？此操作不可撤销。")
            col1, col2 = st.columns(2)
            with col1:
                if st.button("确认", type="primary", width="stretch"):
                    # 执行重置
                    new_data = init_data()
                    save_data(new_data)
                    st.success("✅ 数据已重置！")
                    st.rerun()
            with col2:
                if st.button("取消", type="secondary", width="stretch"):
                    st.rerun()

        if st.button("重置所有数据", type="secondary", width="stretch"):
            reset_confirmation()

if __name__ == "__main__":
    main()
