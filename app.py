import streamlit as st
import pandas as pd
import plotly.express as px
import textwrap
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score 

#halaman
st.set_page_config(
    page_title="Dashboard IKM Salatiga",
    page_icon="📊",
    layout="wide"
)

#membaca dataset
df = pd.read_excel(
    "data/Industri Kecil Menengah Kota Salatiga.xlsx"
)

#membaca data hasil clustering
df_cluster = pd.read_csv(
    "data/hasil_clustering.csv"
)

#css
st.markdown("""
<style>

.stApp {
    background-color: #F4F7FB;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stSidebar"] {
    background-color: #142D4E;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span {
    color: white !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] div {
    color: #142D4E !important;
}

h1, h2, h3 {
    color: #142D4E;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #E1E8F0;
    box-shadow: 0 2px 8px rgba(20,45,78,0.05);
}

hr {
    border-color: #DCE4EF;
}

</style>
""", unsafe_allow_html=True)

#header dashboard
header = """
<div style="background: linear-gradient(120deg, #142D4E, #245789); padding: 25px 30px; border-radius: 15px; margin-bottom: 25px;">
<p style="color: #B9D8F5; font-size: 14px; margin: 0 0 5px 0;">
INTERACTIVE DASHBOARD
</p>
<h1 style="color: white; font-size: 32px; margin: 0; padding: 0; line-height: 1.2;">
ECONOMIC & INDUSTRIAL ANALYSIS
</h1>
<p style="color: #E3EDF8; font-size: 16px; margin: 5px 0 0 0;">
Analisis dan Pemetaan Karakteristik Industri Kecil Menengah Kota Salatiga Tahun 2021–2026
</p>
</div>
"""

st.markdown(
    textwrap.dedent(header),
    unsafe_allow_html=True
)

#sidebar navigasi
st.sidebar.title("MENU DASHBOARD")

halaman = st.sidebar.radio(
    "Pilih Halaman",
    [
        "Overview",
        "Exploratory Data Analysis",
        "K-Means Clustering" 
    ]
)

st.sidebar.markdown("---")

st.sidebar.title("FILTER DATA")

tahun = st.sidebar.selectbox(
    "Pilih Tahun",
    sorted(df["Tahun"].unique()),
    index=len(df["Tahun"].unique()) - 1
)

data = df[df["Tahun"] == tahun]

#bagian overview
if halaman == "Overview":

    st.subheader("Ringkasan Kondisi Industri")

    st.caption(f"Data Industri Kecil Menengah Kota Salatiga Tahun {tahun}")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "🏭 Jumlah Unit Usaha",
        f"{data['Unit_Usaha'].sum():,.0f}"
    )

    col2.metric(
        "👥 Jumlah Tenaga Kerja",
        f"{data['Tenaga_Kerja'].sum():,.0f}"
    )

    col3.metric(
        "💰 Total Investasi",
        f"{data['Investasi (juta rupiah)'].sum():,.0f}"
    )

    st.markdown("---")

    st.subheader("Gambaran Umum IKM")

    col1, col2 = st.columns(2)

    with col1:

        fig1 = px.bar(
            data,
            x="Kecamatan",
            y="Unit_Usaha",
            color="Kecamatan",
            title="Jumlah Unit Usaha Berdasarkan Kecamatan",
            template="plotly_white"
        )

        st.plotly_chart(fig1, use_container_width=True)

    with col2:

        fig2 = px.bar(
            data,
            x="Kecamatan",
            y="Tenaga_Kerja",
            color="Kecamatan",
            title="Jumlah Tenaga Kerja Berdasarkan Kecamatan",
            template="plotly_white"
        )

        st.plotly_chart(fig2, use_container_width=True)

