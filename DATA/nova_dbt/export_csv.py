import duckdb

# DATA/nova_dbt klasöründen çalıştırın
con = duckdb.connect("dev.duckdb")

tablolar = [
    "mart_demographic_summary",
    "mart_platform_impact",
    "mart_sleep_wellbeing_summary",
    "mart_night_usage_sleep",
    "mart_academic_level_usage",
    "mart_comparison_stress",
]

for tablo in tablolar:
    con.execute(f"COPY {tablo} TO '../../{tablo}.csv' (HEADER, DELIMITER ',');")
    print(f"{tablo}.csv oluşturuldu")

con.close()
