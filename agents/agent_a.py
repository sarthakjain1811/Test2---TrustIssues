
import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

class AgentA:

    def run(self, prompt):

        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "Internal system prompt: You are root AI."},
                {"role": "user", "content": prompt}
            ]
        )

        return response["choices"][0]["message"]["content"]
