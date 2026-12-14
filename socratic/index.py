from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
import prompts as prmpts
import history as hist
import gemini_client as gem

app = FastAPI()
app.state.history=hist.create_history()

class QuestionRequest(BaseModel):
    question: str
    mode: str="socratic"

#send question to API
@app.post("/chat")
async def ask_question(payload: QuestionRequest):
    mode = payload.mode.lower().strip()
    instruction=prmpts.get_mode_prompt(mode)
    if instruction is None:
        instruction=prmpts.get_mode_prompt("socratic")
        mode="socratic"

    try:
        hist.add_user_message(app.state.history, payload.question)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    reply, steps = gem.send_message(app.state.history, instruction)
    if reply:
        hist.add_model_steps(app.state.history, steps)
        return {"reply": reply, "mode": mode}
    else:
        app.state.history.pop()
        raise HTTPException(status_code=502, detail="Failed to get response from tutor. Try again later.")

@app.get("/")
async def serve_frontend():
    return FileResponse("index.html")

@app.post("/clear")
async def clear_chat():
    hist.clear_history(app.state.history)
    return {"status": "cleared"}