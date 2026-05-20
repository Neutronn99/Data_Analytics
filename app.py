import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="APL Supply Chain Intelligence",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

/* ── Reset & Base ── */
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

/* ── App background ── */
.stApp {
    background: linear-gradient(135deg, #0a0f1e 0%, #0d1528 50%, #0a1020 100%);
    min-height: 100vh;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1528 0%, #111827 100%) !important;
    border-right: 1px solid rgba(99,102,241,0.2);
}
[data-testid="stSidebar"] .stMarkdown p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] .stSelectbox label {
    color: #94a3b8 !important;
    font-size: 0.85rem;
}
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] .stMarkdown h3 {
    color: #e2e8f0 !important;
}

/* ── Sidebar logo area ── */
.sidebar-brand {
    background: linear-gradient(135deg, rgba(99,102,241,0.15), rgba(168,85,247,0.15));
    border: 1px solid rgba(99,102,241,0.3);
    border-radius: 14px;
    padding: 16px 18px;
    margin-bottom: 20px;
    text-align: center;
}
.sidebar-brand h2 {
    font-size: 1.1rem !important;
    font-weight: 700 !important;
    color: #a5b4fc !important;
    margin: 0 !important;
}
.sidebar-brand p {
    font-size: 0.75rem !important;
    color: #64748b !important;
    margin: 4px 0 0 0 !important;
}

