

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-63b6fef6f12c4751a93eda2161fece58-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzcwMjMwMDgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRiZWQzLTI3MDEtNzg1Ny1hOWE5LTUwNjM0YzRmMmM1NyJdfSwicnciOnsibnMiOlsiMDE5ZGJlZDMtMjcwMS03ODU3LWE5YTktNTA2MzRjNGYyYzU3Il19fSwicmlkIjoiYjFkMDk4YTMtOTYyZi00MDVjLTgwMTQtZTJlOTEzOTVhMjJhIn0.D5E83eDXTCXmVu-YCslH5Omk7_apVM2YtnrdKMiXwCdV8QFqnlj5c5Bt1bXDg4HsJt6CIoC1guE6Z2TwYUC-AQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

