# Jaffle Games — analytics dbt project

dbt models for Jaffle Games, a ~180-person studio shipping and operating
live-service games across an eight-title portfolio on six storefronts.
Eleven raw extracts arrive as seeds (12 months ending 2026-08-05); the project
builds staging, intermediate, core and stakeholder marts on top of them.

Runs on DuckDB: `profiles.yml` is checked in and holds no credentials.

```
dbt deps
dbt build --profiles-dir .
```

`dbt build` writes `jaffle_games.duckdb` next to this file.

## Dashboards

Boards in `charts/` are published with [dbt Charts](https://dbtcharts.com) to
https://dbtcharts.com/pt1c-03cl1/jaffle-games-dbt-pt1c-cl1/ (org `pt1c-03cl1`,
project `jaffle-games-dbt-pt1c-cl1`).

Cloud cannot read DuckDB, so the boards read Parquet snapshots of the aggregate
marts in `data/`. To refresh them:

```
dbt build --profiles-dir .
python scripts/export_board_data.py   # needs the duckdb package
git add data && git commit && git push
dct cloud project sync
```
