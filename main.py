from fastapi import FastAPI

from ranking import processar_ranking

app = FastAPI()


@app.get("/")
async def home():

    return {
        "status": "API online"
    }


@app.post("/ranking")
async def ranking(data: dict):

    resultado = processar_ranking(data)

    return resultado
