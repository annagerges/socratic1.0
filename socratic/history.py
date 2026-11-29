#Socratic's chat stateless history arcitecture. Stateless is easier to test then Stateful

#creates empty history dictionary for the chat
def create_history():
    return []

#if the text has spaces or has no letter/numbers then raise a ValueError, if not then create a dictionary w the user input and add that to history
def add_user_message(history, text):
    if not text or not text.strip():
        raise ValueError("Prompt cannot be empty")
    
    user_input={"type": "user_input","content": [{"type": "text", "text": text.strip()}]}
    history.append(user_input)

#add previous steps(interactions/outputs) to history
def add_model_steps(history, steps):
    for step in steps:
        history.append(step.model_dump())

#if history isn't null then clear it
def clear_history(history):
    if history is not None:
        history.clear()
        