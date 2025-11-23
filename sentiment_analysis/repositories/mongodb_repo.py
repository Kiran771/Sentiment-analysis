from sentiment_analysis.core.mongo_config import get_mongo_collection

collection = get_mongo_collection()
async def save_output_to_mongo(text, sentiment, collection)->str:
    """
    Saves the sentiment analysis output to MongoDB and returns the inserted document ID.
    """
    if collection is None:
        raise ConnectionError("MongoDB is not initialized. Please check the connection setup.")
    
    result = await collection.insert_one({"text": text, "sentiment": sentiment})
    return str(result.inserted_id)
