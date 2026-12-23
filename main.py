
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Amazon Bestseller Analytics",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. CUSTOM STYLING
# =====================================================

st.markdown("""
<style>
    .block-container {
        padding-top: 5rem;
        padding-bottom: 3rem;
    }

    [data-testid="stMetric"] {
        background-color: rgba(128, 128, 128, 0.08);
        padding: 18px;
        border-radius: 12px;
        border: 1px solid rgba(128,128,128,0.15);
    }

    h1 {
        font-weight: 750;
    }

    h2, h3 {
        font-weight: 650;
    }

    .subtitle {
        color: #888888;
        font-size: 15px;
    }
</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. LOAD AND PREPARE DATA
# =====================================================

@st.cache_data
def load_data():

    df = pd.read_csv("Bookseller.csv")

    required_columns = [
        "Name",
        "Author",
        "User Rating",
        "Reviews",
        "Price",
        "Year",
        "Genre"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Clean text columns
    for col in ["Name", "Author", "Genre"]:
        df[col] = df[col].astype("string").str.strip()

    # Convert numeric columns
    for col in ["User Rating", "Reviews", "Price", "Year"]:
        df[col] = pd.to_numeric(
            df[col].astype("string").str.replace(",", "", regex=False),
            errors="coerce"
        )

    df = df.dropna(subset=required_columns)

    df["Year"] = df["Year"].astype(int)
    df["Reviews"] = df["Reviews"].astype(int)
    df["Price"] = df["Price"].astype(float)
    df["User Rating"] = df["User Rating"].astype(float)

    return df


try:
    df = load_data()

except Exception as e:
    st.error(f"Unable to load dataset: {e}")
    st.stop()


# =====================================================
# 4. SIDEBAR FILTERS
# =====================================================

st.sidebar.title("Analytics 📚")
st.sidebar.caption("Analysis of Amazon Top 50 bestselling books")

st.sidebar.divider()

st.sidebar.subheader("Filters")

years = sorted(df["Year"].unique())

year_range = st.sidebar.slider(
    "Select year range",
    min_value=int(min(years)),
    max_value=int(max(years)),
    value=(int(min(years)), int(max(years)))
)

all_genres = sorted(df["Genre"].dropna().unique())

selected_genres = st.sidebar.multiselect(
    "Select genre",
    options=all_genres,
    default=all_genres
)

# Apply filters
filtered = df[
    df["Year"].between(*year_range)
    & df["Genre"].isin(selected_genres)
].copy()

if filtered.empty:
    st.warning("No records found for the selected filters.")
    st.stop()

st.sidebar.divider()

st.sidebar.caption(
    f"Showing {len(filtered):,} of {len(df):,} records"
)


# HEADER
st.title("📚 Amazon Bestseller Analytics")


st.markdown(
    'An exploratory analysis of Amazon Top 50 bestselling books '
    'from 2009 to 2019.'


)

st.divider()



# KPI METRICS


st.subheader("Key Performance Indicators")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Records",
    f"{len(filtered):,}"
)

c2.metric(
    "Unique Books",
    f"{filtered['Name'].nunique():,}"
)

c3.metric(
    "Average Rating",
    f"{filtered['User Rating'].mean():.2f}/5"
)

c4.metric(
    "Average Price",
    f"{filtered['Price'].mean():.2f}"
)

st.caption(
    "KPIs reflect the currently selected filters. "
    "Price is shown in the dataset's original currency."
)

st.divider()



#  TABS

tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Overview",
    "🔥 Genre Analysis",
    "📖 Books & Authors",
    "🔍 Dataset Explorer"
])



# OVERVIEW

with tab1:

    st.header("Bestseller Trends")

    col1, col2 = st.columns(2)

    # Yearly rating trend
    yearly_rating = (
        filtered.groupby("Year")["User Rating"]
        .mean()
        .reset_index()
    )

    with col1:

        fig = px.line(
            yearly_rating,
            x="Year",
            y="User Rating",
            markers=True,
            title="Average User Rating by Year",
            template="plotly_white",

        )

        fig.update_traces(line=dict(width=3))

        fig.update_layout(
            yaxis_title="Average Rating",
            xaxis_title="Year",
            hovermode="x unified"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Reviews by year
    yearly_reviews = (
        filtered.groupby("Year")["Reviews"]
        .sum()
        .reset_index()
    )

    with col2:

        fig = px.bar(
            yearly_reviews,
            x="Year",
            y="Reviews",
            title="Total Reviews by Year",
            template="plotly_white"
        )

        fig.update_layout(
            yaxis_title="Total Reviews",
            xaxis_title="Year"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Price distribution
    st.subheader("Book Price Distribution")

    fig = px.histogram(
        filtered,
        x="Price",
        nbins=25,
        title="Distribution of Book Prices",
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Rating vs Reviews
    st.subheader("Rating vs Review Count")

    fig = px.scatter(
        filtered,
        x="Reviews",
        y="User Rating",
        color="Genre",
        hover_name="Name",
        hover_data=["Author", "Price", "Year"],
        title="Do More Reviews Mean Higher Ratings?",
        template="plotly_white"
    )

    fig.update_layout(
        xaxis_title="Number of Reviews",
        yaxis_title="User Rating"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )



# GENRE ANALYSIS AND HEATMAP


with tab2:

    st.header("Genre Performance Analysis")

    st.markdown(
        "Explore how book genres performed across different years."
    )

    # Genre comparison
    genre_stats = (
        filtered.groupby("Genre")
        .agg(
            Average_Rating=("User Rating", "mean"),
            Average_Price=("Price", "mean"),
            Total_Reviews=("Reviews", "sum"),
            Book_Entries=("Name", "count"),
            Unique_Books=("Name", "nunique")
        )
        .reset_index()
        .round(2)
    )

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            genre_stats,
            x="Genre",
            y="Average_Rating",
            color="Genre",
            text_auto=".2f",
            title="Average Rating by Genre",
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        fig = px.bar(
            genre_stats,
            x="Genre",
            y="Book_Entries",
            color="Genre",
            text_auto=True,
            title="Book Entries by Genre",
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()


    # IMPROVED HEATMAP

    st.subheader("Genre Distribution Across Years")

    st.markdown(
        """
        This heatmap helps identify how the composition of
        Amazon's bestseller list changes over time.
        """
    )

    heatmap_metric = st.radio(
        "Choose what you want to analyze:",
        options=[
            "Number of Book Entries",
            "Average User Rating"
        ],
        horizontal=True
    )

    if heatmap_metric == "Number of Book Entries":

        heatmap_data = filtered.pivot_table(
            index="Genre",
            columns="Year",
            values="Name",
            aggfunc="count",
            fill_value=0
        )

        color_title = "Number of Book Entries"
        color_scale = "Blues"
        text_format = ".0f"

    else:

        heatmap_data = filtered.pivot_table(
            index="Genre",
            columns="Year",
            values="User Rating",
            aggfunc="mean"
        )

        color_title = "Average User Rating"
        color_scale = "RdYlGn"
        text_format = ".2f"

    # Build interactive heatmap
    fig = go.Figure(
        data=go.Heatmap(
            z=heatmap_data.values,
            x=heatmap_data.columns.astype(str),
            y=heatmap_data.index,
            colorscale=color_scale,
            colorbar=dict(
                title=color_title
            ),
            text=[
                [
                    (
                        format(value, text_format)
                        if pd.notna(value)
                        else ""
                    )
                    for value in row
                ]
                for row in heatmap_data.values
            ],
            hovertemplate=(
                "Genre: %{y}<br>"
                "Year: %{x}<br>"
                + color_title + ": %{z:.2f}"
                + "<extra></extra>"
            )
        )
    )

    fig.update_layout(
        title=f"{color_title} by Genre and Year",
        xaxis_title="Year",
        yaxis_title="Genre",
        template="plotly_white",
        height=450
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    if heatmap_metric == "Number of Book Entries":

        st.info(
            "Darker cells indicate more entries of that genre "
            "in the bestseller dataset."
        )

    else:

        st.info(
            "Higher values indicate a higher average user rating. "
            "Blank cells indicate no observations for that genre-year."
        )

    # Detailed genre table
    st.subheader("Detailed Genre Statistics")

    st.dataframe(
        genre_stats,
        use_container_width=True,
        hide_index=True
    )



# BOOK AND AUTHOR ANALYSIS


with tab3:

    st.header("Book & Author Rankings")

    col1, col2 = st.columns(2)

    # Most frequently appearing books
    with col1:

        top_books = (
            filtered["Name"]
            .value_counts()
            .head(10)
            .reset_index()
        )

        top_books.columns = [
            "Book",
            "Appearances"
        ]

        fig = px.bar(
            top_books.sort_values("Appearances"),
            x="Appearances",
            y="Book",
            orientation="h",
            title="Top 10 Recurring Books",
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Most frequent authors
    with col2:

        top_authors = (
            filtered["Author"]
            .value_counts()
            .head(10)
            .reset_index()
        )

        top_authors.columns = [
            "Author",
            "Book Entries"
        ]

        fig = px.bar(
            top_authors.sort_values("Book Entries"),
            x="Book Entries",
            y="Author",
            orientation="h",
            title="Top 10 Authors",
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

   

   

   



# TAB 4: DATASET EXPLORER


with tab4:

    st.header("Explore the Dataset")

    search_term = st.text_input(
        "Search by book title or author"
    )

    explore_df = filtered.copy()

    if search_term:

        mask = (
            explore_df["Name"].str.contains(
                search_term,
                case=False,
                na=False
            )
            |
            explore_df["Author"].str.contains(
                search_term,
                case=False,
                na=False
            )
        )

        explore_df = explore_df[mask]

    st.write(
        f"Found {len(explore_df):,} matching records."
    )

    st.dataframe(
        explore_df,
        use_container_width=True,
        hide_index=True
    )

    # Download filtered dataset
    csv = explore_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Filtered Dataset",
        data=csv,
        file_name="amazon_books_filtered.csv",
        mime="text/csv"
    )



# 8. FOOTER


st.divider()

st.caption(
    "Amazon Bestseller Analytics | "
    "Built with Python, Pandas, Streamlit and Plotly"
)
