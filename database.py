

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-7922f41003db483aa48857b8b3962722-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njk2NzU1NDIsInAiOnsicm9hIjp7Im5zIjpbImRmM2Q0MWE2LWQ2N2MtNGI5NC05NjJiLTg4ZDBkMGUxZGVjNiJdfSwicnciOnsibnMiOlsiZGYzZDQxYTYtZDY3Yy00Yjk0LTk2MmItODhkMGQwZTFkZWM2Il19fSwicmlkIjoiZmFjYTU4ZDUtY2RhZS00NTgzLTk4OTUtN2Q5NTI2NjVlZGY4In0.HMzTsIlHW7ty4l580fCI1nP-VCd2TIO-C9jL9_pAzzMOh9oIvaUXZ-iazL93uNejK9oPD0pTWgXBoWW8R-d1Cw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

