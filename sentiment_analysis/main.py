from fastapi import FastAPI
from contextlib import asynccontextmanager
import logging

from sentiment_analysis.core.psql_config import get_postgres_engine,Base
from sentiment_analysis.core.ml_model_loading_config import load_model
from sentiment_analysis.core.mongo_config import get_mongo_client
from sentiment_analysis.routers._base import router


"""
add logger in main.py as well.
"""

logger=logging.getLogger(__name__)
@asynccontextmanager
async def lifespan(app:FastAPI):
  """
  Initializes the database and model on startup and cleans up on shutdown.
  """
  logger.info("Starting up the application...")
  engine=get_postgres_engine()
  Base.metadata.create_all(bind=engine)
  client = get_mongo_client()
  db = client["sentiment_analysis_db"]
  app.state.mongo_collection = db["model_outputs"] 
  if load_model() is None:
    logger.error("Model loading failed during startup.")
  else:
    app.state.model = load_model()
  
  yield
  # postgres ko close garne!
  client.close()
  logger.info("Shutting down the application...")
  
app=FastAPI(lifespan=lifespan)
app.include_router(router)






  


