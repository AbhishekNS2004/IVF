# translator.py
"""
Provides `translate_text`. Attempts to use `googletrans` if available,
but falls back to a no-op translator when the package is not installed
or is incompatible with the current Python version.
"""
try:
    from googletrans import Translator

    def translate_text(text, src_lang, dest_lang):
        translator = Translator()
        try:
            translation = translator.translate(text, src=src_lang, dest=dest_lang)
            return {
                "original": text,
                "translated": translation.text,
                "pronunciation": getattr(translation, 'pronunciation', '')
            }
        except Exception as e:
            return {"error": str(e)}
except Exception:
    def translate_text(text, src_lang, dest_lang):
        # Fallback: return the original text as "translated" when googletrans
        # cannot be installed or imported (e.g., incompatible Python).
        return {"original": text, "translated": text, "pronunciation": ""}