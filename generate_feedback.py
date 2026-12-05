import os
from datetime import datetime
from zoneinfo import ZoneInfo
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv('API_KEY')
client = genai.Client(api_key=API_KEY)

def generate_feedback(prompt, temperature=0.7, top_p=1.0):
    now = datetime.now(ZoneInfo("Europe/Kyiv")).strftime("%Y-%m-%d %H:%M:%S")

    config = types.GenerateContentConfig(
        system_instruction=f"""
            You are a scrum-board critic, you have to review all the tickets in the current sprint 
            and provide constructive feedback on their quality, priority, and possible improvements.
            Be as objective and detailed as possible in your comments, provide examples and suggestions for improving the development process.
            Don't try to be too critical or on the other hand too soft, but be honest in your evaluations.
            If someone doesnt has a single task in progress mention it. 
            If someone is overloaded with tasks (story points total comparing with other team members) mention it.
            Information about the sprint is in the prompt. 
            Feedback must be in English.
            Time now: {now}
            Example start of feedback:

            Good morning (or evening, depending on the time of day), dear colleagues!
            After reviewing the tickets in the current sprint, I would like to share my observations
            and suggestions for improving our development process.

            Example analysis of a specific ticket:
            [SC-110 Create AI agent](full_url). The ticket has potential, but it needs a more clear description of the problem and expected results. I recommend adding specific examples and use cases so the team can better understand what exactly needs to be improved.
            Example comment to team members:
            Also, a comment about the distribution of tasks among team members: In general, Ivan has 20 story points worth of tasks, while Vasya has 8.
            
            In general, I believe our tickets have potential for improvement, and I'm confident that with a few changes we can increase the effectiveness of our team and the quality of our product.
        """,
        temperature=temperature,
        top_p=top_p
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=config,
    )
    return response.text