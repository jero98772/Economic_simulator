import pandas as pd
import requests
import plotly.express as px
from plotly.subplots import make_subplots
import plotly.graph_objects as go

# World Bank Indicator Codes
INDICATORS = {
    "NY.GDP.MKTP.KD.ZG": "GDP Growth (%)",
    "FP.CPI.TOTL.ZG": "Inflation Rate (%)",
    "SL.UEM.TOTL.ZS": "Unemployment Rate (%)",
}

# ISO2 Country Codes (e.g., US: USA, Colombia: COL, Germany: DEU)
COUNTRIES = ["USA", "COL", "DEU", "RUS"]


def fetch_world_bank_data(countries, indicators):
    data_frames = []
    country_str = ";".join(countries)

    for code, name in indicators.items():
        url = f"http://api.worldbank.org/v2/country/{country_str}/indicator/{code}?date=2000:2024&format=json&per_page=1000"
        response = requests.get(url).json()

        if len(response) > 1 and response[1]:
            records = [
                {
                    "Country": item["country"]["value"],
                    "Year": int(item["date"]),
                    "Metric": name,
                    "Value": item["value"],
                }
                for item in response[1]
                if item["value"] is not None
            ]
            data_frames.extend(records)

    df = pd.DataFrame(data_frames)
    return df


print("Fetching World Bank data...")
raw_df = fetch_world_bank_data(COUNTRIES, INDICATORS)

# Pivot data for clean plotting
df_pivoted = raw_df.pivot(
    index=["Country", "Year"], columns="Metric", values="Value"
).reset_index()

# Visualize Business Cycle Trends Across Countries
fig = px.line(
    raw_df,
    x="Year",
    y="Value",
    color="Country",
    facet_row="Metric",
    title="<b>Global Economic Cycle Comparison (World Bank API)</b>",
    labels={"Value": "Percentage (%)"},
    template="plotly_white",
    height=800,
)

fig.for_each_annotation(lambda a: a.update(text=a.text.split("=")[-1]))
fig.update_yaxes(matches=None)
fig.show()
