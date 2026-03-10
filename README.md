
FastAPI Auth Microservice (MySQL)

1. Create MySQL database

CREATE DATABASE authdb;

2. Update DB credentials in:

internal/config/dev.json

3. Install dependencies

pip install -r requirements.txt

4. Run server

uvicorn app.main:app --reload

5. Open Swagger

http://127.0.0.1:8000/docs