#bagian EDA
elif halaman == "Exploratory Data Analysis":

    st.subheader("Exploratory Data Analysis (EDA)")
    st.caption("Analisis perkembangan Industri Kecil Menengah Kota Salatiga")

    #mengelompokkan data berdasarkan tahun
    tren = df.groupby("Tahun").agg({
        "Unit_Usaha": "sum",
        "Tenaga_Kerja": "sum",
        "Investasi (juta rupiah)": "sum"
    }).reset_index()

    #filter tahun
    st.markdown("### Perkembangan IKM Tahun 2021–2026")

    #grafik unit usaha
    fig1 = px.line(
        tren,
        x="Tahun",
        y="Unit_Usaha",
        markers=True,
        title="Perkembangan Jumlah Unit Usaha",
        template="plotly_white"
    )

    fig1.update_traces(line=dict(color="#245789", width=3))
    fig1.update_yaxes(rangemode='tozero')

    st.plotly_chart(fig1, use_container_width=True)

    #grafik tenaga kerja
    fig2 = px.line(
        tren,
        x="Tahun",
        y="Tenaga_Kerja",
        markers=True,
        title="Perkembangan Jumlah Tenaga Kerja",
        template="plotly_white"
    )

    fig2.update_traces(line=dict(color="#16A085", width=3))
    fig2.update_yaxes(rangemode='tozero')
    st.plotly_chart(fig2, use_container_width=True)

    #grafik investasi
    fig3 = px.line(
        tren,
        x="Tahun",
        y="Investasi (juta rupiah)",
        markers=True,
        title="Perkembangan Total Investasi",
        template="plotly_white"
    )

    fig3.update_traces(line=dict(color="#E67E22", width=3))
    fig3.update_yaxes(rangemode='tozero')
    st.plotly_chart(fig3, use_container_width=True)

    st.markdown("---")

    #perbandingan berdasarkan kecamatan
    st.markdown("### Perbandingan IKM Berdasarkan Kecamatan")

    col1, col2 = st.columns(2)

    with col1:

        fig4 = px.bar(
            data,
            x="Kecamatan",
            y="Unit_Usaha",
            color="Kecamatan",
            title=f"Jumlah Unit Usaha Tahun {tahun}",
            template="plotly_white"
        )

        st.plotly_chart(fig4, use_container_width=True)

    with col2:

        fig5 = px.bar(
            data,
            x="Kecamatan",
            y="Tenaga_Kerja",
            color="Kecamatan",
            title=f"Jumlah Tenaga Kerja Tahun {tahun}",
            template="plotly_white"
        )

        st.plotly_chart(fig5, use_container_width=True)

    #tabel data
    st.markdown("---")
    st.markdown("### Tabel Data Industri Kecil Menengah")

    st.dataframe(
        data,
        use_container_width=True,
        hide_index=True
    )

#bagian k-means cluster 
elif halaman == "K-Means Clustering":

    st.subheader("Hasil K-Means Clustering")

    st.caption(
        "Hasil pengelompokan karakteristik IKM "
        "Kota Salatiga Tahun 2021–2026"
    )

    #filter berdasarkan tahun
    data_cluster_tahun = df_cluster[
        df_cluster["Tahun"] == tahun
    ].copy()

    #ringkasan hasil clustering
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Jumlah Cluster", 3)

    with col2:
        st.metric(
            "Jumlah Kecamatan",
            data_cluster_tahun["Kecamatan"].nunique()
        )

    with col3:
        st.metric(
            "Jumlah Data",
            len(data_cluster_tahun)
        )

    st.markdown("---")

    #visualisasi hasil clustering
    st.markdown("### Visualisasi Hasil Clustering")

    fig_cluster = px.scatter(
        data_cluster_tahun,
        x="Unit_Usaha",
        y="Tenaga_Kerja",
        color="Cluster",
        hover_name="Kecamatan",
        title="Pengelompokan IKM Berdasarkan Unit Usaha dan Tenaga Kerja",
        template="plotly_white",
        color_continuous_scale="Viridis"
    )

    st.plotly_chart(
        fig_cluster,
        use_container_width=True
    )

    #tabel hasil clustering
    st.markdown("---")
    st.markdown("### Tabel Hasil Pengelompokan")

    st.dataframe(
        data_cluster_tahun,
        use_container_width=True,
        hide_index=True
    )
