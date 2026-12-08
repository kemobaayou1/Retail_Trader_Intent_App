from html import escape
import streamlit as st
from predictor import load_model, classify

st.set_page_config(page_title='Retail Trader Intent', layout='wide')
st.markdown('''<style>
.block-container{max-width:1160px;padding-top:2.4rem;padding-bottom:2rem}
h1{font-size:3.1rem!important;line-height:1.15!important;letter-spacing:-1.8px!important;color:#1d243c}
h2,h3,p{color:#1d243c}.intro-text{color:#657087;font-size:1.06rem;max-width:650px;line-height:1.65}
.section-label{color:#6651bc;font-size:.72rem;font-weight:700;letter-spacing:1.6px;margin-top:1.5rem}
.predicted-label{font-size:1.85rem;font-weight:700;line-height:1.25;margin:1.0rem 0;color:#1d243c}
.confidence-value{font-size:2rem;color:#377e79;font-weight:700}
.small-note{font-size:.8rem;color:#657087;line-height:1.6}
</style>''', unsafe_allow_html=True)

@st.cache_resource
def get_model():
    return load_model()

EXAMPLES = {
    'Buying more shares': 'I am buying another 20 shares tomorrow because I want to increase my position.',
    'Selling a position': 'I am selling half of my shares today and taking profits.',
    'Keeping an investment': 'I already own this stock and I am keeping my shares for another year.',
    'A question without a decision': 'Should I buy this stock or wait? I have not decided yet.',
}

def fill_example(text):
    st.session_state.post = text
    st.session_state.prediction = None
    st.session_state.error = None

def clear():
    fill_example('')

st.session_state.setdefault('post', '')
st.session_state.setdefault('prediction', None)
st.session_state.setdefault('error', None)

st.caption('Retail Trader Intent')
st.markdown('<p class="section-label">ARI 510 · TEXT CLASSIFICATION</p>', unsafe_allow_html=True)
st.title('What action does this post express?')
st.markdown('<p class="intro-text">Explore buying, selling, and holding intentions in Reddit finance language. Paste a short English post, including its title if available.</p>', unsafe_allow_html=True)
st.divider()
left, right = st.columns([1.12, 1], gap='large')
with left:
    st.subheader('Your post')
    st.text_area('Reddit finance post', key='post', height=220, max_chars=5000,
                 placeholder='Paste a post here, or try an example below…', label_visibility='collapsed')
    st.caption('Best suited to short posts. Limit: 5,000 characters and 500 words.')
    actions = st.columns([1,1])
    if actions[0].button('Analyze intent', type='primary', use_container_width=True):
        try:
            result = classify(get_model(), st.session_state.post)
            st.session_state.prediction = {'text':st.session_state.post, 'result':result}
            st.session_state.error = None
        except ValueError as exc:
            st.session_state.prediction = None
            st.session_state.error = str(exc)
        except Exception:
            st.session_state.prediction = None
            st.session_state.error = 'The model could not complete this request. Please try again or contact the project maintainer.'
    actions[1].button('Clear', on_click=clear, use_container_width=True)
    if st.session_state.error:
        st.error(st.session_state.error)
    st.markdown('#### Try an example')
    st.caption('These are real model inputs, not guaranteed correct predictions.')
    for name,text in EXAMPLES.items():
        st.button(name, key='example_'+name, on_click=fill_example, args=(text,), use_container_width=True)
with right:
    st.subheader('Prediction')
    entry = st.session_state.prediction
    if entry and entry['text'] == st.session_state.post:
        result = entry['result']
        st.markdown('<p class="section-label">PREDICTED INTENT</p>', unsafe_allow_html=True)
        st.markdown(f'<p class="predicted-label">{escape(result["label"])}</p>', unsafe_allow_html=True)
        st.markdown(f'<span class="confidence-value">{result["confidence"]:.1%}</span> &nbsp; model confidence score', unsafe_allow_html=True)
        st.caption('Scores are uncalibrated. A high score does not guarantee a correct prediction.')
        for score in result['scores']:
            st.write(f"{score['label']} — {score['score']:.1%}")
            st.progress(score['score'])
        if result['warning']:
            st.warning(result['warning'])
        st.caption(f"Server model time: {result['prediction_ms']:.2f} ms · {result['word_count']} words. Excludes page rendering and network delay.")
    else:
        st.markdown('### Read the action, not just the mood.')
        st.write('“Bullish” can express an opinion. A clear decision to buy is a different signal.')
        st.caption('Your model result will appear here after you analyze the current text.')

st.divider()
st.subheader('How to read the result')
a,b = st.columns(2, gap='large')
with a:
    st.markdown('**Four possible labels**')
    st.markdown('**Buy / Increase:** buy, add, or go long.\n\n**Sell / Decrease / Short:** sell, reduce, or short.\n\n**Hold:** keep an existing position.\n\n**No Clear Trade Intent:** no clear action.')
with b:
    st.markdown('**A small model with real limits**')
    st.write('This classifier uses word patterns learned from 205 posts. It may miss sarcasm, negation, options shorthand, and unfamiliar slang. Its full-test macro F1 is 0.440 on 52 posts with imperfect reference labels.')
with st.expander('Model, confidence, and privacy details'):
    st.write('TF-IDF + Logistic Regression, reproduced from Subas Subedi’s competition approach. Scores represent relative class preferences and have not been calibrated against correctness. English stop-word removal can discard important words, including negations.')
    st.write('Inputs are processed on the app’s server. This app does not intentionally save post text or call an external LLM. Hosting infrastructure may keep operational logs; do not enter private information.')
st.caption('Model approach: Subas Subedi')
