import joblib
from model.data import get_csv, code_csv
from pathlib import Path
from model.model import OutfitClassifier

MODEL_PATH = Path(__file__).resolve().parent / 'model.joblib'

df = code_csv(get_csv())

X = df[["temperature", "wind_speed", "humidity", "rain"]]
y1 = df["outfit"]
y2 = df['cap']
y3 = df['boots']

model = OutfitClassifier(max_depth=5, random_state=1)

model.fit(X, y1, y2, y3)
joblib.dump(model, MODEL_PATH)