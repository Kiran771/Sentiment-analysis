from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
import logging
from sentiment_analysis.repositories.postgres_table_class import UserInput,UserRegistration
from sentiment_analysis.models.user_model import SentimentInput ,UserDetails


logger = logging.getLogger("postgres_crud")





def save_to_postgres(db: Session,text:SentimentInput)->UserInput:
  """
  Saves user input text for sentiment analysis to the database and returns the saved record
  """
  try:
        user_input = UserInput(input_text=text.input_text)
        db.add(user_input)
        db.commit()
        db.refresh(user_input)
        logger.info("Saved user input to PostgreSQL")
        return user_input
  except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"Error saving user input: {e}")
        raise


def register_user_to_psql(db:Session,data:UserDetails)->UserRegistration:
  """
  Registers a new user in the database and returns the user details
  """
  new_user=UserRegistration(name=data.name,dob=data.dob,contact_number=data.contact_number,email=data.email)
  db.add(new_user)
  db.commit()
  db.refresh(new_user)
  return new_user



def view_all_users(db:Session)->list[UserRegistration]:
  """
  Returns a list of all registered users from the database
  """
  return db.query(UserRegistration).all()


def view_user_by_id(db:Session,user_id:int):
  """
  Returns a user from the database based on the provided user ID
  """
  return db.query(UserRegistration).filter(UserRegistration.user_id==user_id).first()

def delete_user(db:Session,user_id:int):
  """
  Deletes a user from the database based on the provided user ID
  """
  try:
        user = db.query(UserRegistration).filter(UserRegistration.user_id == user_id).first()
        if user:
            db.delete(user)
            db.commit()
            logger.info(f"Deleted user with ID {user_id}")
            return True
        logger.warning(f"User with ID {user_id} not found")
        return False
  except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"Failed to delete user {user_id}: {e}")
        return False






