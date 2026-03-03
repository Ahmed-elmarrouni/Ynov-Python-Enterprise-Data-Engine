import time
import pandas as pd
import psutil
import os


def run_benchmark(file_path: str):
    # Full Load Benchmark
    start = time.time()
    _ = pd.read_csv(file_path)
    mem_full = psutil.Process(os.getpid()).memory_info().rss / (1024 * 1024)
    time_full = time.time() - start

    # Chunk Processing Benchmark
    start = time.time()
    for chunk in pd.read_csv(file_path, chunksize=1000):
        _ = chunk
    mem_chunk = psutil.Process(os.getpid()).memory_info().rss / (1024 * 1024)
    time_chunk = time.time() - start

    print(f"--- Phase 2 Benchmark ---")
    print(f"Full Load: {time_full:.4f}s | Memory: {mem_full:.2f}MB")
    print(f"Chunking:  {time_chunk:.4f}s | Memory: {mem_chunk:.2f}MB")
