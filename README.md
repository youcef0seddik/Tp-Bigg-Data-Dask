# TP02 – Efficient Processing of Large CSV Files with Python

## 1. Project Overview

Modern data analysis frequently involves extremely large datasets that
cannot be fully loaded into memory. Traditional data processing methods
may fail or become inefficient when handling files of several gigabytes.

The goal of this project is to explore practical techniques for
processing large CSV datasets using Python and to compare their
performance in terms of:

- Execution time
- Memory consumption
- Storage efficiency

The dataset used in this experiment is a large CSV file containing
taxi trip records.

Dataset characteristics:

- File format: CSV
- Approximate size: ~5–6 GB
- Data type: Taxi trip information

Typical columns include:

- pickup_datetime
- dropoff_datetime
- passenger_count
- trip_distance
- fare_amount
- pickup coordinates
- dropoff coordinates

The experiment evaluates how different processing strategies behave when
working with such a large dataset.

---

## 2. Project Structure
