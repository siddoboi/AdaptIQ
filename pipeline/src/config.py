"""Shared config: paths, seed, env loading."""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = Path(os.getenv("EDNET_DATA_PATH", ROOT / "data" / "raw"))
PROCESSED_DIR = ROOT / "data" / "processed"
FIGURES_DIR = ROOT / "figures"
RESPONSES_CLEAN = PROCESSED_DIR / "responses_clean.parquet"

SAMPLE_N_STUDENTS = int(os.getenv("SAMPLE_N_STUDENTS", "5000"))
RANDOM_SEED = int(os.getenv("RANDOM_SEED", "42"))
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
