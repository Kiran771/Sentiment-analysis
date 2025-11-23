from fastapi import APIRouter,Depends,Request
from sqlalchemy.orm import Session

from sentiment_analysis.services.model_service import predict_sentiment
from sentiment_analysis.models.user_model import SentimentInput
from sentiment_analysis.repositories.postgres_repo import save_to_postgres
from sentiment_analysis.core.psql_config import get_db
from sentiment_analysis.repositories.mongodb_repo import save_output_to_mongo


router=APIRouter()


@router.post("/predict")
async def predict(input: SentimentInput, request: Request, db: Session = Depends(get_db))->dict:
    """"
    Predicts the sentiment of the input text, saves the input and output to databases, and returns the results.
    """
    user_record = save_to_postgres(db, input) 
    sentiment=predict_sentiment(user_record.input_text)
    mongo_collection = request.app.state.mongo_collection
    mongo_id = await save_output_to_mongo(user_record.input_text,sentiment,collection=mongo_collection)  
    

    return {
        "postgres_id": user_record.id,
        "mongo_id": mongo_id,
        "sentiment": user_record.input_text,
        "prediction":sentiment
        
    }





