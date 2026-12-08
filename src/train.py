# OutfitTree (Weather + Outfit)
# Main idea: you input a temperature (температура), a wind speed (ветер), a rain and a  humidity (влажность). Program outputs clothes for this weather.
# Stack: Python, Scikit-learn, Pandas

from sklearn import tree
import joblib
from data import get_csv, code_csv
from pathlib import Path

MODEL1_PATH = Path(__file__).resolve().parent / "model1.joblib"
MODEL2_PATH = Path(__file__).resolve().parent / "model2.joblib"
MODEL3_PATH = Path(__file__).resolve().parent / "model3.joblib"

df = code_csv(get_csv())

X = df[["temperature", "wind_speed", "humidity", "rain"]]
y1 = df["outfit"]
y2 = df['cap']
y3 = df['boots']

clf1 = tree.DecisionTreeClassifier(max_depth=5, random_state=1)
clf2 = tree.DecisionTreeClassifier(max_depth=5, random_state=1)
clf3 = tree.DecisionTreeClassifier(max_depth=5, random_state=1)
clf1, clf2, clf3 = clf1.fit(X, y1), clf2.fit(X, y2), clf3.fit(X, y3)

joblib.dump(clf1, MODEL1_PATH)
joblib.dump(clf2, MODEL2_PATH)
joblib.dump(clf3, MODEL3_PATH)