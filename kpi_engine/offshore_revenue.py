# kpi_engine/offshore_revenue.py

import pandas as pd
from google.cloud import storage
from io import BytesIO
import json
import os
from dotenv import load_dotenv
import streamlit as st


def load_data(pnl_path: str) -> pd.DataFrame:
    try:
        # Initialize GCS client
        client = storage.Client.from_service_account_info(
            json.loads(st.secrets["GOOGLE_APPLICATION_CREDENTIALS_JSON"]))
        bucket = client.bucket(st.secrets["GCS_BUCKET_NAME"])

        # Download and process file
        with BytesIO() as buffer:
            bucket.blob(pnl_path).download_to_file(buffer)
            buffer.seek(0)
            df= pd.read_excel(buffer, sheet_name="LnTPnL")  # Same sheet name
        return df
    except Exception as e:
        raise RuntimeError(f"Failed to load data: {e}")  # Same error format

def calculate_offshore_revenue(df: pd.DataFrame) -> float:
    try:
        offshore_revenue = df[df["Group1"] == "OFFSHORE"]["Amount in USD"].sum()
        return offshore_revenue
    except Exception as e:
        raise RuntimeError(f"Error calculating Offshore Revenue: {e}")
