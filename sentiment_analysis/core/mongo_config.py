from functools import lru_cache

from pymongo import AsyncMongoClient

from sentiment_analysis.core.config import settings



@lru_cache(maxsize=1)
def get_mongo_client():
    """
    Create and return a MongoDB asynchronous client.
    
    """
    async_client= AsyncMongoClient(settings.MONGODB_URI)
    return async_client

def get_mongo_collection():
    """
    Return specified MongoDB collection.
    """
    client = get_mongo_client()
    db = client[settings.MONGO_DATABASE_NAME]
    return db[settings.MONGO_COLLECTION_NAME]