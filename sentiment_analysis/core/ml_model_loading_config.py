from typing import Union
from functools import lru_cache
import joblib
import logging 
from pathlib import Path
logger = logging.getLogger("sentiment_model")


@lru_cache(maxsize=1)
def load_model()->Union[dict, None]:

    """
    Loads the pre-trained TF-IDF vectorizer and sentiment analysis model from disk.
    Returns a dictionary containing the vectorizer and model.

    use pathlib library to give the paths of models. and also have a mechanism to check 
    whether the model is available or not. 

    """
    logger.info("Loading sentiment analysis model and vectorizer from disk...")
    try:

        BASE_DIR = Path(__file__).resolve().parent.parent
        sentiment_model_path = BASE_DIR / "ml_model" / "sentiment_model.pkl"
        vectorizer_path=BASE_DIR/"ml_model"/"tfidf_vectorizer.pkl"

        if not vectorizer_path.exists() or not sentiment_model_path.exists():
            logger.error("Model or vectorizer file is missing.")
            return None
            
        vectorizer = joblib.load(vectorizer_path)
        model = joblib.load(sentiment_model_path)

        logger.info("Model and vectorizer loaded successfully.")

        return {"vectorizer": vectorizer, "model": model}
    except Exception as e:
        logger.error(f"Error loading model or vectorizer: {e}",exc_info=True)
        raise e