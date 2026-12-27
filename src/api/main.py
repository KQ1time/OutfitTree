from fastapi import FastAPI
from model.train import MODEL_PATH
import joblib
import pandas as pd
from model.data import OUTFIT_DECODE, CAP_DECODE, BOOTS_DECODE

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/predict")
def get_predict(temperature: int, wind_speed: int, humidity: int, rain: int):
    data = pd.DataFrame([{'temperature': temperature, 'wind_speed': wind_speed, 'humidity': humidity, 'rain': rain}])
    model = joblib.load(MODEL_PATH)
    result_array = model.predict(data)
    result = [OUTFIT_DECODE[result_array[0]], CAP_DECODE[result_array[1]], BOOTS_DECODE[result_array[2]]]
    return {'result': result}
 