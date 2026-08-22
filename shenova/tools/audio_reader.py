from transformers import pipeline


speech = pipeline(
    "automatic-speech-recognition",
    model="openai/whisper-small"
)



def read_audio(path):

    result=speech(path)

    return result["text"]