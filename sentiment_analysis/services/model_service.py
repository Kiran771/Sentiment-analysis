import logging

from sentiment_analysis.core.ml_model_loading_config import load_model

logger = logging.getLogger("sentiment_model")

def clean_text(text:str)->str:
    return text.lower().strip()

def predict_sentiment(text: str) -> str:
    """
    Predicts the sentiment of the given text using the pre-trained model.
    Returns the sentiment as 'Positive', 'Neutral', or 'Negative'."""
    model_ref=load_model()
    cleaned_text = clean_text(text)
    vectorized = model_ref["vectorizer"].transform([cleaned_text])
    pred = model_ref["model"].predict(vectorized)[0]
    return "Positive" if pred == 1 else "Neutral" if pred == 0 else "Negative"
    


