import pandas as pd
import time
import psutil
import os


def pandas_chunk_processing(file_path):

    process = psutil.Process(os.getpid())

    start_memory = process.memory_info().rss / (1024 * 1024)
    start = time.time()

    chunk_size = 100000
    total_rows = 0
    total_fare = 0

    for chunk in pd.read_csv(file_path, chunksize=chunk_size, low_memory=False):

        total_rows += len(chunk)

        if "fare_amount" in chunk.columns:
            total_fare += chunk["fare_amount"].sum()

    end = time.time()

    end_memory = process.memory_info().rss / (1024 * 1024)

    execution_time = end - start
    memory_used = end_memory - start_memory

    return total_rows, total_fare, execution_time, memory_used