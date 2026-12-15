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
    #get mode
    mode = payload.mode.lower().strip()
    instruction=prmpts.get_mode_prompt(mode)

    #set mode to socratic if user does not select a mode
    if instruction is None:
        instruction=prmpts.get_mode_prompt("socratic")
        mode="socratic"

    #add user message to history and handle exceptions
    try:
        hist.add_user_message(app.state.history, payload.question)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    #get reply and steps
    reply, steps = gem.send_message(app.state.history, instruction)

    #if there is a reply, add the model steps into the history and return the reply and mode. Otherwise, erase the query from chat history and raise an HTTPException
    if reply:
        hist.add_model_steps(app.state.history, steps)
        return {"reply": reply, "mode": mode}
    else:
        app.state.history.pop()
        raise HTTPException(status_code=502, detail="Failed to get response from tutor. Try again later.")

#when client requests root path, read "index.html" and returns it as HTTP response
@app.get("/")
async def serve_frontend():
    return FileResponse("index.html")

#when client requests style.css, read it and return it as HTTP response
@app.get("/style.css")
async def serve_css():
    return FileResponse("style.css")

#when client clicks clear btn, clear history and confirm that history is cleared
@app.post("/clear")
async def clear_chat():
    hist.clear_history(app.state.history)
    return {"status": "cleared"}