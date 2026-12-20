
import streamlit as st
import pandas as pd
import plotly.express as px
from db_helper import DB


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="SkyTrack | Flight Analytics",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

db = DB()


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0B1220;
    color: #E2E8F0;
}

[data-testid="stSidebar"] {
    background-color: #101B2D;
}

.hero {
    background: linear-gradient(120deg, #101B2D, #193B65);
    padding: 35px;
    border-radius: 16px;
    border: 1px solid #26364D;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 38px;
    margin-bottom: 10px;
}

.hero p {
    color: #CBD5E1;
    font-size: 16px;
}

.section-description {
    color: #94A3B8;
    font-size: 14px;
}

div[data-testid="stMetric"] {
    background-color: #142238;
    border: 1px solid #26364D;
    padding: 18px;
    border-radius: 12px;
}

div[data-testid="stMetricLabel"] {
    color: #94A3B8;
}

div[data-testid="stMetricValue"] {
    color: #F8FAFC;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# PLOTLY CHART THEME
# ==========================================

chart_layout = dict(
    paper_bgcolor="#0B1220",
    plot_bgcolor="#0B1220",

    font=dict(
        color="#E2E8F0",
        family="Arial"
    ),

    title_font=dict(
        size=18,
        color="#FFFFFF"
    ),

    xaxis=dict(
        gridcolor="#26364D",
        zerolinecolor="#26364D"
    ),

    yaxis=dict(
        gridcolor="#26364D",
        zerolinecolor="#26364D"
    ),

    margin=dict(
        l=20,
        r=20,
        t=65,
        b=25
    ),

    hoverlabel=dict(
        bgcolor="#193B65",
        font_color="white"
    )
)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("✈️ SkyTrack")
st.sidebar.caption("Flight Analytics Platform")

st.sidebar.divider()

user_option = st.sidebar.radio(
    "NAVIGATION",
    ["Home", "Check Flights", "Analytics"]
)

st.sidebar.divider()

st.sidebar.caption("Explore. Analyze. Discover.")
st.sidebar.caption("Developed with ❤️ using Streamlit")


# ==========================================
# HOME PAGE
# ==========================================

if user_option == "Home":

    # Hero section

    st.markdown("""
    <div class="hero">
        <h1>✈️ Welcome to SkyTrack</h1>
        <p>
            Your intelligent flight analytics platform.
            Discover airlines, explore routes and uncover
            insights from flight data.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Platform Overview")

    st.markdown(
        '<p class="section-description">'
        'Get an overview of the flight dataset and explore '
        'important aviation statistics.'
        '</p>',
        unsafe_allow_html=True
    )

    st.divider()

    # Fetch dataset information

    airline, frequency = db.fetch_airline_freq()
    city = db.fetch_city_names()

    total_airlines = len(airline)
    total_cities = len(city)
    total_flights = sum(frequency)

    # KPI metrics

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Flights",
        f"{total_flights:,}"
    )

    col2.metric(
        "Total Airlines",
        total_airlines
    )

    col3.metric(
        "Total Cities",
        total_cities
    )

    st.divider()

    # Quick navigation section

    st.subheader("Explore SkyTrack")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 🔍 Check Flights")

        st.write(
            "Search flights between different cities, "
            "compare airlines and explore ticket prices."
        )

        if st.button("Explore Flights", use_container_width=True):
            st.session_state["navigation"] = "Check Flights"
            st.rerun()

    with col2:

        st.markdown("### Analytics")

        st.write(
            "Explore airline distribution, airport activity "
            "and average flight pricing trends."
        )

        if st.button("View Analytics", use_container_width=True):
            st.session_state["navigation"] = "Analytics"
            st.rerun()


# ==========================================
# CHECK FLIGHTS PAGE
# ==========================================

elif user_option == "Check Flights":

    st.title("🔍 Check Flights")

    st.markdown(
        '<p class="section-description">'
        'Find available flights between your selected cities.'
        '</p>',
        unsafe_allow_html=True
    )

    st.divider()

    city = sorted(db.fetch_city_names())

    # Flight search form

    with st.form("flight_search_form"):

        col1, col2 = st.columns(2)

        with col1:
            source = st.selectbox(
                "Source City",
                city
            )

        with col2:
            destination = st.selectbox(
                "Destination City",
                city
            )

        search = st.form_submit_button(
            "🔍 Search Flights",
            use_container_width=True
        )

    # Fetch flight results

    if search:

        if source == destination:

            st.warning("Source and destination cities cannot be the same.")

            st.session_state.pop("flight_results", None)

        else:

            results = db.fetch_all_flights(source, destination)

            columns = [
                'airline',
                'flight',
                'source_city',
                'departure_time',
                'arrival_time',
                'destination_city',
                'duration',
                'price'
            ]

            df = pd.DataFrame(results, columns=columns)

            df["price"] = pd.to_numeric(
                df["price"],
                errors="coerce"
            )

            st.session_state["flight_results"] = df
            st.session_state["search_source"] = source
            st.session_state["search_destination"] = destination

    # Display saved results

    if "flight_results" in st.session_state:

        df = st.session_state["flight_results"]

        source = st.session_state["search_source"]
        destination = st.session_state["search_destination"]

        if df.empty:

            st.warning(
                f"No flights found from {source} to {destination}."
            )

        else:

            st.divider()

            st.subheader("Flight Overview")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Flights",
                len(df)
            )

            col2.metric(
                "Source",
                source
            )

            col3.metric(
                "Destination",
                destination
            )

            st.divider()

            # Filtering and sorting

            st.subheader("Available Flights")

            col1, col2 = st.columns(2)

            with col1:

                airlines = [
                    "All Airlines"
                ] + sorted(df["airline"].dropna().unique().tolist())

                selected_airline = st.selectbox(
                    "Filter by Airline",
                    airlines
                )

            with col2:

                sort_option = st.selectbox(
                    "Sort by Price",
                    [
                        "Default",
                        "Lowest to Highest",
                        "Highest to Lowest"
                    ]
                )

            filtered_df = df.copy()

            if selected_airline != "All Airlines":

                filtered_df = filtered_df[
                    filtered_df["airline"] == selected_airline
                ]

            if sort_option == "Lowest to Highest":

                filtered_df = filtered_df.sort_values(
                    "price",
                    ascending=True
                )

            elif sort_option == "Highest to Lowest":

                filtered_df = filtered_df.sort_values(
                    "price",
                    ascending=False
                )

            st.caption(
                f"Showing {len(filtered_df)} of {len(df)} flights"
            )

            st.dataframe(
                filtered_df,
                use_container_width=True,
                height=500,
                hide_index=True
            )

            # Download filtered results

            csv = filtered_df.to_csv(index=False).encode("utf-8")

            st.download_button(
                "⬇️ Download Flight Data",
                data=csv,
                file_name="skytrack_flights.csv",
                mime="text/csv"
            )


# ==========================================
# ANALYTICS DASHBOARD
# ==========================================

elif user_option == "Analytics":

    st.title("Flight Analytics Dashboard")

    st.markdown(
        '<p class="section-description">'
        'Explore airline distribution, airport activity '
        'and flight pricing trends.'
        '</p>',
        unsafe_allow_html=True
    )

    st.divider()


    # ======================================
    # ROW 1: AIRLINE & CITY ANALYSIS
    # ======================================

    col1, col2 = st.columns(2)

    # Airline Distribution

    with col1:

        st.subheader("Airline Distribution")

        airline, frequency = db.fetch_airline_freq()

        if airline and frequency:

            fig1 = px.pie(
                names=airline,
                values=frequency,
                title="Flight Distribution by Airline",
                hole=0.45,
                color_discrete_sequence=[
                    "#3B82F6",
                    "#06B6D4",
                    "#8B5CF6",
                    "#F59E0B",
                    "#10B981",
                    "#EC4899"
                ]
            )

            fig1.update_traces(
                textposition="inside",
                textinfo="percent+label",
                hovertemplate=
                    "<b>%{label}</b><br>"
                    "Flights: %{value}<br>"
                    "Share: %{percent}<extra></extra>"
            )

            fig1.update_layout(
                **chart_layout,
                height=420,
                showlegend=False
            )

            st.plotly_chart(
                fig1,
                use_container_width=True
            )

        else:

            st.warning("No airline data available.")


    # City-wise Flight Frequency

    with col2:

        st.subheader("City-wise Flight Frequency")

        city, frequency1 = db.busy_airport()

        if city and frequency1:

            fig2 = px.bar(
                x=frequency1,
                y=city,
                orientation="h",
                title="Flight Frequency by City",
                labels={
                    "x": "Number of Flights",
                    "y": "City"
                },
                text=frequency1
            )

            fig2.update_traces(
                marker_color="#3B82F6",
                marker_line_width=0,
                textposition="outside",
                hovertemplate=
                    "<b>%{y}</b><br>"
                    "Total Flights: %{x}<extra></extra>"
            )

            fig2.update_layout(
                **chart_layout,
                height=420,
                showlegend=False
            )

            fig2.update_yaxes(
                categoryorder="total ascending"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

        else:

            st.warning("No city frequency data available.")


    # ======================================
    # ROW 2: PRICE ANALYSIS
    # ======================================

    st.divider()

    st.subheader("Average Flight Price Analysis")

    st.markdown(
        '<p class="section-description">'
        'Understand how average ticket prices vary '
        'across different departure times.'
        '</p>',
        unsafe_allow_html=True
    )

    time, avg_price = db.flight_time_price()

    if time and avg_price:

        # Calculate cheapest and most expensive departure

        min_price = min(avg_price)
        max_price = max(avg_price)

        cheapest_time = time[avg_price.index(min_price)]
        expensive_time = time[avg_price.index(max_price)]

        # KPI cards

        col1, col2 = st.columns(2)

        col1.metric(
            "🟢 Cheapest Departure",
            cheapest_time,
            f"₹{min_price:,.2f}",
            delta_color="off"
        )

        col2.metric(
            "🔴 Most Expensive Departure",
            expensive_time,
            f"₹{max_price:,.2f}",
            delta_color="off"
        )

        st.write("")

        # Average price chart

        fig3 = px.bar(
            x=time,
            y=avg_price,
            title="Average Ticket Price by Departure Time",
            labels={
                "x": "Departure Time",
                "y": "Average Ticket Price (₹)"
            },
            text_auto=".2f",
            color_discrete_sequence=["#06B6D4"]
        )

        fig3.update_traces(
            marker_line_width=0,
            textposition="outside",
            hovertemplate=
                "<b>%{x}</b><br>"
                "Average Price: ₹%{y:,.2f}<extra></extra>"
        )

        fig3.update_layout(
            **chart_layout,
            height=470,
            showlegend=False
        )

        fig3.update_yaxes(
            title="Average Price (₹)",
            tickprefix="₹"
)

        st.plotly_chart(
            fig3,
            use_container_width=True
        )

    else:

        st.warning("No flight pricing data available.")

