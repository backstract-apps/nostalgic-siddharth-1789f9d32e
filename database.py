

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d648bdfb19844240b91453df646da765-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc3MTYxODksInAiOnsicm9hIjp7Im5zIjpbIjAxOWRlODI0LTQxMDEtN2EwNS1hN2M5LTg4MmFmOGNjZWMwYiJdfSwicnciOnsibnMiOlsiMDE5ZGU4MjQtNDEwMS03YTA1LWE3YzktODgyYWY4Y2NlYzBiIl19fSwicmlkIjoiN2Q2MTU2OTctMWZmMS00NmYyLTliMDMtNTNiMmE1YTQ2NmRkIn0.JsuM-lQtBADB9Dr8Lf2xuHekPYfkKtf1XLhZAVBZTaIEo7xt1bVQ2FvjTb5iQE5iGmlPNQf81cPgUQQDf1O2BQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

