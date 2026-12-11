
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import date

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="CreatorLens | Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: #f4f6fc;
    color: #202b46;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #111b35;
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #c5cde0 !important;
}

[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: #1c2948;
    padding: 12px;
    border-radius: 9px;
    margin-bottom: 7px;
}

.hero {
    background: linear-gradient(120deg, #172554, #4338ca, #7c3aed);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 35px;
    margin: 0;
}

.hero p {
    color: #e0e7ff;
    margin-bottom: 0;
    font-size: 15px;
}

.section-title {
    font-size: 22px;
    font-weight: 700;
    color: #202b46;
    margin-top: 20px;
    margin-bottom: 15px;
}

.metric-card {
    background: white;
    border: 1px solid #e6eaf2;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 3px 12px rgba(30, 50, 100, 0.04);
    min-height: 125px;
}

.metric-label {
    color: #77819a;
    font-size: 14px;
    font-weight: 600;
}

.metric-value {
    font-size: 28px;
    font-weight: 750;
    color: #202b46;
    margin-top: 10px;
}

.metric-icon {
    font-size: 23px;
}

div[data-testid="stForm"] {
    background: white;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #e6eaf2;
}

.stButton > button,
.stDownloadButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg, #4338ca, #7c3aed);
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    color: white;
    border: none;
}

[data-testid="stMetric"] {
    background: white;
    padding: 16px;
    border-radius: 12px;
    border: 1px solid #e6eaf2;
}

