from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

#Variable Que Contiene la Url de la base de datos
SQLALCHEMY_DATABASE_URL = "postgresql://theroytop:ohFTgVLqvxpd7DBqqitC2CPyQSirqfjs@dpg-d498ttje5dus73cjv550-a.oregon-postgres.render.com/users_g9oo"

#Variable Que Crea Una conexion Con DB
engine = create_engine(SQLALCHEMY_DATABASE_URL)

#Variable Que Abre una Sesion
SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)

#Variable Que devlara una platilla
Base = declarative_base()

#Funcion que Abre Una Sesion por cada Usuario
def get_db():
    db = SessionLocal() #Inicia La Sesion
    try:
        yield db #Entrega Sesion a quin la pida
    finally:
        db.close() #Cierra la Sesion
