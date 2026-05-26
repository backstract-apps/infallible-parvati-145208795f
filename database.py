

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-414aacd4ff044ddeb7e5efc18d0ac4f5-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY5OTI1NDUsInAiOnsicm9hIjp7Im5zIjpbIjZhZGZkZmI2LTVhNmUtNGIzYi1iODk0LWRhMmU0NzZlMmM0ZSJdfSwicnciOnsibnMiOlsiNmFkZmRmYjYtNWE2ZS00YjNiLWI4OTQtZGEyZTQ3NmUyYzRlIl19fSwicmlkIjoiYTk2MGY2MjEtOGI4MC00MmY5LTkyOTktNjYxMTc5MTgzZjY3In0.YWvuvgkbNHuoNyHbGLul4W3atwBhpCwD3UX9dCYvOlUAVgzwIfYm_9IOSdZE4tDN3LQ-tx7y-xErE871LH6sBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

