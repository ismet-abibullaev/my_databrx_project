"""Pytest fixtures for unit and Databricks integration tests."""

import csv
import json
from pathlib import Path

import pytest


@pytest.fixture()
def spark():
    """Create a Databricks Spark session on demand."""
    from databricks.connect import DatabricksSession

    return DatabricksSession.builder.getOrCreate()


@pytest.fixture()
def load_fixture(spark):
    """Load JSON or CSV test data from the fixtures directory."""

    def _loader(filename: str):
        path = Path(__file__).parent.parent / "fixtures" / filename
        suffix = path.suffix.lower()

        if suffix == ".json":
            rows = json.loads(path.read_text(encoding="utf-8"))
            return spark.createDataFrame(rows)

        if suffix == ".csv":
            with path.open(newline="", encoding="utf-8") as file:
                rows = list(csv.DictReader(file))
            return spark.createDataFrame(rows)

        raise ValueError(f"Unsupported fixture type: {filename}")

    return _loader
