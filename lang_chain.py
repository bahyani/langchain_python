import openai
import os

from dotenv import load_dotenv, find_dotenv
from google import genai
_ = load_dotenv(find_dotenv())

openai.api_key  = os.getenv('OPENAI_API_KEY')

client = genai.Client(api_key=os.getenv("OPENAI_API_KEY"))

def get_completion(prompt, model="gemini-3.6-flash"):
    # messages = [{"role": "user", "content": prompt}]
    response = client.models.generate_content(
        model=model,
        contents=prompt
    )
    # return response.choices[0].message.content
    return response.text


# Define text and prompt OUTSIDE the function
# text = """
# In a charming village, siblings Jack and Jill set out on \ 
# a quest to fetch water from a hilltop \ 
# well. As they climbed, singing joyfully, misfortune \ 
# struck—Jack tripped on a stone and tumbled \ 
# down the hill, with Jill following suit. \ 
# Though slightly battered, the pair returned home to \ 
# comforting embraces. Despite the mishap, \ 
# their adventurous spirits remained undimmed, and they \ 
# continued exploring with delight.
# """

# prompt = f"""

# Perform the following actions: 
# 1 - Summarize the following text delimited by triple \
# backticks with 1 sentence.
# 2 - Translate the summary into French.
# 3 - List each name in the French summary.
# 4 - Output a json object that contains the following \
# keys: french_summary, num_names.

# Separate your answers with line breaks.

# Text:
# ```{text}```
# """

# # Call the function and print the response
# response = get_completion(prompt)
# print(response)

customer_email = """

Arr, I be fuming that me blender lid \
flew of and splatter my kitchen walls with smoothie \
and to make matter worse, the warranty don't cover the \
cost of cleaning up me kitchen, i need help right away matey! \

"""

style = """
Spanish \
In a calm respectful tone 
"""

prompt = f""" Translate the text \
that is delimted by tripple backticks \
into a text that is {style},
text: ```{customer_email}```
"""

print(get_completion(prompt))