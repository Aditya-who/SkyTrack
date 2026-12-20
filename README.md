# SkyTrack — Flight Analytics Dashboard

An interactive flight analytics dashboard built using **Python, Streamlit, Plotly, and TiDB Cloud**. SkyTrack transforms flight data into meaningful insights through interactive visualizations, airline analytics, airport traffic analysis, and flight price comparisons.

## Project Overview

SkyTrack is a data analytics project designed to explore and visualize flight information. It provides an interactive interface to search flights between cities and analyze patterns across airlines, airports, departure times, and ticket prices.

The dashboard uses a dataset containing **300,153 flight records**, stored in a cloud-hosted TiDB database.

## Features

- **Flight Search:** Search for available flights between source and destination cities.
- **Airline Analysis:** Visualize the distribution of flights across different airlines.
- **Airport Traffic Analysis:** Identify cities with the highest flight activity.
- **Price Analysis:** Explore average flight prices across different departure times.
- **Interactive Visualizations:** Dynamic charts built using Plotly.
- **Cloud Database Integration:** Fetch flight data directly from TiDB Cloud.
- **Data Exploration:** Analyze a dataset containing over 300K flight records.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive dashboard |
| Pandas | Data manipulation |
| Plotly | Data visualization |
| MySQL Connector | Database connectivity |
| TiDB Cloud | Cloud-hosted database |
| SQL | Data querying and analysis |

## Dashboard Sections

### 1. Home

Overview of the project and key dataset statistics.

### 2. Check Flights

Search flights using source and destination cities, explore available airlines, and compare ticket prices.

### 3. Analytics

Explore airline distribution, city-wise flight frequency, and average ticket prices through interactive charts.

## Database

- **Database:** `flights`
- **Table:** `flights_data`
- **Records:** 300,153
- **Database Platform:** TiDB Cloud (MySQL Compatible)

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Aditya-who/SkyTrack.git
cd SkyTrack
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure database credentials

Create `.streamlit/secrets.toml` and add your TiDB Cloud connection details:

```toml
[connections.mysql]
host = "YOUR_HOST"
port = 4000
username = "YOUR_USERNAME"
password = "YOUR_PASSWORD"
database = "flights"
ssl_ca = "YOUR_CA_CERTIFICATE_PATH"
```

Keep this file private. Never commit your credentials to GitHub.

### 4. Run the application

```bash
streamlit run app.py
```

## Future Improvements

- Advanced flight price filtering and comparisons.
- More detailed airline performance insights.
- Additional interactive analytics.
- Public deployment through Streamlit Community Cloud.

## Author

**Aditya Yelmar**

GitHub: [@Aditya-who](https://github.com/Aditya-who)

---

*SkyTrack — Turning flight data into actionable insights.*
