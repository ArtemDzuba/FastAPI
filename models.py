from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Recipe(Base):
    '''Таблица рецептов'''
    __tablename__ = "recipes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    cook_time = Column(Integer, nullable=False)
    views = Column(Integer, default=0, nullable=False)
    description = Column(Text, nullable=False)

    ingredients = relationship("Ingredient", back_populates="recipe", cascade="all, delete-orphan") # Связь один-ко-многим: один рецепт связан с множеством ингредиентов.
    # cascade="all, delete-orphan" — при удалении рецепта удаляются все связанные ингредиенты.


class Ingredient(Base):
    '''Таблица ингредиентов'''
    __tablename__ = "ingredients"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    recipe_id = Column(Integer, ForeignKey("recipes.id")) # Модель ингредиента с ссылкой на рецепт через внешний ключ.
    recipe = relationship("Recipe", back_populates="ingredients") # Обратная связь с рецептом для двунаправленной связи.
