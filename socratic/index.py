import history as hist
import prompts as prmpts
import gemini_client as gem

#create history, extablish default mode and instructions
chat_history=hist.create_history()
current_mode="socratic"
current_instruction = prmpts.get_mode_prompt(current_mode)

##special command guide
print("Enter these commands somewhere in your messages as neeeded: \nclear1 to clear history."+
      "\nsocratic(default mode) for socratic questioning,"+
      "\nhint for hints,"+
      "\ndirect for direct explanations,"+
      "\nexample for a worked example,"+
      "\nand \"quit5\" or \"exit5\" on it's own line to exit")

while(True):
    user_input=input("\nYou: ").strip()

    #if they enter a newline or whitespace char
    if not user_input:
        continue

    #if they type "quit5" or "exit5" somewhere in their answer
    if user_input.lower() in ("quit5", "exit5"):
        print("Farewell")
        break

    #if "clear1" is in user input then clear history
    elif "clear1" in user_input.lower():
        hist.clear_history(chat_history)
        continue

    #if their text only has one of the mode names then switch to that mode and go to the next loop to preserve API calls
    elif user_input.lower() in ("socratic","direct","example","hint"):
        current_mode=user_input
        current_instruction=prmpts.get_mode_prompt(current_mode)
        continue
    
    #sent message to Gemini
    hist.add_user_message(chat_history, user_input)

    #get reply and steps list from Gemini
    reply, steps = gem.send_message(chat_history, current_instruction)
    
    #if there is a reply, display it. Otherwise, delete the query from chat history
    if reply:
        print(f"\nTutor: {reply}")
        hist.add_model_steps(chat_history, steps)
    else:
        chat_history.pop()

    #switch back to default mode
    current_mode="socratic"
    current_instruction=prmpts.get_mode_prompt(current_mode)

