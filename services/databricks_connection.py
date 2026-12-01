
import os
import streamlit as st
from databricks import sql
from databricks.sdk.core import Config


def get_connection():
    """Create an authenticated connection to Databricks SQL."""

    warehouse_id = os.getenv("WAREHOUSE_ID")

    if not warehouse_id:
        raise ValueError("WAREHOUSE_ID environment variable is missing.")

    config = Config()

    connection = sql.connect(
        server_hostname=config.host.replace("https://", ""),
        http_path=f"/sql/1.0/warehouses/{warehouse_id}",
        credentials_provider=lambda: config.authenticate,
    )

    return connection


def test_connection():
    """Test the SQL Warehouse connection."""

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT 1 AS connection_test")
        result = cursor.fetchone()

        cursor.close()

        return {
            "success": True,
            "result": result[0]
        }

    except Exception as error:
        return {
            "success": False,
            "error": str(error)
        }

    finally:
        if connection:
            connection.close()
