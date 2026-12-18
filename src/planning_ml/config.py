from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "data" / "irish_planning_applications.csv"
MODEL_DIR = ROOT / "models"


TRAIN_RATIO = 0.8
TFIDF_MAX_FEATURES = 20000
TFIDF_MIN_DF = 15
RANDOM_STATE = 42