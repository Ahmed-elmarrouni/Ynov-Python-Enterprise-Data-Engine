from datapipeline.core.benchmark import run_benchmark

if __name__ == "__main__":
    # Ensure test_data.csv exists first
    run_benchmark("test_data.csv")