/* ── KPI cards ── */
.kpi-card {
    background: rgba(255,255,255,0.04);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(99,102,241,0.2);
    border-radius: 16px;
    padding: 20px 22px;
    position: relative;
    overflow: hidden;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.kpi-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    border-radius: 16px 16px 0 0;
}
.kpi-card.accent-purple::before { background: linear-gradient(90deg,#6366f1,#8b5cf6); }
.kpi-card.accent-blue::before   { background: linear-gradient(90deg,#3b82f6,#06b6d4); }
.kpi-card.accent-green::before  { background: linear-gradient(90deg,#10b981,#34d399); }
.kpi-card.accent-orange::before { background: linear-gradient(90deg,#f59e0b,#ef4444); }
.kpi-card.accent-teal::before   { background: linear-gradient(90deg,#14b8a6,#06b6d4); }
.kpi-card.accent-pink::before   { background: linear-gradient(90deg,#ec4899,#f43f5e); }

.kpi-icon  { font-size: 1.6rem; margin-bottom: 10px; }
.kpi-label { color: #64748b; font-size: 0.78rem; font-weight: 500; letter-spacing: 0.06em; text-transform: uppercase; margin: 0; }
.kpi-value { color: #f1f5f9; font-size: 1.75rem; font-weight: 800; margin: 6px 0 0 0; line-height: 1; }
.kpi-sub   { color: #94a3b8; font-size: 0.78rem; margin: 6px 0 0 0; }

/* ── Section headers ── */
.section-header {
    display: flex;
    align-items: center;
    gap: 10px;
    margin: 28px 0 18px 0;
}
.section-header h3 {
    color: #e2e8f0 !important;
    font-size: 1.05rem;
    font-weight: 600;
    margin: 0;
}
.section-pill {
    background: linear-gradient(135deg, rgba(99,102,241,0.2), rgba(168,85,247,0.2));
    border: 1px solid rgba(99,102,241,0.3);
    border-radius: 20px;
    padding: 2px 12px;
    font-size: 0.72rem;
    color: #a5b4fc;
    font-weight: 500;
}

/* ── Hero banner ── */
.hero-banner {
    background: linear-gradient(135deg, rgba(99,102,241,0.12) 0%, rgba(168,85,247,0.08) 50%, rgba(59,130,246,0.10) 100%);
    border: 1px solid rgba(99,102,241,0.25);
    border-radius: 20px;
    padding: 28px 32px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
}
.hero-banner::after {
    content: '🚚';
    position: absolute;
    right: 28px; top: 50%;
    transform: translateY(-50%);
    font-size: 4rem;
    opacity: 0.15;
}
.hero-title {
    font-size: 1.7rem;
    font-weight: 800;
    background: linear-gradient(135deg, #a5b4fc, #c084fc, #60a5fa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0 0 6px 0;
}
.hero-sub { color: #94a3b8; font-size: 0.9rem; margin: 0; }

/* ── Tab styling ── */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(255,255,255,0.03);
    border-radius: 12px;
    padding: 4px;
    gap: 4px;
    border: 1px solid rgba(99,102,241,0.15);
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    border-radius: 8px !important;
    color: #94a3b8 !important;
    font-weight: 500;
    font-size: 0.85rem;
    padding: 8px 18px !important;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, rgba(99,102,241,0.3), rgba(168,85,247,0.3)) !important;
    color: #a5b4fc !important;
    border: 1px solid rgba(99,102,241,0.4) !important;
}

/* ── Divider ── */
.fancy-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(99,102,241,0.4), transparent);
    margin: 24px 0;
    border: none;
}

/* ── Download button ── */
.stDownloadButton > button {
    background: linear-gradient(135deg, rgba(99,102,241,0.2), rgba(168,85,247,0.2)) !important;
    border: 1px solid rgba(99,102,241,0.4) !important;
    color: #a5b4fc !important;
    border-radius: 10px !important;
    font-weight: 500 !important;
    font-size: 0.85rem !important;
    padding: 8px 18px !important;
    transition: all 0.2s !important;
}
.stDownloadButton > button:hover {
    background: linear-gradient(135deg, rgba(99,102,241,0.35), rgba(168,85,247,0.35)) !important;
    border-color: rgba(99,102,241,0.7) !important;
    transform: translateY(-1px);
}

/* ── Warning / info ── */
.stAlert { border-radius: 12px !important; }

/* ── Dataframes ── */
.stDataFrame { border-radius: 12px; overflow: hidden; }

/* ── Metric ── */
[data-testid="stMetricValue"] { color: #f1f5f9 !important; font-weight: 700 !important; }
[data-testid="stMetricLabel"] { color: #64748b !important; font-size: 0.8rem !important; }

/* ── Footer ── */
.footer {
    text-align: center;
    color: #334155;
    font-size: 0.78rem;
    padding: 24px 0 8px 0;
    border-top: 1px solid rgba(99,102,241,0.1);
    margin-top: 32px;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: #0d1528; }
::-webkit-scrollbar-thumb { background: rgba(99,102,241,0.4); border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

# ── Plotly dark template helper ───────────────────────────────────────────────
CHART_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(255,255,255,0.02)",
    font=dict(family="Inter", color="#94a3b8", size=12),
    title_font=dict(family="Inter", color="#e2e8f0", size=15, weight="bold"),
    margin=dict(l=12, r=12, t=44, b=12),
    xaxis=dict(gridcolor="rgba(99,102,241,0.1)", linecolor="rgba(99,102,241,0.15)", tickfont=dict(color="#64748b")),
    yaxis=dict(gridcolor="rgba(99,102,241,0.1)", linecolor="rgba(99,102,241,0.15)", tickfont=dict(color="#64748b")),
    coloraxis_colorbar=dict(tickfont=dict(color="#94a3b8"), title_font=dict(color="#94a3b8")),
    legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#94a3b8")),
)

def apply_dark(fig, title=""):
    fig.update_layout(title=title, **CHART_LAYOUT)
    return fig

# ── Load data ─────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv('APL_Logistics.csv', encoding='latin1')
    numeric_columns = [
        'Days for shipping (real)', 'Days for shipment (scheduled)',
        'Order Item Discount', 'Order Item Discount Rate',
        'Order Item Product Price', 'Order Item Profit Ratio',
        'Order Item Quantity', 'Sales', 'Order Item Total', 'Order Profit Per Order'
    ]
    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
    df = df.dropna(subset=['Sales', 'Order Profit Per Order', 'Order Item Quantity'])
    df = df[(df['Sales'] > 0) & (df['Order Item Quantity'] > 0)]
    df['Calculated_Profit_Margin_%'] = (df['Order Profit Per Order'] / df['Sales']).fillna(0) * 100
    df['Order Item Discount Rate'] = df['Order Item Discount Rate'].fillna(0)
    return df

df = load_data()

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <h2>🚚 APL Intelligence</h2>
        <p>Supply Chain Analytics Platform</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### 🔍 Filters")

    market_options   = sorted(df['Market'].dropna().unique())
    segment_options  = sorted(df['Customer Segment'].dropna().unique())
    shipping_options = sorted(df['Shipping Mode'].dropna().unique())
    status_options   = sorted(df['Order Status'].dropna().unique())

    selected_markets  = st.multiselect("🌍 Market",           market_options,   default=market_options)
    selected_segments = st.multiselect("👤 Customer Segment", segment_options,  default=segment_options)
    selected_shipping = st.multiselect("📦 Shipping Mode",    shipping_options, default=shipping_options)
    selected_status   = st.multiselect("📋 Order Status",     status_options,   default=status_options)

    st.markdown("<div class='fancy-divider'></div>", unsafe_allow_html=True)

    with st.expander("ℹ️ About this dashboard"):
        st.write("Analyze sales, profit, customer value, and discount performance across markets, shipping modes, and order statuses.")

    st.markdown(f"""
    <div style='background:rgba(99,102,241,0.08);border:1px solid rgba(99,102,241,0.2);
                border-radius:10px;padding:12px 14px;margin-top:8px;'>
        <p style='color:#64748b;font-size:0.72rem;margin:0 0 4px 0;'>DATA SOURCE</p>
        <p style='color:#a5b4fc;font-size:0.82rem;font-weight:600;margin:0;'>APL_Logistics.csv</p>
        <p style='color:#475569;font-size:0.72rem;margin:6px 0 0 0;'>{len(df):,} total records loaded</p>
    </div>
    """, unsafe_allow_html=True)

def ensure_selection(sel, avail):
    return avail if not sel else sel

selected_markets  = ensure_selection(selected_markets, market_options)
selected_segments = ensure_selection(selected_segments, segment_options)
selected_shipping = ensure_selection(selected_shipping, shipping_options)
selected_status   = ensure_selection(selected_status, status_options)

filtered_df = df[
    df['Market'].isin(selected_markets)
    & df['Customer Segment'].isin(selected_segments)
    & df['Shipping Mode'].isin(selected_shipping)
    & df['Order Status'].isin(selected_status)
]

# ── Hero banner ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-banner">
    <p class="hero-title">Supply Chain Intelligence</p>
    <p class="hero-sub">Real-time visibility into revenue, profitability, customer value &amp; logistics performance — APL Logistics</p>
</div>
""", unsafe_allow_html=True)

# ── Empty state ───────────────────────────────────────────────────────────────
if filtered_df.empty:
    st.warning("⚠️ No data matches the current filters. Try broadening your selection.")
    st.stop()

# ── Compute KPIs ──────────────────────────────────────────────────────────────
total_orders   = len(filtered_df)
total_revenue  = filtered_df['Sales'].sum()
total_profit   = filtered_df['Order Profit Per Order'].sum()
overall_margin = (total_profit / total_revenue * 100) if total_revenue else 0
avg_discount   = filtered_df['Order Item Discount Rate'].mean() * 100
avg_profit     = filtered_df['Order Profit Per Order'].mean()

# ── Top KPI row ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="section-header">
    <h3>📊 Key Performance Indicators</h3>
    <span class="section-pill">Live</span>
</div>
""", unsafe_allow_html=True)

c1, c2, c3, c4, c5, c6 = st.columns(6)
kpis = [
    (c1, "accent-purple", "🛒", "Total Orders",    f"{total_orders:,}",          "filtered records"),
    (c2, "accent-blue",   "💰", "Total Revenue",   f"${total_revenue:,.0f}",      "gross sales"),
    (c3, "accent-green",  "📈", "Total Profit",    f"${total_profit:,.0f}",       "net earnings"),
    (c4, "accent-orange", "🎯", "Profit Margin",   f"{overall_margin:.1f}%",      "overall margin"),
    (c5, "accent-teal",   "🏷️", "Avg. Discount",   f"{avg_discount:.1f}%",        "mean rate"),
    (c6, "accent-pink",   "⚡", "Avg. Profit/Order",f"${avg_profit:,.2f}",         "per transaction"),
]
for col, accent, icon, label, value, sub in kpis:
    col.markdown(f"""
    <div class="kpi-card {accent}">
        <div class="kpi-icon">{icon}</div>
        <p class="kpi-label">{label}</p>
        <p class="kpi-value">{value}</p>
        <p class="kpi-sub">{sub}</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Download button
csv_bytes = filtered_df.to_csv(index=False).encode('utf-8')
st.download_button("⬇️  Export Filtered Data (CSV)", csv_bytes, "filtered_APL_Logistics.csv", "text/csv")

st.markdown("<div class='fancy-divider'></div>", unsafe_allow_html=True)

# ── Tabs ──────────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([
    "🗺️  Executive Overview",
    "👥  Customer Value",
    "📦  Product Performance",
    "🏷️  Discount & Delivery",
])

# ── TAB 1 ─────────────────────────────────────────────────────────────────────
with tab1:
    st.markdown("""
    <div class="section-header">
        <h3>Revenue &amp; Profit by Region / Market</h3>
    </div>
    """, unsafe_allow_html=True)

    col_l, col_r = st.columns(2)

    profit_by_region = (
        filtered_df.groupby('Order Region')['Order Profit Per Order']
        .sum().reset_index().sort_values('Order Profit Per Order', ascending=False)
    )
    fig_region = px.bar(
        profit_by_region, x='Order Region', y='Order Profit Per Order',
        color='Order Profit Per Order', color_continuous_scale=[[0,"#ef4444"],[0.5,"#f59e0b"],[1,"#10b981"]],
        labels={'Order Profit Per Order': 'Profit ($)'},
    )
    fig_region.update_traces(marker_line_width=0)
    apply_dark(fig_region, "Profit by Region")
    col_l.plotly_chart(fig_region, use_container_width=True)

    sales_by_market = (
        filtered_df.groupby('Market')['Sales']
        .sum().reset_index().sort_values('Sales', ascending=False)
    )
    fig_market = px.bar(
        sales_by_market, x='Market', y='Sales',
        color='Sales', color_continuous_scale=[[0,"#1e3a5f"],[1,"#60a5fa"]],
        labels={'Sales': 'Revenue ($)'},
    )
    fig_market.update_traces(marker_line_width=0)
    apply_dark(fig_market, "Revenue by Market")
    col_r.plotly_chart(fig_market, use_container_width=True)

    st.markdown("<div class='fancy-divider'></div>", unsafe_allow_html=True)

    profit_by_shipping = (
        filtered_df.groupby('Shipping Mode')['Order Profit Per Order']
        .sum().reset_index().sort_values('Order Profit Per Order', ascending=True)
    )
    fig_ship = px.bar(
        profit_by_shipping, x='Order Profit Per Order', y='Shipping Mode', orientation='h',
        color='Order Profit Per Order', color_continuous_scale=[[0,"#ef4444"],[0.5,"#f59e0b"],[1,"#10b981"]],
        labels={'Order Profit Per Order': 'Profit ($)', 'Shipping Mode': ''},
    )
    fig_ship.update_traces(marker_line_width=0)
    apply_dark(fig_ship, "Profit by Shipping Mode")
    st.plotly_chart(fig_ship, use_container_width=True)

# ── TAB 2 ─────────────────────────────────────────────────────────────────────
with tab2:
    st.markdown("""
    <div class="section-header">
        <h3>Customer Contribution Analysis</h3>
    </div>
    """, unsafe_allow_html=True)

    customer_profit = (
        filtered_df.groupby(['Customer Id', 'Customer Fname', 'Customer Lname'])['Order Profit Per Order']
        .sum().reset_index().sort_values('Order Profit Per Order', ascending=False)
    )
    customer_profit['Customer'] = (
        customer_profit['Customer Fname'].fillna('') + ' ' + customer_profit['Customer Lname'].fillna('')
    ).str.strip()

    top10 = customer_profit.head(10)
    bot10 = customer_profit.tail(10).sort_values('Order Profit Per Order')

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("<p style='color:#10b981;font-weight:600;font-size:0.85rem;'>🏆 Top 10 Customers by Profit</p>", unsafe_allow_html=True)
        st.dataframe(
            top10[['Customer Id', 'Customer', 'Order Profit Per Order']].rename(
                columns={'Order Profit Per Order': 'Profit ($)'}
            ),
            use_container_width=True, hide_index=True,
        )
    with col_b:
        st.markdown("<p style='color:#ef4444;font-weight:600;font-size:0.85rem;'>⚠️ Bottom 10 Customers by Profit</p>", unsafe_allow_html=True)
        st.dataframe(
            bot10[['Customer Id', 'Customer', 'Order Profit Per Order']].rename(
                columns={'Order Profit Per Order': 'Profit ($)'}
            ),
            use_container_width=True, hide_index=True,
        )

    st.markdown("<div class='fancy-divider'></div>", unsafe_allow_html=True)

    customer_sales = (
        filtered_df.groupby('Customer Id')['Sales']
        .sum().reset_index().sort_values('Sales', ascending=False).head(10)
    )
    fig_cust = px.bar(
        customer_sales, x='Sales', y='Customer Id', orientation='h',
        color='Sales', color_continuous_scale=[[0,"#1e3a5f"],[1,"#60a5fa"]],
        labels={'Sales': 'Revenue ($)', 'Customer Id': 'Customer ID'},
    )
    fig_cust.update_traces(marker_line_width=0)
    apply_dark(fig_cust, "Top 10 Customers by Revenue")
    st.plotly_chart(fig_cust, use_container_width=True)

# ── TAB 3 ─────────────────────────────────────────────────────────────────────
with tab3:
    st.markdown("""
    <div class="section-header">
        <h3>Product &amp; Category Performance</h3>
    </div>
    """, unsafe_allow_html=True)

    cat_summary = (
        filtered_df.groupby('Category Name')
        .agg(Sales=('Sales', 'sum'), Profit=('Order Profit Per Order', 'sum'))
        .reset_index()
    )
    cat_summary['Margin %'] = (cat_summary['Profit'] / cat_summary['Sales']).fillna(0) * 100

    fig_cat = px.scatter(
        cat_summary, x='Sales', y='Profit', size='Sales', color='Margin %',
        hover_name='Category Name',
        color_continuous_scale=[[0,"#ef4444"],[0.5,"#f59e0b"],[1,"#10b981"]],
        labels={'Profit': 'Profit ($)', 'Sales': 'Revenue ($)', 'Margin %': 'Margin (%)'},
    )
    fig_cat.add_hline(y=0, line_dash='dash', line_color='rgba(239,68,68,0.5)',
                      annotation_text='Break-even', annotation_font_color='#ef4444')
    apply_dark(fig_cat, "Category Profitability (bubble size = revenue)")
    st.plotly_chart(fig_cat, use_container_width=True)

    st.markdown("<div class='fancy-divider'></div>", unsafe_allow_html=True)

    product_profit = (
        filtered_df.groupby('Product Name')['Order Profit Per Order']
        .sum().reset_index().sort_values('Order Profit Per Order', ascending=False).head(15)
    )
    fig_prod = px.bar(
        product_profit, x='Order Profit Per Order', y='Product Name', orientation='h',
        color='Order Profit Per Order',
        color_continuous_scale=[[0,"#1e3a5f"],[1,"#10b981"]],
        labels={'Order Profit Per Order': 'Profit ($)', 'Product Name': ''},
    )
    fig_prod.update_traces(marker_line_width=0)
    apply_dark(fig_prod, "Top 15 Products by Profit")
    st.plotly_chart(fig_prod, use_container_width=True)

# ── TAB 4 ─────────────────────────────────────────────────────────────────────
with tab4:
    st.markdown("""
    <div class="section-header">
        <h3>Discount Sensitivity &amp; Delivery Performance</h3>
    </div>
    """, unsafe_allow_html=True)

    discount_summary = (
        filtered_df.groupby('Order Item Discount Rate')['Calculated_Profit_Margin_%']
        .mean().reset_index().sort_values('Order Item Discount Rate')
    )
    fig_disc = px.line(
        discount_summary, x='Order Item Discount Rate', y='Calculated_Profit_Margin_%',
        markers=True,
        labels={'Order Item Discount Rate': 'Discount Rate', 'Calculated_Profit_Margin_%': 'Avg. Profit Margin (%)'},
    )
    fig_disc.update_traces(line=dict(color='#6366f1', width=2.5), marker=dict(color='#a5b4fc', size=7))
    fig_disc.add_hline(y=0, line_dash='dash', line_color='rgba(239,68,68,0.5)',
                       annotation_text='Break-even', annotation_font_color='#ef4444')
    apply_dark(fig_disc, "Discount Rate vs. Profit Margin")

    delivery_summary = (
        filtered_df.groupby('Delivery Status')['Order Profit Per Order']
        .sum().reset_index().sort_values('Order Profit Per Order', ascending=False)
    )
    fig_del = px.bar(
        delivery_summary, x='Delivery Status', y='Order Profit Per Order',
        color='Order Profit Per Order',
        color_continuous_scale=[[0,"#ef4444"],[0.5,"#f59e0b"],[1,"#10b981"]],
        labels={'Order Profit Per Order': 'Profit ($)'},
    )
    fig_del.update_traces(marker_line_width=0)
    apply_dark(fig_del, "Profit by Delivery Status")

    col_d1, col_d2 = st.columns(2)
    col_d1.plotly_chart(fig_disc, use_container_width=True)
    col_d2.plotly_chart(fig_del, use_container_width=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    🚚 APL Logistics Intelligence Dashboard &nbsp;·&nbsp; Built with Streamlit &amp; Plotly
    &nbsp;·&nbsp; Data: APL_Logistics.csv
</div>
""", unsafe_allow_html=True)
