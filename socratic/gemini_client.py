from google import genai
from google.genai.errors import APIError

client = genai.Client()

#sends a message to Gemini LLM
#history comprises of the past prompts, sytstem instruction: mode, model: Gemini model being used
def send_message(history, system_instruction, model="gemini-3.5-flash-lite"):
    try:
        #submiting request for Google servers and making sure that it is not stored on the server
        interaction = client.interactions.create(
        model=model,
        store=False,
        input=history,
        system_instruction=system_instruction
        )

        #if Gemini actually processes the request return the last content block as text and all the steps to get there.
        if interaction.steps:
            reply= interaction.steps[-1].content[0].text
            return reply, interaction.steps

    #exception handling
    except APIError as e:
        print(f"API ERROR: {e.message}")
    except Exception as e:
        print(f"UNEXPECTED EXCEPTION: {e}")

    return None, None

