# v.0.0.2

import joblib
import pandas as pd
from data import OUTFIT_DECODE, CAP_DECODE, BOOTS_DECODE
from train import MODEL1_PATH, MODEL2_PATH, MODEL3_PATH

def get_data():
    while True:
        try:
            t = int(input("Temperature: "))
            if not -25 <= t <= 31:
                print("Input a correct temperature!")
                continue
        except ValueError:
            print("Input a correct temperature!")
            continue
        try:
            wind_speed = int(input("Wind speed: "))
            if not 0 <= wind_speed <= 20:
                print("Input a correct wind speed!")
                continue
        except ValueError:
            print("Input a correct wind speed!")
            continue
        try:
            humidity = int(input("Humidity: "))
            if not 0 <= humidity <= 100:
                print("Input a correct humidity!")
                continue
        except ValueError:
            print("Input a correct himidity!")
            continue
        try:
            rain = int(input("Rain (0 or 1): "))
            if rain != 0 and rain != 1:
                print("Inpus a correct rain!")
                continue
        except ValueError:
            print("Input a correct rain")
            continue
        return (t, wind_speed, humidity, rain)


def main():
    t, wind_speed, humidity, rain = get_data()

    data = {"temperature": t, "wind_speed": wind_speed, "humidity": humidity, "rain": rain}

    model1 = joblib.load(MODEL1_PATH)
    model2 = joblib.load(MODEL2_PATH)
    model3 = joblib.load(MODEL3_PATH)
    result1 = model1.predict(pd.DataFrame([data]))
    result2 = model2.predict(pd.DataFrame([data]))
    result3 = model3.predict(pd.DataFrame([data]))
    
    print(OUTFIT_DECODE[result1[0]])
    print(CAP_DECODE[result2[0]])
    print(BOOTS_DECODE[result3[0]])

if __name__ == "__main__":
    main()