hr {
    border-color: #e4e8f0;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SAMPLE DATA ----------------

sample_data = [
    {
        "Campaign ID": "C001",
        "Campaign Name": "Summer Sale",
        "Platform": "Instagram",
        "Post Date": date(2026, 11, 10),
        "Content Type": "Reel",
        "Reach": 25000,
        "Impressions": 40000,
        "Likes": 3200,
        "Comments": 450,
        "Shares": 700,
        "Clicks": 1800,
        "Conversions": 220,
        "Ad Spend": 5000
    },
    {
        "Campaign ID": "C002",
        "Campaign Name": "New Product Launch",
        "Platform": "Facebook",
        "Post Date": date(2026, 11, 15),
        "Content Type": "Image",
        "Reach": 18000,
        "Impressions": 30000,
        "Likes": 2100,
        "Comments": 300,
        "Shares": 400,
        "Clicks": 1200,
        "Conversions": 150,
        "Ad Spend": 3500
    },
    {
        "Campaign ID": "C003",
        "Campaign Name": "Brand Awareness",
        "Platform": "YouTube",
        "Post Date": date(2026, 11, 20),
        "Content Type": "Video",
        "Reach": 40000,
        "Impressions": 65000,
        "Likes": 5000,
        "Comments": 800,
        "Shares": 1200,
        "Clicks": 2500,
        "Conversions": 400,
        "Ad Spend": 7000
    }
]

if "campaigns" not in st.session_state:
    st.session_state.campaigns = pd.DataFrame(sample_data)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("""
    <h1 style="font-size:27px;">📊 CreatorLens</h1>
    <p style="color:#a5b4fc;">SOCIAL MEDIA INTELLIGENCE</p>
    <hr>
    """, unsafe_allow_html=True)

    menu = st.radio(
        "MAIN MENU",
        [
            "🏠 Dashboard",
            "➕ Add Campaign",
            "📋 Campaign Records",
            "📱 Platform Analysis"
        ]
    )

    st.markdown("---")
    st.markdown("### 📌 About")
    st.caption("Smart campaign analytics and performance tracking.")
    st.markdown("---")
    st.caption("CreatorLens v2.0")
    st.caption("Powered by Python + Streamlit")


df = st.session_state.campaigns.copy()


# ---------------- HERO HEADER ----------------

def show_header(title, subtitle):

    st.markdown(f"""
    <div class="hero">
        <h1>{title}</h1>
        <p>{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)


# ---------------- KPI CARD ----------------

def show_card(icon, label, value):

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-icon">{icon}</div>
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)


# ---------------- DASHBOARD ----------------

if menu == "🏠 Dashboard":

    show_header(
        "Welcome to CreatorLens 👋",
        "Your complete social media campaign performance overview."
    )

    if df.empty:

        st.info("Please add campaign data to view your dashboard.")

    else:

        # Calculations

        total_reach = df["Reach"].sum()
        total_impressions = df["Impressions"].sum()

        total_engagement = (
            df["Likes"] + df["Comments"] + df["Shares"]
        ).sum()

        total_clicks = df["Clicks"].sum()
        total_conversions = df["Conversions"].sum()
        total_spend = df["Ad Spend"].sum()

        engagement_rate = (
            total_engagement / total_reach * 100
            if total_reach else 0
        )

        ctr = (
            total_clicks / total_impressions * 100
            if total_impressions else 0
        )

        st.markdown(
            '<div class="section-title">📈 Performance Overview</div>',
            unsafe_allow_html=True
        )

        # KPI CARDS

        c1, c2, c3 = st.columns(3)

        with c1:
            show_card("👁️", "Total Reach", f"{total_reach:,.0f}")

        with c2:
            show_card("📢", "Impressions", f"{total_impressions:,.0f}")

        with c3:
            show_card("❤️", "Engagement Rate", f"{engagement_rate:.2f}%")

        st.write("")

        c4, c5, c6 = st.columns(3)

        with c4:
            show_card("🖱️", "Total Clicks", f"{total_clicks:,.0f}")

        with c5:
            show_card("🎯", "Conversions", f"{total_conversions:,.0f}")

        with c6:
            show_card("💰", "Total Ad Spend", f"₹{total_spend:,.0f}")

        # CHARTS

        st.markdown(
            '<div class="section-title">🌐 Platform Performance</div>',
            unsafe_allow_html=True
        )

        platform_data = df.groupby("Platform", as_index=False).agg(
            Reach=("Reach", "sum"),
            Impressions=("Impressions", "sum"),
            Clicks=("Clicks", "sum"),
            Conversions=("Conversions", "sum"),
            Ad_Spend=("Ad Spend", "sum")
        )

        col1, col2 = st.columns(2)

        with col1:

            fig = px.bar(
                platform_data,
                x="Platform",
                y="Reach",
                color="Platform",
                title="Reach by Social Media Platform",
                text_auto=True,
                template="plotly_white"
            )

            fig.update_layout(
                showlegend=False,
                plot_bgcolor="white",
                paper_bgcolor="white",
                margin=dict(l=20, r=20, t=60, b=20)
            )

            st.plotly_chart(fig, use_container_width=True)

        with col2:

            fig = px.pie(
                platform_data,
                names="Platform",
                values="Impressions",
                hole=0.55,
                title="Impressions Distribution",
                template="plotly_white"
            )

            fig.update_layout(
                paper_bgcolor="white",
                margin=dict(l=20, r=20, t=60, b=20)
            )

            st.plotly_chart(fig, use_container_width=True)

        # ENGAGEMENT

        st.markdown(
            '<div class="section-title">💬 Campaign Engagement</div>',
            unsafe_allow_html=True
        )

        engagement_data = df.copy()

        engagement_data["Total Engagement"] = (
            engagement_data["Likes"]
            + engagement_data["Comments"]
            + engagement_data["Shares"]
        )

        fig = px.bar(
            engagement_data,
            x="Campaign Name",
            y="Total Engagement",
            color="Platform",
            title="Engagement by Campaign",
            barmode="group",
            template="plotly_white"
        )

        st.plotly_chart(fig, use_container_width=True)

        # SPENDING

        st.markdown(
            '<div class="section-title">💰 Advertising Investment</div>',
            unsafe_allow_html=True
        )

        fig = px.bar(
            platform_data,
            x="Platform",
            y="Ad_Spend",
            color="Platform",
            title="Advertising Spend by Platform",
            labels={"Ad_Spend": "Advertising Spend (₹)"},
            template="plotly_white"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### 📋 Recent Campaigns")

        st.dataframe(
            df.tail(5),
            use_container_width=True,
            hide_index=True
        )

        st.success(f"Currently tracking {len(df)} campaigns.")


# ---------------- ADD CAMPAIGN ----------------

elif menu == "➕ Add Campaign":

    show_header(
        "Add New Campaign ✨",
        "Enter your campaign information to track performance."
    )

    with st.form("campaign_form"):

        col1, col2 = st.columns(2)

        with col1:

            campaign_id = st.text_input("Campaign ID")
            campaign_name = st.text_input("Campaign Name")

            platform = st.selectbox(
                "Social Media Platform",
                ["Instagram", "Facebook", "YouTube", "LinkedIn", "X"]
            )

            post_date = st.date_input("Post Date", date.today())

            content_type = st.selectbox(
                "Content Type",
                ["Image", "Video", "Reel", "Story", "Carousel"]
            )

        with col2:

            reach = st.number_input("Reach", min_value=0)
            impressions = st.number_input("Impressions", min_value=0)
            likes = st.number_input("Likes", min_value=0)
            comments = st.number_input("Comments", min_value=0)
            shares = st.number_input("Shares", min_value=0)
            clicks = st.number_input("Clicks", min_value=0)
            conversions = st.number_input("Conversions", min_value=0)
            ad_spend = st.number_input("Ad Spend (₹)", min_value=0.0)

        submitted = st.form_submit_button(
            "🚀 Save Campaign",
            use_container_width=True
        )

        if submitted:

            if not campaign_id.strip() or not campaign_name.strip():

                st.error("Please enter Campaign ID and Campaign Name.")

            elif campaign_id.strip() in st.session_state.campaigns[
                "Campaign ID"
            ].values:

                st.error("Campaign ID already exists.")

            else:

                new_campaign = {
                    "Campaign ID": campaign_id.strip(),
                    "Campaign Name": campaign_name.strip(),
                    "Platform": platform,
                    "Post Date": post_date,
                    "Content Type": content_type,
                    "Reach": reach,
                    "Impressions": impressions,
                    "Likes": likes,
                    "Comments": comments,
                    "Shares": shares,
                    "Clicks": clicks,
                    "Conversions": conversions,
                    "Ad Spend": ad_spend
                }

                st.session_state.campaigns = pd.concat(
                    [
                        st.session_state.campaigns,
                        pd.DataFrame([new_campaign])
                    ],
                    ignore_index=True
                )

                st.success("Campaign saved successfully!")
                st.rerun()


# ---------------- CAMPAIGN RECORDS ----------------

elif menu == "📋 Campaign Records":

    show_header(
        "Campaign Records 📋",
        "View, manage and download your campaign information."
    )

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇ Download CSV Report",
        data=csv,
        file_name="CreatorLens_Report.csv",
        mime="text/csv"
    )

    if st.button("🗑 Clear All Campaigns"):

        st.session_state.campaigns = pd.DataFrame(
            columns=sample_data[0].keys()
        )

        st.rerun()


# ---------------- PLATFORM ANALYSIS ----------------

elif menu == "📱 Platform Analysis":

    show_header(
        "Platform Analytics 📱",
        "Compare the performance of individual social media platforms."
    )

    if df.empty:

        st.info("No campaign data available.")

    else:

        selected_platform = st.selectbox(
            "Choose Platform",
            df["Platform"].unique()
        )

        filtered = df[
            df["Platform"] == selected_platform
        ].copy()

        filtered["Engagement"] = (
            filtered["Likes"]
            + filtered["Comments"]
            + filtered["Shares"]
        )

        filtered["Engagement Rate (%)"] = np.where(
            filtered["Reach"] > 0,
            filtered["Engagement"] / filtered["Reach"] * 100,
            0
        )

        filtered["CTR (%)"] = np.where(
            filtered["Impressions"] > 0,
            filtered["Clicks"] / filtered["Impressions"] * 100,
            0
        )

        a, b, c = st.columns(3)

        a.metric("Total Reach", f"{filtered['Reach'].sum():,}")

        b.metric(
            "Total Engagement",
            f"{filtered['Engagement'].sum():,}"
        )

        c.metric(
            "Total Ad Spend",
            f"₹{filtered['Ad Spend'].sum():,.0f}"
        )

        fig = px.bar(
            filtered,
            x="Campaign Name",
            y="Engagement Rate (%)",
            color="Campaign Name",
            title=f"{selected_platform} Engagement Rate",
            template="plotly_white"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Detailed Performance")

        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True
        )


# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center;color:#8490a8;padding:15px;">
        <b>CreatorLens</b> | Social Media Campaign Analytics<br>
        Built with Python, Pandas, NumPy, Plotly & Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
