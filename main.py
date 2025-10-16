from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class GameRequest(BaseModel):
    theme: str
    modules: list

@app.post("/generate/game")
def generate_game(req: GameRequest):
    # Placeholder logic — sonra Blender & Roblox entegre edilir
    return {"message": f"Game generated with theme {req.theme} and modules {req.modules}"}
