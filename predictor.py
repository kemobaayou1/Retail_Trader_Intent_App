"""Inference for the reproduced Subas Subedi pipeline."""
from pathlib import Path
from time import perf_counter
import joblib
LABELS = {0:'Buy / Increase', 1:'Sell / Decrease / Short', 2:'Hold', 3:'No Clear Trade Intent'}
MODEL_PATH = Path(__file__).resolve().parent / 'models' / 'trader_intent_pipeline.joblib'

def load_model():
    return joblib.load(MODEL_PATH)

def classify(model, text):
    if not isinstance(text, str):
        raise ValueError('Please provide the post as text.')
    text = text.strip()
    if not text:
        raise ValueError('Please enter a post before analyzing it.')
    words = len(text.split())
    if len(text) > 5000 or words > 500:
        raise ValueError('Please use at most 5,000 characters and 500 words.')
    start = perf_counter()
    probabilities = model.predict_proba([text])[0]
    classes = [int(c) for c in model.classes_]
    best = int(probabilities.argmax())
    return {'label':LABELS[classes[best]], 'code':classes[best],
            'confidence':float(probabilities[best]),
            'scores':[{'code':c,'label':LABELS[c],'score':float(v)} for c,v in zip(classes,probabilities)],
            'prediction_ms':(perf_counter()-start)*1000, 'word_count':words,
            'warning':'This is longer than the training posts (5–99 words). Performance on this length has not been evaluated.' if words>100 else None}
