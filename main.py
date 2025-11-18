from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {
        "hola desde Fast API"
    }

estudiantes = {
    1:{"name":"kevin","carrera":"ing software"},
    2:{"name":"cielo","carrera":"ing software"},
    3:{"name":"antony","carrera":"ing software"},
    4:{"name":"mari","carrera":"ing software"},
    5:{"name":"brayam","carrera":"ing software"},
}

@app.get("/estudiantes/{id}")
def get_item(id:int):
    item = estudiantes.get(id)

    if item is  None:
        return{
            "error":"estudiante no encontrado"
        }

    return item