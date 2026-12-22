"""Snapshot the aggregate marts the dbt Charts boards read into data/*.parquet.

Run after `dbt build --profiles-dir .`, from the project root, then commit data/.
Player-level marts are deliberately not exported.
"""
from pathlib import Path

import duckdb

MARTS = [
    "mart_studio_kpis",
    "mart_title_performance",
    "mart_live_ops_health",
    "mart_monetization",
    "mart_player_retention",
    "mart_data_quality",
]

Path("data").mkdir(exist_ok=True)
con = duckdb.connect("jaffle_games.duckdb", read_only=True)
for mart in MARTS:
    con.execute(f"copy (select * from main.{mart} order by all) to 'data/{mart}.parquet' (format parquet)")
    print(f"data/{mart}.parquet")
