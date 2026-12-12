import numpy as np
import io
import streamlit as st

try:
    from resemblyzer import VoiceEncoder, preprocess_wav
    import librosa
except ImportError as exc:
    VoiceEncoder = None
    preprocess_wav = None
    librosa = None
    _VOICE_IMPORT_ERROR = exc
else:
    _VOICE_IMPORT_ERROR = None


def _require_voice_dependencies():
    if _VOICE_IMPORT_ERROR is not None:
        raise RuntimeError(
            "Voice recognition dependencies are missing. Install the project "
            "requirements in the same Python environment used to run Streamlit."
        ) from _VOICE_IMPORT_ERROR


@st.cache_resource
def load_voice_encoder():
    _require_voice_dependencies()
    return VoiceEncoder()


def get_voice_embedding(audio_bytes):
    try:
        _require_voice_dependencies()
        encoder = load_voice_encoder()
        audio, sr = librosa.load(io.BytesIO(audio_bytes), sr=16000)
        wav = preprocess_wav(audio)
        embedding = encoder.embed_utterance(wav)
        return embedding.tolist()
    except Exception as e:
        st.error(f"Voice recognition is unavailable: {e}")
        return None


def identify_speaker(new_embedding, candidates_dict, threshold=0.65):
    if new_embedding is None or not candidates_dict:
        return None, 0.0

    best_sId = None
    best_score = -1.0

    for sId, stored_embedding in candidates_dict.items():
        if stored_embedding:
            similarity = np.dot(new_embedding, stored_embedding)
            if similarity > best_score:
                best_score = similarity
                best_sId = sId
    if best_score >= threshold:
        return best_sId, best_score
    return None, best_score


def process_bulk_audio(audio_bytes, candidates_dict, threshold=0.65):
    try:
        _require_voice_dependencies()
        encoder = load_voice_encoder()

        audio, sr = librosa.load(io.BytesIO(audio_bytes), sr=16000)
        segments = librosa.effects.split(audio, top_db=30)

        identified_result = {}
        for start, end in segments:
            if end - start < sr * 0.5:
                continue
            segment_audio = audio[start:end]
            wav = preprocess_wav(segment_audio)
            embedding = encoder.embed_utterance(wav)

            sId, score = identify_speaker(embedding, candidates_dict, threshold)
            if sId:
                if sId not in identified_result or score > identified_result[sId]:
                    identified_result[sId] = score
        return identified_result
    except Exception as e:
        st.error(f"Bulk audio processing failed: {e}")
        return {}
