import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent / "outfit.csv"

OUTFIT_CODE = {
    "t-shirt": 0,
    "winter jacket": 1,
    "autumn jacket": 2,
    "hoodie": 3,
}

OUTFIT_DECODE = {
    0: "t-shirt", 
    1: "winter jacket", 
    2: "autumn jacket", 
    3: "hoodie",
}

CAP_DECODE = {
    0: 'winter hat',
    1: 'hood',
    2: 'without',
}

CAP_CODE = {
    'winter hat': 0,
    'hood': 1,
    'without': 2,
}

BOOTS_DECODE = {
    0: 'snow boots',
    1: 'sneakers',
}

BOOTS_CODE = {
    'snow boots': 0,
    'sneakers': 1,
}

def get_csv():
    df = pd.read_csv(DATA_PATH)
    df.set_index('id', inplace=True)
    return df

def code_csv(data):
    data['outfit'] = data['outfit'].map(OUTFIT_CODE)
    data['cap'] = data['cap'].map(CAP_CODE)
    data['boots'] = data['boots'].map(BOOTS_CODE)
    return data

def decode_csv(data):
    data['outfit'] = data['outfit'].map(OUTFIT_DECODE)
    data['cap'] = data['cap'].map(CAP_DECODE)
    data['boots'] = data['boots'].map(BOOTS_DECODE)
    return data