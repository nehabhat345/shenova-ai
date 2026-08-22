class GaiaRouter:
    """
    Conservative GAIA router.

    Attachment-aware routing should ideally be performed by the caller,
    but these rules are safer than broad keyword matching.
    """

    def classify(self, question, files=None):
        q = (question or "").lower()
        files = files or []

        # Attachment extension is stronger evidence than generic words.
        extensions = {str(f).lower().rsplit(".", 1)[-1] for f in files if "." in str(f)}

        if extensions & {"xlsx", "xls", "csv"}:
            return "excel"

        if extensions & {"png", "jpg", "jpeg", "webp", "gif"}:
            return "image"

        if extensions & {"mp3", "wav", "m4a", "flac", "ogg"}:
            return "audio"

        if extensions & {"mp4", "mov", "avi", "mkv", "webm"}:
            return "video"

        if extensions & {"pdf"}:
            return "pdf"

        if extensions & {"txt", "md"}:
            return "text"

        if extensions & {"py"}:
            return "python"

        # Explicit video links/questions.
        if "youtube.com/" in q or "youtu.be/" in q or "video" in q:
            return "video"

        # Explicit audio language.
        if any(x in q for x in ("audio", "recording", "voice memo", "listen to")):
            return "audio"

        # Explicit visual language.
        if any(x in q for x in ("image", "picture", "screenshot", "chess position", "diagram")):
            return "image"

        # Python/code execution.
        if any(x in q for x in (
            "python code", "python script", "execute the code",
            "run this code", "what is the output"
        )):
            return "python"

        # Spreadsheet language.
        if any(x in q for x in (
            ".xlsx", ".xls", "excel", "spreadsheet", "table contains"
        )):
            return "excel"

        # Mathematical reasoning.
        if any(x in q for x in (
            "calculate", "formula", "equation", "probability",
            "commutative", "subset", "sequence"
        )):
            return "math"

        # Research/web questions.
        if any(x in q for x in (
            "wikipedia", "who was", "who is", "which country",
            "which city", "where were", "what year", "what number",
            "surname", "recipient", "award", "article", "paper",
            "published", "mentioned", "nominated"
        )):
            return "research"

        return "general"
