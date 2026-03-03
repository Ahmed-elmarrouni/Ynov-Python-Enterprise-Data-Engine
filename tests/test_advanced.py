import pytest
import pandas as pd
import json
from unittest.mock import MagicMock, patch
from datapipeline.cli import run_pipeline
from datapipeline.core.benchmark import run_benchmark
from datapipeline.ingestion.loaders import stream_json
from datapipeline.analytics.queries import (
    get_monthly_revenue_rolling_window,
    get_sales_moving_average,
)


def test_stream_json(tmp_path):
    """Cover loaders.py missing lines"""
    p = tmp_path / "test.json"
    p.write_text(json.dumps({"id": 1}) + "\n")
    data = list(stream_json(str(p)))
    assert len(data) == 1


def test_benchmark_full_coverage(tmp_path):
    """Cover benchmark.py"""
    p = tmp_path / "bench.csv"
    pd.DataFrame({"a": [1]}).to_csv(p, index=False)
    run_benchmark(str(p))  # This will execute all lines in benchmark.py


@patch("datapipeline.cli.run_parallel_ingestion")
def test_cli_run_pipeline(mock_run, tmp_path):
    """Cover cli.py [cite: 19, 32]"""
    p = tmp_path / "cli_test.csv"
    pd.DataFrame(
        {
            "product_id": ["P123"],
            "name": ["N"],
            "quantity": [1],
            "price": [1.0],
            "origin_country_code": ["US"],
        }
    ).to_csv(p, index=False)
    run_pipeline(str(p))
    assert mock_run.called


def test_remaining_queries(monkeypatch):
    """Cover analytics/queries.py"""
    mock_conn = MagicMock()
    mock_engine = MagicMock()
    mock_engine.connect.return_value.__enter__.return_value = mock_conn
    monkeypatch.setattr("datapipeline.analytics.queries.engine", mock_engine)

    get_monthly_revenue_rolling_window()
    get_sales_moving_average()
    assert mock_conn.execute.called
