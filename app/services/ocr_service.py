from openai import OpenAI

import base64
import os

from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def extract_text_from_image(
    image_path: str
):
    """
    Extract visible text from an image
    using OpenAI Vision.
    """

    try:

        # ===============================
        # FILE EXISTS
        # ===============================

        if not os.path.exists(image_path):

            return {

                "success": False,

                "text": None,

                "metadata": {},

                "error": "Image file not found."

            }

        # ===============================
        # READ IMAGE
        # ===============================

        with open(
            image_path,
            "rb"
        ) as image:

            encoded_image = base64.b64encode(
                image.read()
            ).decode("utf-8")

        # ===============================
        # OPENAI OCR
        # ===============================

        response = client.chat.completions.create(

            model="gpt-4.1-mini",

            messages=[

                {
                    "role": "system",

                    "content":
                    """
You are an OCR engine.

Extract ALL visible text.

Do not summarize.

Do not explain.

Preserve the reading order.

Return only the extracted text.
"""
                },

                {

                    "role": "user",

                    "content": [

                        {
                            "type": "text",

                            "text":
                            "Extract every visible word from this image."
                        },

                        {

                            "type": "image_url",

                            "image_url": {

                                "url":
                                f"data:image/jpeg;base64,{encoded_image}"

                            }

                        }

                    ]

                }

            ]

        )

        extracted_text = (
            response
            .choices[0]
            .message
            .content
        )

        return {

            "success": True,

            "text": extracted_text,

            "metadata": {

                "character_count":
                len(extracted_text)

            },

            "error": None

        }

    except Exception as e:

        return {

            "success": False,

            "text": None,

            "metadata": {},

            "error": str(e)

        }