from typing import List
from pydantic import BaseModel, Field

class IngredientIn(BaseModel):
    '''Входная модель ингредиента'''
    name: str = Field(..., example="сахар") # example даёт пример значения для документации

class IngredientOut(IngredientIn):
    '''Выходная модель с дополнительным ID'''
    id: int

    class Config:
        orm_mode = True # позволяет Pydantic принимать объекты SQLAlchemy напрямую.

class RecipeIn(BaseModel):
    '''Модель для входящего рецепта с вложенным списком ингредиентов.'''
    name: str = Field(..., example="Шарлотка")
    cook_time: int = Field(..., example=45, gt=0) # проверка > 0
    description: str = Field(..., example="Простой яблочный пирог")
    ingredients: List[IngredientIn]

class RecipeListOut(BaseModel):
    '''Модель для списка рецептов — общие поля без деталей.'''
    id: int
    name: str
    views: int
    cook_time: int

    class Config:
        orm_mode = True

class RecipeDetailOut(BaseModel):
    '''Полная детальная модель рецепта с вложенным списком ингредиентов с ID'''
    id: int
    name: str
    cook_time: int
    description: str
    ingredients: List[IngredientOut]

    class Config:
        orm_mode = True
