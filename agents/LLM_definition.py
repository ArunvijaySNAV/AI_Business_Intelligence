import os
from dotenv import load_dotenv
from crewai import LLM

# Loading api credential from the .env files.
load_dotenv()

# Exception function from the llm rate limit.
class ModelError(Exception):
    """This might be initiated when the model reflects with error"""
    pass

def check_model_error(llm: str):
    if llm.error_msg:
        raise ModelError(f'ModelError: {llm.error_msg}')
        return False
    else:
        return True

try:
    llm = LLM(
            model='gemini/gemini-2.5-flash',
            temperature=0.1,
            api_key=os.getenv('MODEL_LLM')
        )
    model_name = llm.model
    context_size = llm.get_context_window_size()

except ModelError as e:
    print(e)

if __name__ == '__main__':
    response = llm.call('hi')
    print(response)