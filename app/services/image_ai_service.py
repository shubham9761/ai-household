import base64
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


# ==========================================
# ENCODE IMAGE
# ==========================================

def encode_image(
    image_path: str
):

    with open(
        image_path,
        "rb"
    ) as image_file:

        return base64.b64encode(
            image_file.read()
        ).decode("utf-8")


# ==========================================
# ANALYZE IMAGE
# ==========================================

def analyze_image(

    image_path: str,

    user_question: str

):

    try:

        image_base64 = encode_image(
            image_path
        )

        response = client.chat.completions.create(

            model="gpt-4.1",

            messages=[

                {

                    "role": "system",

                    "content":
                    (
                        "You are an expert AI assistant. "
                        "Analyze the uploaded image carefully. "
                        "Answer the user's question accurately. "
                        "If the image contains receipts, bills, "
                        "medical reports, screenshots, documents "
                        "or household items, explain them clearly."
                    )

                },

                {

                    "role": "user",

                    "content": [

                        {
                            "type": "text",
                            "text": user_question
                        },

                        {
                            "type": "image_url",

                            "image_url": {

                                "url":
                                f"data:image/jpeg;base64,{image_base64}"

                            }

                        }

                    ]

                }

            ]

        )

        return {

            "success": True,

            "description":
            response.choices[0].message.content

        }

    except Exception as e:

        return {

            "success": False,

            "error": str(e)

        }