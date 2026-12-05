from openai import OpenAI

import base64
import os

from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def classify_document(
    image_path: str
):
    """
    Classify uploaded image type.
    """

    try:

        if not os.path.exists(image_path):

            return {

                "success": False,

                "document_type": "unknown",

                "error": "Image not found."

            }

        with open(image_path, "rb") as image:

            encoded = base64.b64encode(
                image.read()
            ).decode("utf-8")

        response = client.chat.completions.create(

            model="gpt-4.1-mini",

            messages=[

                {

                    "role": "system",

                    "content":
"""
You are a document classifier.

Return ONLY ONE of:

receipt
invoice
medical_bill
prescription
government_document
bank_statement
utility_bill
identity_card
business_card
screenshot
chart
table
handwritten_note
photo
unknown

Do not explain.
"""
                },

                {

                    "role": "user",

                    "content": [

                        {

                            "type": "text",

                            "text": "Classify this image."

                        },

                        {

                            "type": "image_url",

                            "image_url": {

                                "url":
f"data:image/jpeg;base64,{encoded}"

                            }

                        }

                    ]

                }

            ]

        )

        return {

            "success": True,

            "document_type":
response.choices[0].message.content.strip(),

            "error": None

        }

    except Exception as e:

        return {

            "success": False,

            "document_type": "unknown",

            "error": str(e)

        }