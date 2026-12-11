
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import date

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="CreatorLens - Social Media Campaign Performance",
    page_icon="📊",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #f4f6fb;
}
.main-title {
    font-size: 36px;
    font-weight: bold;
    color: #273469;
}
.subtitle {
    color: #65708a;
    font-size: 16px;
}
.metric-card {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e4e8f0;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SAMPLE DATA ----------------

sample_data = [
    {
        "Campaign ID": "C001",
        "Campaign Name": "Summer Sale",
        "Platform": "Instagram",
        "Post ID": "IG101",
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
        "Post ID": "FB102",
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
        "Post ID": "YT103",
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

# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">📊 CreatorLens</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Social Media Campaign Performance Analytics</div>',
    unsafe_allow_html=True
)

st.divider()

# ---------------- SIDEBAR ----------------

st.sidebar.title("🎯 CreatorLens")
st.sidebar.caption("Campaign Management System")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Add Campaign",
        "Campaign Records",
        "Platform Analysis"
    ]
)

df = st.session_state.campaigns.copy()

# ---------------- ADD CAMPAIGN ----------------

if menu == "Add Campaign":

    st.header("➕ Add New Campaign")
    st.write("Enter your social media campaign details.")

    with st.form("campaign_form"):

        col1, col2 = st.columns(2)

        with col1:
            campaign_id = st.text_input("Campaign ID")
            campaign_name = st.text_input("Campaign Name")

            platform = st.selectbox(
                "Platform",
                ["Instagram", "Facebook", "YouTube", "LinkedIn", "X"]
            )

            post_id = st.text_input("Post ID")

            post_date = st.date_input(
                "Post Date",
                value=date.today()
            )

            content_type = st.selectbox(
                "Content Type",
                ["Image", "Video", "Reel", "Story", "Carousel"]
            )

        with col2:
            reach = st.number_input("Reach", min_value=0, step=100)
            impressions = st.number_input(
                "Impressions", min_value=0, step=100
            )
            likes = st.number_input("Likes", min_value=0, step=10)
            comments = st.number_input("Comments", min_value=0, step=10)
            shares = st.number_input("Shares", min_value=0, step=10)
            clicks = st.number_input("Clicks", min_value=0, step=10)
            conversions = st.number_input(
                "Conversions", min_value=0, step=1
            )
            ad_spend = st.number_input(
                "Advertising Spend (₹)",
                min_value=0.0,
                step=100.0
            )

        submitted = st.form_submit_button(
            "➕ Save Campaign",
            use_container_width=True
        )

        if submitted:

            if not campaign_id.strip() or not campaign_name.strip():
                st.error("Please enter Campaign ID and Campaign Name.")

            elif campaign_id in st.session_state.campaigns[
                "Campaign ID"
            ].values:
                st.error("Campaign ID already exists.")

            else:
                new_campaign = {
                    "Campaign ID": campaign_id.strip(),
                    "Campaign Name": campaign_name.strip(),
                    "Platform": platform,
                    "Post ID": post_id.strip(),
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

                st.success("Campaign added successfully!")
                st.rerun()

# ---------------- CAMPAIGN RECORDS ----------------

elif menu == "Campaign Records":

    st.header("📋 Campaign Records")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇ Download Campaign Data",
        data=csv,
        file_name="creatorlens_campaigns.csv",
        mime="text/csv"
    )

    if st.button("Clear All Campaign Records"):
        st.session_state.campaigns = pd.DataFrame(
            columns=sample_data[0].keys()
        )
        st.rerun()

# ---------------- DASHBOARD ----------------

elif menu == "Dashboard":

    st.header("📈 Campaign Overview")

    if df.empty:
        st.info("Add campaign records to view analytics.")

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

        conversion_rate = (
            total_conversions / total_clicks * 100
            if total_clicks else 0
        )

        # KPI Cards
        c1, c2, c3 = st.columns(3)

        c1.metric("Total Reach", f"{total_reach:,.0f}")
        c2.metric("Total Impressions", f"{total_impressions:,.0f}")
        c3.metric("Engagement Rate", f"{engagement_rate:.2f}%")

        c4, c5, c6 = st.columns(3)

        c4.metric("Total Clicks", f"{total_clicks:,.0f}")
        c5.metric("Conversions", f"{total_conversions:,.0f}")
        c6.metric("Ad Spend", f"₹{total_spend:,.2f}")

        st.divider()

        # Platform performance
        st.subheader("🌐 Platform Performance")

        platform_data = df.groupby("Platform", as_index=False).agg(
            Reach=("Reach", "sum"),
            Impressions=("Impressions", "sum"),
            Clicks=("Clicks", "sum"),
            Conversions=("Conversions", "sum")
        )

        col1, col2 = st.columns(2)

        with col1:
            fig = px.bar(
                platform_data,
                x="Platform",
                y="Reach",
                color="Platform",
                title="Reach by Platform",
                text_auto=True
            )
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            fig = px.pie(
                platform_data,
                names="Platform",
                values="Impressions",
                title="Impressions Distribution",
                hole=0.45
            )
            st.plotly_chart(fig, use_container_width=True)

        # Engagement analysis
        st.subheader("💬 Engagement Analysis")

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
            title="Campaign-wise Engagement",
            barmode="group"
        )

        st.plotly_chart(fig, use_container_width=True)

        # Advertising expenditure
        st.subheader("💰 Advertising Expenditure")

        spend_data = df.groupby(
            "Platform", as_index=False
        )["Ad Spend"].sum()

        fig = px.bar(
            spend_data,
            x="Platform",
            y="Ad Spend",
            color="Platform",
            title="Advertising Spend by Platform"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.metric("Overall Conversion Rate", f"{conversion_rate:.2f}%")

# ---------------- PLATFORM ANALYSIS ----------------

elif menu == "Platform Analysis":

    st.header("🔍 Platform-wise Analysis")

    if df.empty:
        st.info("No campaign data available.")

    else:

        selected_platform = st.selectbox(
            "Select Platform",
            df["Platform"].unique()
        )

        filtered = df[
            df["Platform"] == selected_platform
        ].copy()

        st.subheader(f"{selected_platform} Performance")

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

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Reach",
            f"{filtered['Reach'].sum():,.0f}"
        )

        col2.metric(
            "Engagement",
            f"{filtered['Engagement'].sum():,.0f}"
        )

        col3.metric(
            "Ad Spend",
            f"₹{filtered['Ad Spend'].sum():,.2f}"
        )

        st.subheader("Campaign Details")

        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True
        )

        fig = px.bar(
            filtered,
            x="Campaign Name",
            y="Engagement Rate (%)",
            color="Campaign Name",
            title="Engagement Rate by Campaign"
        )

        st.plotly_chart(fig, use_container_width=True)

# ---------------- FOOTER ----------------

st.sidebar.divider()
st.sidebar.caption("CreatorLens Analytics | 2026")
st.sidebar.caption("Powered by 71 & 86 & 96 & 101 & 111")

