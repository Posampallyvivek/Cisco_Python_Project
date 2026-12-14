import fastapi
from CRUD_Operation import CountryDatabaseManager
import pandas as pd

app = fastapi.FastAPI()
db_manager = CountryDatabaseManager("countries.db")
db_manager.create_table()

@app.get("/countries")
def get_countries():
    # fetch all countries from the database and return as a list of dictionaries
    return db_manager.fetch_all_countries()

@app.get("/countries/{name}")
def get_country(name: str):
    countries = db_manager.fetch_all_countries()
    for country in countries:
        if country[0] == name:
            return country
    return {"message": "Country not found"}

@app.post("/countries")
def add_country(name: str, capital: str, population: int, area: float):
    db_manager.insert_country(name, capital, population, area)
    return {"message": "Country added successfully"}

@app.put("/countries/{name}")
def update_country(name: str, capital: str = None, population: int = None, area: float = None):
    db_manager.update_country(name, capital, population, area)
    return {"message": "Country updated successfully"}

@app.delete("/countries/{name}")
def delete_country(name: str):
    db_manager.delete_country(name)
    return {"message": "Country deleted successfully"}

#use uvicorn to run the FastAPI app
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
