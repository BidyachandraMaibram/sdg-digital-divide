import pandas as pd
import requests

def fetch_indicator(indicator_code, indicator_name):
    url = f"https://api.worldbank.org/v2/country/all/indicator/{indicator_code}"
    params = {"format": "json", "per_page": 20000, "date": "2000:2025"}
    
    resp = requests.get(url, params=params)
    
    print("STATUS CODE:", resp.status_code)
    print("FULL URL:", resp.url)
    print("FIRST 500 CHARS OF RESPONSE:", resp.text[:500])
    print("---")
    
    resp.raise_for_status()
    data = resp.json()
    
    records = data[1]
    
    rows = []
    for r in records:
        rows.append({
            "country": r["country"]["value"],
            "country_code": r["countryiso3code"],
            "year": r["date"],
            indicator_name: r["value"]
        })
    return pd.DataFrame(rows)

def extract():
    internet_df = fetch_indicator("IT.NET.USER.ZS", "internet_pct")
    gdp_df = fetch_indicator("NY.GDP.PCAP.CD", "gdp_per_capita")
    
    internet_df.to_csv("data/raw/internet_raw.csv", index=False)
    gdp_df.to_csv("data/raw/gdp_raw.csv", index=False)
    
    print("Internet data sample:")
    print(internet_df.head())
    print(f"Rows: {len(internet_df)}")
    print("\nGDP data sample:")
    print(gdp_df.head())
    print(f"Rows: {len(gdp_df)}")
    
    return internet_df, gdp_df

def get_valid_country_codes():
    """World Bank's country endpoint marks aggregates with region.value == 'Aggregates'."""
    url = "https://api.worldbank.org/v2/country"
    params = {"format": "json", "per_page": 400}
    resp = requests.get(url, params=params)
    data = resp.json()[1]
    
    real_countries = [c["id"] for c in data if c["region"]["value"] != "Aggregates"]
    return set(real_countries)

def clean_and_merge(internet_df, gdp_df):
    valid_codes = get_valid_country_codes()
    
    # Filter out aggregates
    internet_df = internet_df[internet_df["country_code"].isin(valid_codes)]
    gdp_df = gdp_df[gdp_df["country_code"].isin(valid_codes)]
    
    # Drop rows with missing values
    internet_df = internet_df.dropna(subset=["internet_pct"])
    gdp_df = gdp_df.dropna(subset=["gdp_per_capita"])
    
    # Merge on country + year
    merged = pd.merge(
        internet_df,
        gdp_df[["country_code", "year", "gdp_per_capita"]],
        on=["country_code", "year"],
        how="inner"
    )
    
    merged["year"] = merged["year"].astype(int)
    merged = merged.sort_values(["country", "year"])
    
    merged.to_csv("data/clean/digital_divide_clean.csv", index=False)
    print(f"Final clean rows: {len(merged)}")
    print(merged.head(10))
    print(f"\nCountries: {merged['country'].nunique()}")
    print(f"Years: {merged['year'].min()}–{merged['year'].max()}")
    
    return merged

if __name__ == "__main__":
    internet_df, gdp_df = extract()
    clean_and_merge(internet_df, gdp_df)