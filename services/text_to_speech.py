from gtts import gTTS
import io

def text_to_speech(text):

    tts = gTTS(text)

    audio_bytes = io.BytesIO()

    tts.write_to_fp(audio_bytes)

    return audio_bytes.getvalue()