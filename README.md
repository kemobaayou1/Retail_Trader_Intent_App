# Retail Trader Intent

## Introduction

I built this Streamlit app to identify trading intentions in short English Reddit-style finance posts. It predicts Buy / Increase, Sell / Decrease / Short, Hold, or No Clear Trade Intent. Slang and context matter: optimism about a company does not always imply a decision to buy.

Try the live application: **https://retailtraderintent.streamlit.app/**

The app is deployed on Streamlit Community Cloud and can be opened in a browser without signing in. It uses the same fitted model as the local version.

## Usage

### Run on Windows

Extract this complete folder and double-click `run_windows.bat`. The launcher uses Python 3.14, creates `.venv314`, installs dependencies, and starts Streamlit. Open http://localhost:8501 if the browser does not open automatically. Keep the terminal open; press Ctrl+C to stop.

### Run from a terminal

In a Python 3.14 environment, from the project folder:

```bash
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

The model is bundled in `models/`, so users do not need to train it or edit paths. No API key is required. This Streamlit version does not provide an application prediction API.

### Use the interface

Paste an English finance post, or select one of the four example buttons. Click Analyze intent to display the predicted label and all four class scores. Clear resets the input and output. Edited text needs a new analysis; the previous result is not shown as a prediction for changed input.

The app rejects empty input, non-text values in the inference function, more than 5,000 characters, and more than 500 words. It warns for input longer than 100 words because the original training posts contained 5–99 words. The supported input limit is a resource limit, not evidence of accuracy on long text.

Scores are uncalibrated model probabilities. They express the model's relative class preferences, not a verified probability that the answer is correct. The app displays server model time; that excludes page rendering, network delay, and startup.

### Examples

| Input | Observed model output |
|---|---|
| I am buying another 20 shares tomorrow because I want to increase my position. | Buy / Increase |
| I am selling half of my shares today and taking profits. | Sell / Decrease / Short |
| I already own this stock and I am keeping my shares for another year. | Buy / Increase; a mistake under the Hold guideline |
| Should I buy this stock or wait? I have not decided yet. | Buy / Increase; a mistake under the No Clear guideline |

These are actual model predictions, not hardcoded answers. The mistakes are useful for an honest demonstration.

## Documentation

The input goes to the Streamlit server, which checks it and passes it through the saved scikit-learn pipeline. TF-IDF turns words and two-word phrases into numeric features. Logistic Regression generates a score for each class. The highest-scoring class becomes the prediction. Streamlit caches the trusted model so it is not reloaded for every interaction. No posts are intentionally written to disk and no external LLM is called. Hosting infrastructure may keep operational logs; avoid private input.

I selected Subas Subedi's TF-IDF + balanced Logistic Regression after reproducing all 52 predictions in submission 58861740. Full-test macro F1 is 0.4402, compared with 0.4810 for the strongest available participant LLM and 0.2526 for my baseline. The local pipeline is approximately 58 KB and needs no inference API. Earlier local CPU calls took a median of about 0.274 ms, excluding web overhead. A live deployed prediction displayed 1.33 ms of server model time. This was one observation, not an average, and excludes network delay, page rendering, and cold starts. A full deployed latency benchmark has not been completed.

- [Dataset card](docs/DATASET_CARD.md)
- [Model card](docs/MODEL_CARD.md)
- [Model comparison and error analysis](docs/MODEL_SELECTION.md)
- [Full-test participant leaderboard](results/full_test_leaderboard.csv)
- [Reproduction measurements](results/reproduction_metrics.json)

### Files

- `streamlit_app.py`: Streamlit interface and session state.
- `predictor.py`: validation and model inference.
- `models/trader_intent_pipeline.joblib`: trusted fitted vectorizer and classifier.
- `.streamlit/config.toml`: interface theme and Streamlit settings.
- `requirements.txt`: pinned dependencies.
- `run_windows.bat`: Python 3.14 local setup and launcher.
- `docs/`: dataset/model cards and approach selection.
- `results/`: scores and measurements.

### Deployment and maintenance

The current deployment is available at https://retailtraderintent.streamlit.app/. To reproduce the deployment:

1. Upload the contents of this folder to a GitHub repository, preserving the `models/`, `docs/`, `results/`, and `.streamlit/` folders. Do not upload `.venv314`, secrets, API credentials, or unrelated notebooks.
2. Sign in at https://share.streamlit.io and connect the GitHub repository.
3. Choose Create app / Deploy app, select the repository and branch, and set the main file to `streamlit_app.py` if it is at the root. If it is inside a folder, use that relative path instead.
4. In advanced settings, choose Python 3.14 if available. The pinned numerical packages also support Python 3.12, which was used for the original reproduction, if that is the available cloud runtime.
5. Deploy and wait for dependency installation and model loading.
6. Test the public link, examples, empty input, and long input from a separate browser session. Record deployed timing and any cold-start delay.
7. Keep the app accessible from the presentation through at least 48 hours afterward. Free hosting may sleep when inactive; open and check it before the presentation.

No Dockerfile or Google Cloud account is needed for this hosting option.

## Live deployment checks

I checked the public app in a separate browser session. It opened without authentication. The buying example returned Buy / Increase with a model confidence score of 40.9%. The empty-input check displayed a helpful message, and a 501-word input was rejected without a crash. All four class scores were visible.

The confidence is not measured accuracy. The deployed model still makes the mistakes shown in the examples above. Local functional checks and prediction reproduction do not establish performance on every possible user input.

## Contributions

I defined the task, prepared the data, organized annotation, constructed reference labels, hosted the competition, evaluated approaches, and packaged the selected model and app with AI assistance. Subas Subedi supplied the selected model approach and original notebook. Emil Partow supplied the source Reddit dataset. scikit-learn and Streamlit provide the main model and interface tools.

Original notebook: https://colab.research.google.com/drive/1hX-pHQbIGzA6soU0-cDZn3vQm9kPaJAd?usp=sharing

## Limitations

The dataset is small, imbalanced, and imperfectly labeled; 179 retained examples have one annotation. Full-test accuracy is 57.7%, with few Sell and Hold items. The model can mistake a question or ownership statement for an action, miss negation, and fail on unfamiliar slang, sarcasm or options shorthand. English stop-word removal can discard meaningful words. Some frequent errors may instead involve questionable reference labels. The confidence scores have not been calibrated.

The app does not assess investment quality, predict stock prices or establish that a writer actually traded. It should not be used for financial decisions. Source posts may contain offensive language. No fairness or robustness evaluation has been completed.

## License and release status

The original dataset declares CC BY 4.0; attribution is in the dataset card. Existing libraries retain their licenses. No explicit public redistribution license for the classmate's original materials was supplied; confirm permission and the final code/model license before release. Do not publish the unrelated original notebook containing a hardcoded credential.
