import pandas as pd
import json
from typing import Generator


def stream_csv(
    file_path: str, chunk_size: int = 10000
) -> Generator[pd.DataFrame, None, None]:
    """Processes large CSVs in chunks to avoid memory overload."""
    return pd.read_csv(file_path, chunksize=chunk_size)


def stream_json(file_path: str) -> Generator[dict, None, None]:
    """Streams JSON line by line for continuous API-style data."""
    with open(file_path, "r") as f:
        for line in f:
            yield json.loads(line)
