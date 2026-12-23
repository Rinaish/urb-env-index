import os
import json
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
SAMPLE_DIR = BASE_DIR / 'data' / 'sample'
OUTPUT_DIR = BASE_DIR / 'results'
STATE_FILE = Path(__file__).parent / '.state.json'

PROJECT_ID = os.getenv('PROJECT_ID')
AUTH_MODE = os.getenv('AUTH_MODE')
DEMO_MODE = os.getenv('DEMO_MODE', str(PROJECT_ID is None)).lower() == 'true'


def get_path(data_key):
    value = os.getenv(data_key)

    if value is None:
        raise ValueError(f'{data_key} not found in environment variables')
    
    return value

# в не-демо режиме поиск осуществляется в окружении
if DEMO_MODE:
    LOC_DISTR = SAMPLE_DIR / 'districts_sao_sample.gpkg'
    LOC_ROADS = SAMPLE_DIR / 'roads_sao_sample.gpkg'
else:
    LOC_DISTR = get_path('LOC_DISTR')
    LOC_ROADS = get_path('LOC_ROADS')


def save_state(region):
    STATE_FILE.write_text(json.dumps({"region": region},  ensure_ascii=False), encoding='utf-8')


def load_region(default = 'study_area'):
    if STATE_FILE.exists():
        try:
            return json.loads(STATE_FILE.read_text()).get("region", default)
        except (json.JSONDecodeError, OSError):
            return default
    return default