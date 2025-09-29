from fastapi import FastAPI
from DBManager import DBManager

app = FastAPI()
manager = DBManager()



print("DB creada y API iniciada")