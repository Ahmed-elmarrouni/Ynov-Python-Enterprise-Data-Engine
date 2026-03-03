from concurrent.futures import ThreadPoolExecutor
from datapipeline.validation.models import Product
from datapipeline.storage.database import get_db, bulk_insert_products


def process_chunk(chunk_df):
    """Parallelize: Validation and Database insertion."""
    with get_db() as db:
        # Validate each row using Pydantic [cite: 28]
        validated_products = [
            Product(**row) for row in chunk_df.to_dict(orient="records")
        ]
        bulk_insert_products(db, validated_products)


def run_parallel_ingestion(chunks):
    """Implement ThreadPoolExecutor for ingestion pipeline."""
    with ThreadPoolExecutor(max_workers=4) as executor:
        executor.map(process_chunk, chunks)
