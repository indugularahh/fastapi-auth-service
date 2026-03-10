
from fastapi import FastAPI
from internal.api.auth_controller import router
from internal.database.connection import engine
from internal.database.models import Base

app = FastAPI(title="FastAPI Auth Service (MySQL)")

# create tables
Base.metadata.create_all(bind=engine)

app.include_router(router)
