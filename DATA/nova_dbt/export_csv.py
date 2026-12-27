import duckdb

con = duckdb.connect("dev.duckdb")
con.execute(
    "COPY mart_sleep_wellbeing_summary TO 'mart_sleep_wellbeing_summary.csv' (HEADER, DELIMITER ',');"
)
print("CSV basariyla olusturuldu!")