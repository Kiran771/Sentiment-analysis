from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sentiment_analysis.models.user_model import UserDetails
from sentiment_analysis.repositories.postgres_repo import register_user_to_psql,delete_user,view_all_users,view_user_by_id
from sentiment_analysis.core.psql_config import get_db

router = APIRouter()

@router.post("/register")
def register_user(data: UserDetails, db: Session = Depends(get_db)):
    """
    Registers a new user and returns the user details.
    """
    return register_user_to_psql(db, data)

@router.get("/registered_users")
def get_registered_users(db:Session = Depends(get_db)):
    """
    Retrieves a list of all registered users.
    """
    return view_all_users(db)

@router.get("/registered_user/{user_id}")
def get_registered_user_by_id(user_id:int, db:Session = Depends(get_db)):
    """
    Retrieves a registered user by user ID.
    """
    return view_user_by_id(db,user_id)


@router.delete("/delete/{user_id}")
def delete_registered_user(user_id:int, db: Session = Depends(get_db)):
    """
    Deletes a user by user ID and returns a confirmation message."""
    return delete_user(db,user_id)

