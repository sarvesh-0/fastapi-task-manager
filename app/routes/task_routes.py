from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas, curd
from ..database import SessionLocal
from app.logger import logger
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from app.auth.jwt_handler import SECRET_KEY, ALGORITHM
from fastapi import HTTPException, status

router = APIRouter(prefix="/tasks", tags=["Tasks"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_email: str = payload.get("sub")
        if user_email is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return user_email
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

@router.get("/", response_model=list[schemas.Task])
def read_tasks(db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    return curd.get_tasks(db)

@router.post("/", response_model=schemas.Task)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    return curd.create_task(db, task)

@router.get("/{task_id}", response_model=schemas.Task)
def read_task(task_id: int, db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    task = curd.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.put("/{task_id}", response_model=schemas.Task)
def update_existing_task(task_id: int, task: schemas.TaskCreate, db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    updated_task = curd.update_task(db, task_id, task)
    if not updated_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated_task

@router.delete("/{task_id}")
def delete_existing_task(task_id: int, db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    success = curd.delete_task(db, task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully"}

