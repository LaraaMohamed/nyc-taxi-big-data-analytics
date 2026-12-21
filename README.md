# NYC Yellow Taxi Big Data Analytics — Complete Project

End-to-end Big Data Analytics pipeline on the **NYC Yellow Taxi Trip Records (Jan 2025, first 1,200,000 raw rows → 1,154,412 cleaned rows)** using **Apache Hadoop (HDFS + MapReduce Streaming)**, **Apache Spark 3.5.3 (PySpark DataFrames, Spark SQL, RDDs, MLlib)**, and **Pandas**.

## Deliverables Structure

- `notebooks/01_data_cleaning.ipynb` — **Phase 2A (Executed)**: PySpark Data Cleaning & Feature Engineering (`1,200,000` → `1,154,412` rows, `20` → `32` columns), before/after cleaning log, `spark.stop()`.
- `notebooks/02_eda.ipynb` — **Phase 2B (Executed)**: PySpark DataFrame + Spark SQL Exploratory Data Analysis, broadcast zone joins, correlation analysis, 8 visualizations (`fig_5_1`–`fig_5_8`), `spark.stop()`.
- `notebooks/03_performance_comparison.ipynb` — **Phase 3 (Executed)**: Uniform 4-Engine Performance & Scalability Evaluation (**Hadoop MapReduce Streaming w/ Combiner on HDFS**, **Pandas**, **PySpark RDD**, **PySpark DataFrame**) across `25%`, `50%`, `100%` input sizes (`RUNS = 3`), 100% count match verification, `spark.stop()`.
- `notebooks/04_advanced_analytics_mllib.ipynb` — **Phase 4 (Executed)**: Spark MLlib Supervised Regression (`LinearRegression` vs `RandomForestRegressor` vs Mean baseline) predicting `trip_duration_min`, feature importance, duration-band diagnostics, `spark.stop()`.
- `mapper.py`, `reducer.py` — Hadoop Streaming MapReduce scripts (hourly trip aggregation with Combiner).
- `scripts/` — Supporting phase scripts (`traffic_analysis.py`, `prepare_data.py`, `02_eda.py`, `export_csv.py`, `verify_pyspark.py`, `run_combiner.cmd`, `bench_worker.py`).
- `figures/` — All 13 PNG visualizations from Phases 2, 3, and 4.
- `logs/` — Terminal execution logs for HDFS upload, Hadoop Streaming runs (`run1`–`run3`, `colab_hadoop_mr_bench.log`), PySpark cross-checks, EDA, and MLlib.
- `outputs/` — All CSV results, cleaning logs, benchmark summaries, and MLlib metrics.
- `taxi_zone_lookup.csv` — Official TLC taxi zone lookup table (265 zones).
- `requirements.txt` — Required Python libraries (`pyspark==3.5.3`, etc.).

## Setup & Reproduction Instructions

```bash
pip install -r requirements.txt
```

### HDFS & Hadoop Streaming (Phase 3)
```bash
hdfs dfs -mkdir -p /user/team/taxi/raw_parquet /user/team/taxi/cleaned /user/team/taxi/cleaned_csv /user/team/taxi/lookup
hdfs dfs -put -f yellow_taxi_1million.parquet /user/team/taxi/raw_parquet/
hdfs dfs -put -f taxi_zone_lookup.csv /user/team/taxi/lookup/

hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-3.3.6.jar \
  -D mapreduce.framework.name=local \
  -mapper "python mapper.py" -combiner "python reducer.py" -reducer "python reducer.py" \
  -input /user/team/taxi/cleaned_csv -output /user/team/taxi/output/peak_hours
```

### Running Notebooks (Colab or Local Jupyter)
- Open any notebook in `notebooks/` in Google Colab (select CPU Runtime → **Runtime → Run all**) or locally with Jupyter (`jupyter nbconvert --to notebook --execute --inplace ...`).
- `notebooks/03_performance_comparison.ipynb` automatically installs Java 11, Apache Hadoop 3.3.6 (with HDFS), and PySpark 3.5.3 if run in Google Colab, or uses an active local Hadoop/HDFS installation.
