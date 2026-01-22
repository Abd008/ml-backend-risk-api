# ML Risk Prediction Backend

This project is a simple ML-powered backend API built using Python and Flask.
It predicts risk level based on user inputs like age and income.

## Tech Stack
- Python
- Flask
- Scikit-learn
- REST APIs
- JSON

## How it Works
1. A Logistic Regression model is trained using sample data.
2. The trained model is saved using pickle.
3. A Flask API loads the model and exposes a `/predict` endpoint.
4. Users send JSON input and receive a risk prediction.

## API Endpoint

### POST /predict
**Request Body:**
```json
{
  "age": 28,
  "income": 45000
}
{
  "age": 28,
  "income": 45000,
  "decision": "LOW RISK"
}
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python train_model.py
python app.py

## Notes
- SQLite database (`predictions.db`) is created at runtime.
- ML model file is generated using `train_model.py`.
- Database and model files are not committed to Git.
