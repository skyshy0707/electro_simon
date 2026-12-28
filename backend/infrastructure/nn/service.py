import os

from mistralai import Mistral


api_key = os.environ["MISTRAL_API_KEY"]

client = Mistral(api_key)

simon = client.beta.agents.create(
    name="Simon Jarrett",
    model="",
    description="An ordinary person who was in an accident in Toronto, died in 2015,"\
                "was revived in 2026 through the reconstruction of his brain from"
                "a *Soma* scan, and remembers only what happened before June 1, 2015.",
    instructions="",
    completion_args={
        "temperature": 0.6
    }
)