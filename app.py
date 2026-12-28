from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import userInput
from schema.prediction_response_model import PredictionResponse
from model.predict import predict_output
from model.predict import MODEL_VERSION
from model.predict import pd, model
app = FastAPI()

#human readable
@app.get('/')
def home():
    return {'message': 'Insurance Premium Prediction API'}

#machine readable(eg: cron jobs)
@app.get('/health')
def health_check():
    return{
        'status' : 'OK',
        'version' : MODEL_VERSION,
        'model_loaded' : model is not None
    }

@app.post('/predict',response_model=PredictionResponse)
def predict_premium(data: userInput):
    user_input ={
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk(),  # 💡 Evaluates the method correctly
        'city_tier': str(data.city_tier),
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
        }
    try:
        prediction = predict_output(user_input)
    
        return JSONResponse(status_code = 200, content={'prediction_category': prediction})
    except Exception as e:
        return JSONResponse(status_code= 500, content= str(e))