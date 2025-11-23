from typing import Annotated
from datetime import datetime

from pydantic import BaseModel,Field,EmailStr


class SentimentInput(BaseModel):
  """
  Schema for user input text for sentiment analysis
  """
  text:Annotated[str,Field(...,description="Input text for sentiment analysis")]

  
class UserDetails(BaseModel):
  """
  Schema for user registration details
  """
  name:Annotated[str,Field(...,description="Name of the user")]
  dob:Annotated[datetime,Field(...,description="Date of birth of the user")]  
  email:Annotated[EmailStr,Field(...,description="Email address of the user")]
  contact_number:Annotated[str,Field(...,min_length=10,max_length=10,description="contact number of the user")]
