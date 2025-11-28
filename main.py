from typing import List
from fastapi import FastAPI, HTTPException, Path
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload

from database import async_session, engine, Base
import models
import schemas

app = FastAPI()

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn: # асинхронно создаются все таблицы из метаданных моделей, если не существуют
        await conn.run_sync(Base.metadata.create_all) # run_sync оборачивает синхронную операцию создания таблиц.

@app.get("/recipes", response_model=List[schemas.RecipeListOut])
async def get_recipes():
    async with async_session() as session:
        async with session.begin():
            stmt = select(models.Recipe).order_by(models.Recipe.views.desc(), models.Recipe.cook_time.asc())
            result = await session.execute(stmt)
            recipes = result.scalars().all()
            return recipes

@app.get("/recipes/{recipe_id}", response_model=schemas.RecipeDetailOut)
async def get_recipe(recipe_id: int = Path(..., ge=1)):
    async with async_session() as session:
        async with session.begin():
            stmt = select(models.Recipe).options(selectinload(models.Recipe.ingredients)).filter(models.Recipe.id == recipe_id)
            result = await session.execute(stmt)
            recipe = result.scalars().first()
            if not recipe:
                raise HTTPException(status_code=404, detail="Рецепт не найден")
            recipe.views += 1
        await session.commit()
        await session.refresh(recipe)
        return recipe


@app.post("/recipes", response_model=schemas.RecipeDetailOut, status_code=201)
async def create_recipe(recipe: schemas.RecipeIn):
    async with async_session() as session:
        async with session.begin():
            new_recipe = models.Recipe(
                name=recipe.name,
                cook_time=recipe.cook_time,
                description=recipe.description,
                views=0,
            )
            session.add(new_recipe)
            await session.flush()

            for ingr in recipe.ingredients:
                ingredient = models.Ingredient(name=ingr.name, recipe_id=new_recipe.id)
                session.add(ingredient)

        await session.commit()

        # Обновляем объект с жадной загрузкой связей
        stmt = select(models.Recipe).options(selectinload(models.Recipe.ingredients)).filter(
            models.Recipe.id == new_recipe.id)
        result = await session.execute(stmt)
        refreshed_recipe = result.scalars().first()

        return refreshed_recipe


