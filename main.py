
from netfree_unstrict_ssl import unstrict_ssl

unstrict_ssl()
import os
import traceback

import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI
from prompts.cli_prompt4 import SYSTEM_PROMPT

# =========================
# Load Environment Variables
# =========================

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

print("\n========== STARTUP ==========")

if api_key:
    print("OPENAI_API_KEY loaded successfully")
    print(f"Key starts with: {api_key[:10]}...")
else:
    print("ERROR: OPENAI_API_KEY not found")

print("=============================\n")

# =========================
# Create OpenAI Client
# =========================

client = OpenAI(
    api_key=api_key
)

print("OpenAI client created successfully")



# =========================
# Main Function
# =========================

def generate_command(user_input: str) -> str:

    print("\n========================================")
    print("generate_command called")
    print(f"User Input: {user_input}")
    print("========================================")

    try:

        print("Sending request to OpenAI...")

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=0,
            timeout=30,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": user_input
                }
            ]
        )

        print("Response received successfully")

        result = response.choices[0].message.content

        print(f"Raw Response: {result}")

        if result:
            result = result.strip()

        print(f"Final Result: {result}")

        return result

    except Exception as e:

        print("\n!!!!!!!!!! EXCEPTION !!!!!!!!!!")
        print("Exception Type:")
        print(type(e))

        print("\nException Message:")
        print(str(e))

        print("\nFull Traceback:")
        traceback.print_exc()

        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!\n")

        return f"{type(e).__name__}: {str(e)}"

# =========================
# Gradio UI
# =========================

demo = gr.Interface(
    fn=generate_command,
    inputs=gr.Textbox(
        lines=3,
        label="Natural Language Request",
        placeholder="Show all files in the current directory"
    ),
    outputs=gr.Textbox(
        label="Windows Command"
    ),
    title="Windows CLI Agent",
    description="Convert natural language into a Windows terminal command."
)

# =========================
# Startup Test
# =========================

if __name__ == "__main__":

    print("\n========== OPENAI TEST ==========")

    try:

        test_response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "user",
                    "content": "Say hello"
                }
            ]
        )

        print("TEST SUCCESS")
        print("Model responded:")

        print(test_response.choices[0].message.content)

    except Exception as e:

        print("TEST FAILED")
        print("Exception Type:")
        print(type(e))

        print("Exception Message:")
        print(str(e))

        traceback.print_exc()

    print("=================================\n")

    demo.launch()