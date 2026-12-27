# OutfitTree API ⚡

A REST API built with **FastAPI** that recommends suitable clothing based on current weather conditions.

## Features

The API uses a trained machine learning model to generate three recommendations:
- **Outfit** – suitable clothing for the weather.
- **Cap** – recommended headwear.
- **Boots** – appropriate footwear.

## Installation & running

1. Install all project dependencies from the root directory.
2. Start the API server:

```bash
uvicorn src.api.main:app --reload
```

3. Open the API at:

[http://127.0.0.1:8000](http://127.0.0.1:8000)

## API Documentation

Interactive API documentation is available at:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Prediction Endpoint

**GET** `/predict`

### Query Parameters

| Parameter | Type | Description |
|---|---|---|
| `temperature` | integer | Air temperature |
| `wind_speed` | integer | Wind speed |
| `humidity` | integer | Humidity |
| `rain` | integer | Rain indicator |

### Example Request

```http
GET /predict?temperature=-15&wind_speed=30&humidity=80&rain=1
```

### Example Response

```json
{
  "result": [
    "winter jacket",
    "winter hat",
    "snow boots"
  ]
}
```

## Technologies

- Python
- FastAPI
- Pandas
- Joblib
- Sklearn

## How It Works

1. The user provides weather parameters.
2. The API converts them into a Pandas DataFrame.
3. The trained ML model processes the input data.
4. The predicted values are decoded into clothing recommendations.
5. The API returns the recommendations as JSON.
