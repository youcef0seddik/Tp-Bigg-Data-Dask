import pandas as pd
import gzip
import shutil
import time
import os
import psutil


def compress_file(input_file, output_file):

    with open(input_file, 'rb') as f_in:
        with gzip.open(output_file, 'wb') as f_out:
            shutil.copyfileobj(f_in, f_out)


def read_compressed_file(file_path):

    process = psutil.Process(os.getpid())

    start_memory = process.memory_info().rss / (1024 * 1024)
    start = time.time()

    df = pd.read_csv(file_path, compression="gzip", low_memory=False)

    total_rows = len(df)

    if "fare_amount" in df.columns:
        total_fare = df["fare_amount"].sum()
    else:
        total_fare = 0

    end = time.time()

    end_memory = process.memory_info().rss / (1024 * 1024)

    execution_time = end - start
    memory_used = end_memory - start_memory

    return total_rows, total_fare, execution_time, memory_used