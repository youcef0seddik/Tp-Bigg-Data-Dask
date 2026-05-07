import dask.dataframe as dd
import time
import psutil
import os


def dask_processing(file_path):

    process = psutil.Process(os.getpid())

    start_memory = process.memory_info().rss / (1024 * 1024)
    start = time.time()

    df = dd.read_csv(file_path, assume_missing=True)

    total_rows = df.shape[0].compute()

    if "fare_amount" in df.columns:
        total_fare = df["fare_amount"].sum().compute()
    else:
        total_fare = 0

    end = time.time()

    end_memory = process.memory_info().rss / (1024 * 1024)

    execution_time = end - start
    memory_used = end_memory - start_memory

    return total_rows, total_fare, execution_time, memory_used