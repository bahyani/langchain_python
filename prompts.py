import openai
import os

from dotenv import load_dotenv, find_dotenv
from google import genai
from google.genai import types
from IPython.display import HTML, display

load_dotenv()

client = genai.Client(api_key=os.getenv("OPENAI_API_KEY"))

def get_completion(prompt, model="gemini-3.6-flash", temperature = 0):
    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config= types.GenerateContentConfig(
            temperature = temperature
        )
    )
    return response.text

text = f"""
The morning of August 26 began quietly in the Himalayan mountains of Nepal.

Villages along the rivers were waking up. Roads carried travelers and pilgrims, while workers prepared for another ordinary day. The mountains stood silently above them, covered in snow and ice.

Then, without much warning, the mountains changed.

A massive collapse of ice and rock high in the Himalayas sent an enormous surge of water and debris into the river system. The water rushed through the narrow valleys, growing stronger as it moved downstream.

Within minutes, the peaceful rivers had become raging torrents.

The flood swept through communities near the Nepal–Tibet border, destroying homes, roads and bridges. In some places, river levels rose dramatically in a matter of minutes. Buildings were torn apart and vehicles were carried away by the force of the water.

People ran for higher ground.

Families searched desperately for one another. Travelers and pilgrims who had been passing through the region suddenly found themselves trapped by broken roads and destroyed bridges. The disaster also affected the important Gyirong border area between Nepal and Tibet.

For rescuers, the situation was extremely difficult. Roads had disappeared beneath mud and debris, while damaged bridges made many communities almost impossible to reach. Helicopters, soldiers, police officers and emergency workers were sent into the affected areas to search for survivors.

But the mountains were still dangerous.

Another threat emerged when a temporary lake formed behind debris near the border. Authorities feared that if the water broke through, another devastating flood could sweep downstream. Rescue operations were temporarily disrupted as officials assessed the danger.

As the hours passed, the scale of the tragedy became clearer.

Hundreds of people were confirmed dead, while more than a thousand were reported missing across Nepal and Tibet. Many of those missing were foreign travelers and pilgrims, making the disaster an international tragedy as well as a national one.

Yet amid the destruction, there were also stories of courage.

Rescuers continued searching through mud and broken concrete. Soldiers carried injured people to safety. Communities opened their doors to those who had lost their homes. Families waited anxiously for news of loved ones, refusing to give up hope.

The flood also raised difficult questions about the future.

Scientists believe the disaster was connected to a collapse of glacier ice and rock. Researchers have warned that a warming climate is making Himalayan glaciers and mountain slopes increasingly unstable, increasing the risk of sudden floods, landslides and other disasters.

For Nepal, the flood was more than a natural disaster. It was a reminder of the enormous power of the Himalayas—and of how quickly a peaceful morning can turn into a fight for survival.

As rescue teams continued their work, the people of Nepal faced the difficult task of rebuilding.

The rivers would eventually become quiet again.

But for the families who lost someone, the sound of that water would never be forgotten.
"""
# example 1
prompt_1 = f"""
Perform the following actions: 
1 - Summarize the following text delimited by triple \
backticks with 1 sentence.
2 - Translate the summary into French.
3 - List each name in the French summary.
4 - Output a json object that contains the following \
keys: french_summary, num_names.

Separate your answers with line breaks.

Format everything as HTML that can be used in a website. 
Place the description in a <div> element.

Text:
```{text}```
"""
response = get_completion(prompt_1, temperature = 0.2)
print("Completion for prompt 1:")
# print(response)

# display(HTML(response))
print(response.text)
