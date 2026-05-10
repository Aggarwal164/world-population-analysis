import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import os

st.set_page_config(page_title="World Population Analysis", layout="wide")

# Custom CSS for professional look
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🌍 World Population Analytics Dashboard")

# Load Data
DATA_PATH = "Data/world_population_cleaned.csv"

if os.path.exists(DATA_PATH):
    df = pd.read_csv(DATA_PATH)

    # Clean numeric columns
    cols_to_fix = ['2022_population', '2020_population', '2015_population', '2010_population', '2000_population', '1990_population', '1980_population', '1970_population']
    for col in cols_to_fix:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col].astype(str).str.replace(",", ""), errors="coerce")

    # --- SIDEBAR FILTERS ---
    st.sidebar.header("🔍 Advanced Filters")

    if 'continent' in df.columns:
        continents = df['continent'].unique().tolist()
        selected_continents = st.sidebar.multiselect("Select Continent", continents, default=continents)
        df_filtered = df[df['continent'].isin(selected_continents)]
    else:
        df_filtered = df.copy()

    if 'country/territory' in df.columns:
        search_query = st.sidebar.text_input("Search Country")
        if search_query:
            df_filtered = df_filtered[df_filtered['country/territory'].str.contains(search_query, case=False)]

    # --- KPI SECTION ---
    st.subheader("📈 Key Global Metrics")
    pop_col = "2022_population"

    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    with kpi1:
        st.metric("Total Countries", len(df_filtered))
    with kpi2:
        st.metric("Total Population", f"{df_filtered[pop_col].sum():,.0f}")
    with kpi3:
        st.metric("Avg Population", f"{df_filtered[pop_col].mean():,.0f}")
    with kpi4:
        st.metric("Max Population", f"{df_filtered[pop_col].max():,.0f}")

    # --- ANALYSIS TABS ---
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Distribution", "📈 Trends & Growth", "🌡️ Density & Correlation", "📋 Raw Data"])

    with tab1:
        st.subheader("Population Distribution Analysis")
        col_left, col_right = st.columns(2)

        with col_left:
            st.write("**Continent-wise Population Share**")
            if 'continent' in df_filtered.columns:
                continent_pop = df_filtered.groupby('continent')[pop_col].sum().reset_index()
                fig_pie = px.pie(continent_pop, values=pop_col, names='continent',
                                 title="Population Share by Continent",
                                 hole=0.4, color_discrete_sequence=px.colors.sequential.RdBu)
                st.plotly_chart(fig_pie, use_container_width=True)

        with col_right:
            st.write("**Top 10 Most Populated Countries**")
            top_10 = df_filtered.nlargest(10, pop_col)
            fig_bar = px.bar(top_10, x='country/territory', y=pop_col,
                             labels={pop_col: 'Population (2022)', 'country/territory': 'Country'},
                             color=pop_col, color_continuous_scale='Viridis')
            st.plotly_chart(fig_bar, use_container_width=True)

    with tab2:
        st.subheader("Population Growth Trends")

        # Trend Analysis
        years = ['1970_population', '1980_population', '1990_population', '2000_population', '2010_population', '2015_population', '2020_population', '2022_population']
        available_years = [y for y in years if y in df_filtered.columns]

        if available_years:
            selected_countries = st.multiselect("Select Countries to Compare Trends",
                                              df_filtered['country/territory'].unique(),
                                              default=df_filtered.nlargest(3, pop_col)['country/territory'].tolist())

            if selected_countries:
                trend_df = df_filtered[df_filtered['country/territory'].isin(selected_countries)][available_years + ['country/territory']]
                trend_df = trend_df.set_index('country/territory').T
                trend_df.index = [y.split('_')[0] for y in trend_df.index]

                fig_trend = px.line(trend_df, markers=True, title="Population Growth Over Time")
                st.plotly_chart(fig_trend, use_container_width=True)

        st.write("**Growth Rate Comparison (Top vs Bottom)**")
        if 'growth_rate' in df_filtered.columns:
            growth_top = df_filtered.nlargest(5, 'growth_rate')[['country/territory', 'growth_rate']]
            growth_bottom = df_filtered.nsmallest(5, 'growth_rate')[['country/territory', 'growth_rate']]

            col_g1, col_g2 = st.columns(2)
            with col_g1:
                st.write("🚀 Fastest Growing")
                st.table(growth_top)
            with col_g2:
                st.write("📉 Slowest Growing")
                st.table(growth_bottom)

    with tab3:
        st.subheader("Density & Correlation Analysis")

        col_h1, col_h2 = st.columns(2)

        with col_h1:
            st.write("**Population Density vs Area**")
            if 'density_(per_km²)' in df_filtered.columns and 'area_(km²)' in df_filtered.columns:
                fig_scatter = px.scatter(df_filtered, x='area_(km²)', y='density_(per_km²)',
                                        size=pop_col, color='continent',
                                        hover_name='country/territory',
                                        log_x=True, log_y=True,
                                        title="Area vs Density (Log Scale)")
                st.plotly_chart(fig_scatter, use_container_width=True)

        with col_h2:
            st.write("**Feature Correlation Heatmap**")
            corr_cols = [col for col in ['area_(km²)', 'density_(per_km²)', 'growth_rate', 'world_population_percentage'] + available_years if col in df_filtered.columns]
            if corr_cols:
                corr_matrix = df_filtered[corr_cols].corr()
                fig_heat = px.imshow(corr_matrix, text_auto=True, aspect="auto",
                                    color_continuous_scale='RdBu_r',
                                    title="Population Metric Correlations")
                st.plotly_chart(fig_heat, use_container_width=True)

    with tab4:
        st.subheader("Detailed Population Data")
        st.dataframe(df_filtered, use_container_width=True)

else:
    st.error("Cleaned data not found. Please run the data cleaning script first.")
