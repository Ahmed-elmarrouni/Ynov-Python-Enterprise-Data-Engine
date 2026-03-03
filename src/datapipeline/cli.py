import pandas as pd
from loguru import logger
from datapipeline.ingestion.loaders import stream_csv
from datapipeline.core.processor import run_parallel_ingestion
from datapipeline.core.logging_config import MetricsTracker


# In src/datapipeline/cli.py
def run_pipeline(file_path: str):
    tracker = MetricsTracker()
    request_id = "LOCAL_TEST_001"

    with logger.contextualize(request_id=request_id):
        logger.info(f"Starting pipeline for {file_path}")
        chunks = list(
            stream_csv(file_path, chunk_size=5000)
        )  # Convert to list for processing

        # Pass tracker to count rows
        for chunk in chunks:
            tracker.increment_rows(len(chunk))

        run_parallel_ingestion(chunks)

        # Now metrics will show real data
        logger.info(f"Pipeline finished. Report: {tracker.get_report()}")


if __name__ == "__main__":
    # Create a dummy CSV for testing if it doesn't exist
    test_file = "test_data.csv"
    pd.DataFrame(
        {
            "product_id": ["PROD001", "PROD002"] * 50,
            "name": ["Item A", "Item B"] * 50,
            "quantity": [10, 20] * 50,
            "price": [99.99, 149.99] * 50,
            "origin_country_code": ["US", "FR"] * 50,
        }
    ).to_csv(test_file, index=False)

    run_pipeline(test_file)
