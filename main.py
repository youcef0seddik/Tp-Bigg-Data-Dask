import os

from pandas_chunk_method import pandas_chunk_processing
from dask_method import dask_processing
from compression_method import compress_file, read_compressed_file
from plot_results import plot_performance


DATA_FILE = "nyc_taxi.csv"
COMPRESSED_FILE = "nyc_taxi.csv.gz"


def get_file_size(file):

    size = os.path.getsize(file) / (1024 * 1024 * 1024)
    return size


def main():

    results = []

    print("Starting Big Data Experiment...\n")

    # حجم الملف الأصلي
    original_size = get_file_size(DATA_FILE)

    print("Running Pandas Chunk Method...")
    rows, fare, time_taken, memory = pandas_chunk_processing(DATA_FILE)

    results.append(("Pandas Chunk", rows, fare, time_taken, memory))

    print("Running Dask Method...")
    rows, fare, time_taken, memory = dask_processing(DATA_FILE)

    results.append(("Dask", rows, fare, time_taken, memory))

    print("Compressing dataset...")
    compress_file(DATA_FILE, COMPRESSED_FILE)

    compressed_size = get_file_size(COMPRESSED_FILE)

    print("Reading Compressed File...")
    rows, fare, time_taken, memory = read_compressed_file(COMPRESSED_FILE)

    results.append(("Compressed Read", rows, fare, time_taken, memory))

    # حساب نسبة الضغط
    compression_ratio = ((original_size - compressed_size) / original_size) * 100

    # كتابة النتائج
    with open("results.txt", "w") as f:

        f.write("===== DATASET INFORMATION =====\n")
        f.write(f"Original File Size: {original_size:.2f} GB\n")
        f.write(f"Compressed File Size: {compressed_size:.2f} GB\n")
        f.write(f"Compression Reduction: {compression_ratio:.2f}%\n")
        f.write("----------------------------------------\n\n")

        for method, rows, fare, t, mem in results:

            f.write(f"Method: {method}\n")
            f.write(f"Total Rows: {rows}\n")
            f.write(f"Total Fare Amount: {fare}\n")
            f.write(f"Execution Time: {t:.2f} seconds\n")
            f.write(f"RAM Used: {mem:.2f} MB\n")
            f.write("----------------------------------------\n")

    # رسم الرسوم البيانية
    plot_performance(results)

    print("\nExperiment finished successfully.")
    print("Results saved in results.txt")
    print("Graphs saved as execution_time.png and ram_usage.png")


if __name__ == "__main__":
    main()