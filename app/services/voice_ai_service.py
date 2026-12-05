from openai import OpenAI

import os

from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

SUPPORTED_AUDIO_EXTENSIONS = {
    ".mp3",
    ".wav",
    ".m4a",
    ".aac"
}

MAX_AUDIO_SIZE_MB = 25


def transcribe_audio(audio_path: str):
    """
    Convert uploaded audio into text.
    """

    try:

        # ======================================
        # FILE EXISTS
        # ======================================

        if not os.path.exists(audio_path):

            return {

                "success": False,

                "transcript": None,

                "language": None,

                "duration": None,

                "error": "Audio file not found."

            }

        # ======================================
        # EXTENSION VALIDATION
        # ======================================

        extension = os.path.splitext(
            audio_path
        )[1].lower()

        if extension not in SUPPORTED_AUDIO_EXTENSIONS:

            return {

                "success": False,

                "transcript": None,

                "language": None,

                "duration": None,

                "error": "Unsupported audio format."

            }

        # ======================================
        # FILE SIZE
        # ======================================

        file_size_mb = (
            os.path.getsize(audio_path)
            / (1024 * 1024)
        )

        if file_size_mb > MAX_AUDIO_SIZE_MB:

            return {

                "success": False,

                "transcript": None,

                "language": None,

                "duration": None,

                "error": f"Audio exceeds {MAX_AUDIO_SIZE_MB} MB."

            }

        # ======================================
        # TRANSCRIPTION
        # ======================================

        with open(audio_path, "rb") as audio:

            response = client.audio.transcriptions.create(

                model="gpt-4o-mini-transcribe",

                file=audio

            )

        return {

            "success": True,

            "transcript": response.text,

            "language": getattr(response, "language", None),

            "duration": None,

            "error": None

        }

    except Exception as e:

        return {

            "success": False,

            "transcript": None,

            "language": None,

            "duration": None,

            "error": str(e)

        }