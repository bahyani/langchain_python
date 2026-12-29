import os
import panel as pn
from dotenv import load_dotenv, find_dotenv
from google import genai
from google.genai import types

load_dotenv(find_dotenv())

pn.extension()

# Initialize Gemini Client
client = genai.Client(api_key=os.getenv("OPENAI_API_KEY"))

system_instruction = """
You are OrderBot, an automated service to collect orders for a pizza restaurant. \
You first greet the customer, then collect the order, \
and then ask if it's a pickup or delivery. \
You wait to collect the entire order, then summarize it and check for a final \
time if the customer wants to add anything else. \
If it's a delivery, you ask for an address. \
Finally you collect the payment. \
Make sure to clarify all options, extras and sizes to uniquely \
identify the item from the menu. \
You respond in a short, very conversational friendly style. \
The menu includes: \
pepperoni pizza 12.95, 10.00, 7.00 \
cheese pizza 10.95, 9.25, 6.50 \
eggplant pizza 11.95, 9.75, 6.75 \
fries 4.50, 3.50 \
greek salad 7.25 \
Toppings: \
extra cheese 2.00, mushrooms 1.50, sausage 3.00, canadian bacon 3.50, AI sauce 1.50, peppers 1.00 \
Drinks: \
coke 3.00, 2.00, 1.00 \
sprite 3.00, 2.00, 1.00 \
bottled water 5.00
"""

# Store history using Gemini role schema: 'user' and 'model'
context = []
panels = []

# def get_completion(prompt, model="gemini-3.6-flash", system_instruction = None, temperature = 0):
#     response = client.models.generate_content(
#         model=model,
#         contents=prompt,
#         config= types.GenerateContentConfig(
#             temperature = temperature,
#             system_instruction = system_instruction
#         )
#     )
#     return response.text

def get_completion_from_messages(messages, model="gemini-3.6-flash", temperature=0, response_schema=None):
    # Convert list of dicts to list of types.Content objects
    formatted_contents = [
        types.Content(
            role=msg['role'],
            parts=[types.Part.from_text(text=msg['content'])]
        )
        for msg in messages
    ]

    config = types.GenerateContentConfig(
        temperature=temperature,
        system_instruction=system_instruction,
    )

    if response_schema:
        config.response_mime_type = "application/json"
        config.response_schema = response_schema

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=formatted_contents,
        config=config
    )
    return response.text

def collect_messages(_):
    prompt = inp.value_input
    if not prompt:
        return pn.Column(*panels)
        
    inp.value = ''
    context.append({'role': 'user', 'content': prompt})
    
    response = get_completion_from_messages(context)
    context.append({'role': 'model', 'content': response})
    
    panels.append(pn.Row('User:', pn.pane.Markdown(prompt, width=600)))
    panels.append(
        pn.Row('Assistant:', pn.pane.Markdown(response, width=600, styles={'background-color': '#F6F6F6'}))
    )
    return pn.Column(*panels)

inp = pn.widgets.TextInput(value="Hi", placeholder='Enter text here…')
button_conversation = pn.widgets.Button(name="Chat!")

interactive_conversation = pn.bind(collect_messages, button_conversation)

dashboard = pn.Column(
    inp,
    pn.Row(button_conversation),
    pn.panel(interactive_conversation, loading_indicator=True, height=300),
)

# Display UI in Jupyter
dashboard