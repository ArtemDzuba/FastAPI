from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite+aiosqlite:///./app.py.db" # подключения к базе SQLite с использованием драйвера aiosqlite для асинхронного взаимодействия

engine = create_async_engine(DATABASE_URL, echo=True)  # Создается асинхронный движок базы данных с логированием SQL-запросов
async_session = sessionmaker(engine, expire_on_commit=False, class_=AsyncSession) # Создается фабрика сессий, которая умеет создавать объекты асинхронных сессий на основе движка
session = async_session()  # Создается экземпляр сессии — соединение с базой для выполнения операций

Base = declarative_base()  # Базовый класс для ORM моделей, который содержит метаданные таблиц и связывает модели с движком

