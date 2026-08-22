import whisper


class AudioTranscriber:

    def __init__(self):

        self.model = whisper.load_model("base")


    def transcribe(self, path):

        try:

            result = self.model.transcribe(
                path
            )

            return result["text"]

        except Exception as e:

            return str(e)



audio_transcriber = AudioTranscriber()


def transcribe_audio(path):

    return audio_transcriber.transcribe(path)