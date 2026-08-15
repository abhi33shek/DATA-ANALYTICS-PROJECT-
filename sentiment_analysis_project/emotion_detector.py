"""
emotion_detector.py
Detects specific emotions (joy, anger, fear, sadness, trust, etc.) in text
using the NRC Word-Emotion Association Lexicon via the nrclex package.
"""

from nrclex import NRCLex


def detect_emotions(text: str) -> dict:
    """
    Returns:
      - top_emotions: list of the single/multiple highest-scoring emotions
      - all_scores: affect frequency for every NRC emotion category
    """
    emotion = NRCLex()
    emotion.load_raw_text(text)

    if not emotion.affect_list:
        return {"top_emotions": ["none_detected"], "all_scores": emotion.affect_frequencies}

    top = emotion.top_emotions
    # top_emotions is a list of (emotion, score) tuples with the max score
    top_labels = [name for name, score in top if score > 0]
    if not top_labels:
        top_labels = ["none_detected"]

    return {"top_emotions": top_labels, "all_scores": emotion.affect_frequencies}


if __name__ == "__main__":
    samples = [
        "I am so happy and excited about this trip!",
        "I'm terrified and anxious about the storm tonight.",
        "This makes me furious, it's completely unacceptable.",
    ]
    for s in samples:
        print(s)
        print(" ", detect_emotions(s))
        print()
