# Retail Trader Intent

## Introduction

**Live app:** [Retail Trader Intent](https://retailtraderintent.streamlit.app/)  
**Source code:** [GitHub repository](https://github.com/kemobaayou1/Retail_Trader_Intent_App)


I built this Streamlit app to identify trading intentions in short English Reddit-style finance posts. It predicts Buy / Increase, Sell / Decrease / Short, Hold, or No Clear Trade Intent. Slang and context matter: optimism about a company does not always imply a decision to buy.

Try the live application: **https://retailtraderintent.streamlit.app/**

The app is deployed on Streamlit Community Cloud and can be opened in a browser without signing in. It uses the same fitted model as the local version.

## Usage

### Who this guide is for

You can use the public app without knowing Python or machine learning. The local setup is for anyone who wants to run the same system on their own computer. The documentation below explains how I prepared the data, selected the model, and connected it to the interface.

### What the labels mean

| Label | What it describes | Example under the annotation rules |
|---|---|---|
| Buy / Increase | A clear action or recommendation to buy, add, or go long | “I am adding ten shares tomorrow.” |
| Sell / Decrease / Short | A clear action or recommendation to sell, reduce, exit, or short | “I sold half my position today.” |
| Hold | A clear decision or recommendation to keep an existing investment | “I am keeping my shares and not adding more.” |
| No Clear Trade Intent | No clear action, including an undecided question, news, or an opinion alone | “What do you think about this company?” |

These examples explain the intended labels; they are not promises about the model's predictions. Financial slang also needs context. “Loading up” can mean buying, “cashing out” can mean selling, and “HODL” can mean holding. A word such as “bullish” alone expresses an opinion and does not necessarily describe a trade.

### Use the public app

1. Open [the application](https://retailtraderintent.streamlit.app/). You do not need an account or an API key.
2. Paste one short English finance post into the text box. Include the title and available body together when the title needs context. The app does not fetch a Reddit link, open images, or retrieve missing comments.
3. Click **Analyze intent**. The right side displays the predicted class, its model score, and scores for all four classes.
4. Read the scores together with the text. If the result seems wrong, the model may have missed the context; a high score does not establish correctness.
5. To try a built-in example, select an example button and then click **Analyze intent**.
6. Edit the text and analyze again to get a new result. Click **Clear** to reset the input and output.

The public app may need time to wake up after inactivity. The displayed model time does not include that waiting time.


### Run on Windows

Download the repository using **Code → Download ZIP** on GitHub and extract it. Keep its folders together. Then double-click `run_windows.bat`. The launcher uses Python 3.14, creates `.venv314`, installs dependencies, and starts Streamlit. Open http://localhost:8501 if the browser does not open automatically. Keep the terminal open; press Ctrl+C to stop.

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

### Behind the scenes: from a post to a prediction

The system has two separate stages. First, I prepared labeled examples and reproduced a model offline. Second, the running app uses that saved model to classify new text. Clicking Analyze does not train the model, update its vocabulary, or add your post to the training set.


The input goes to the Streamlit server, which checks it and passes it through the saved scikit-learn pipeline. TF-IDF turns words and two-word phrases into numeric features. Logistic Regression generates a score for each class. The highest-scoring class becomes the prediction. Streamlit caches the trusted model so it is not reloaded for every interaction. No posts are intentionally written to disk and no external LLM is called. Hosting infrastructure may keep operational logs; avoid private input.

I selected Subas Subedi's TF-IDF + balanced Logistic Regression after reproducing all 52 predictions in submission 58861740. Full-test macro F1 is 0.4402, compared with 0.4810 for the strongest available participant LLM and 0.2526 for my baseline. The local pipeline is approximately 58 KB and needs no inference API. Earlier local CPU calls took a median of about 0.274 ms, excluding web overhead. A live deployed prediction displayed 1.33 ms of server model time. This was one observation, not an average, and excludes network delay, page rendering, and cold starts. A full deployed latency benchmark has not been completed.

- [Dataset card](docs/DATASET_CARD.md)
- [Model card](docs/MODEL_CARD.md)
- [Model comparison and error analysis](docs/MODEL_SELECTION.md)
- [Full-test participant leaderboard](results/full_test_leaderboard.csv)
- [Reproduction measurements](results/reproduction_metrics.json)

### Where the data came from

I used Emil Partow's [Reddit Finance Posts S&P 500 dataset](https://huggingface.co/datasets/emilpartow/reddit_finance_posts_sp500), which describes 431,923 posts collected using company keywords. I downloaded an existing dataset rather than collecting posts directly from Reddit. I prepared an 800-post candidate pool and then selected 300 posts for annotation after reviewing the pilot findings.

Each example combines the available title and body into one text field. Preparation included removing URLs and unnecessary formatting, normalizing spaces, and screening empty, deleted, removed, and duplicate items. Slang, spelling, and emojis were generally preserved because they can carry meaning. The original company field was not used as a model feature because keyword matches were sometimes inaccurate.

The candidate selection included action-language examples and general posts. It was an enriched sample rather than a representative random sample of all Reddit discussions. Some posts still lack context, such as an image mentioned by the writer.

### How I created the reference labels

Annotators used Potato with four single-choice labels. I supplied definitions, decision rules, examples, a slang glossary, and contact information. An internal pilot helped identify confusing questions, missing context, and the difference between sentiment and action. I revised the guidelines before the main annotation.

The main setup contained 50 shared posts and five groups of 50 unique posts. Six external annotators participated, with two assigned to the first unique group. I also labeled the shared set, giving each shared post seven annotations. One external annotator completed only part of the unique assignment.

I applied the following rules instead of manually resolving every disagreement:

| Part of the data | Reference-label rule | Retained items |
|---|---|---:|
| Shared set | At least four of seven annotators selected the same class | 43 |
| First unique group | Both assigned annotators agreed | 35 |
| Remaining completed unique items | Keep the single available label | 179 |
| **Total** | | **257** |

Seven shared items lacked a majority, 15 two-person items had disagreements, and 21 planned items had no saved annotation. These 43 items were excluded. The remaining references have different levels of support; a single label is less reliable than agreement among several annotators.

On the shared set, Fleiss' kappa was approximately 0.286 for the six external annotators and 0.305 when my annotations were included. Mean pairwise agreement was 51.6% and 54.0%, respectively. This shows that the task was difficult and that the reference labels have uncertainty.

### Splits, imbalance, and evaluation

I used stratified splitting with random seed 42. There were 154 training posts, 51 validation posts, and 52 test posts, with no overlapping IDs.

| Class | Training | Validation | Test | Total |
|---|---:|---:|---:|---:|
| Buy / Increase | 38 | 12 | 13 | 63 |
| Sell / Decrease / Short | 14 | 5 | 4 | 23 |
| Hold | 9 | 3 | 3 | 15 |
| No Clear Trade Intent | 93 | 31 | 32 | 156 |
| **Total** | **154** | **51** | **52** | **257** |

No Clear Trade Intent makes up about 60.7% of the retained data, so accuracy alone can hide poor performance on the smaller classes. I used **macro F1**, which calculates an F1-score for each class and gives the four scores equal weight. The competition test set originally contained 26 public and 26 private items. The comparison below uses the full 52 items rather than averaging the two leaderboard scores.

### Why I selected this model

I considered both performance and whether the model would be practical to deploy. These three candidates summarize that decision:

| Candidate | Evaluation size | Macro F1 | Practical consideration |
|---|---:|---:|---|
| Reshu Jain: GPT-OSS-120B through Groq | 52 | 0.4810 | Requires an external inference service |
| Subas Subedi: TF-IDF + balanced Logistic Regression | 52 | 0.4402 | Small local model; no external inference API |
| My TF-IDF + balanced Logistic Regression baseline | 52 | 0.2526 | Local model, but lower performance |

I chose Subas's approach because it offered a useful balance between performance and a simple deployment. Its macro F1 was about 0.041 below the strongest available participant run, but I could package it as a small CPU model without an API key. I did not measure the external model's latency or cost, so I do not claim a numerical speed or price advantage over it.

The earlier Gemini experiment had a recorded macro F1 of 0.5572 on only 50 test items. Two test IDs were missing, so I do not directly rank that result against the complete 52-item evaluations. The participant comparison includes 17 available scored runs out of 18; one run was unavailable.

This model choice used competition test results retrospectively. Those results support the deployment decision, but they are not an untouched evaluation of future changes.

### Exact model configuration

| Component | Setting |
|---|---|
| Text features | scikit-learn `TfidfVectorizer` |
| Word combinations | Unigrams and bigrams: `ngram_range=(1, 2)` |
| Vocabulary limit | `max_features=2000` |
| Stop-word filtering | `stop_words='english'` |
| Classifier | scikit-learn `LogisticRegression` |
| Class weights | `class_weight='balanced'` |
| Maximum optimization iterations | `max_iter=1000` |
| Random seed | `random_state=42` |
| Regularization and solver | Default L2, `C=1.0`, `lbfgs` |

I reproduced the fixed notebook configuration. I first fitted it on 154 training examples and evaluated it on the 51 validation examples. Validation macro F1 was 0.3186. I then refitted the complete pipeline on the combined 205 training and validation examples for the final application. Both the vocabulary and classifier were fitted again at that stage. The 52 test examples were not used to fit either component. The reproduced final predictions matched Subas's original submission on all 52 test items.

### How TF-IDF represents the text

The vectorizer learns a vocabulary from the fitting data. Unigrams represent individual words, while bigrams represent two-word combinations. TF-IDF gives weights to these features using how often they appear in a post and how broadly they appear across the fitting documents. The result is a sparse numeric vector: most possible features are absent from any one post.

The saved vectorizer applies the same learned vocabulary and weights to a new post. It does not build a new vocabulary for each request. Words outside the learned vocabulary provide no matching features. This is one reason unfamiliar slang and spelling can cause errors.

English stop-word removal is part of the reproduced model. It reduces some common words, but it can also remove meaningful words such as negations. This is a limitation of the selected configuration; changing it would create a different model that needs evaluation.

### How Logistic Regression chooses a label

The classifier learns weights connecting the text features to the four classes. For a new post, it uses those features to calculate class scores and probabilities. Balanced class weighting gives examples from smaller classes more weight during fitting, although it does not guarantee good minority-class predictions.

The application calls `predict_proba`, matches the returned scores to the model's class IDs, and displays the class with the largest value. The explicit mapping is 0 = Buy, 1 = Sell/Short, 2 = Hold, and 3 = No Clear Trade Intent. There is no second model, external LLM, rule-based override, or validated low-confidence rejection step. Even an ambiguous accepted input receives one of the four labels.

### How the application handles a request

1. Streamlit displays the text box, example buttons, and prediction panel in the browser.
2. Clicking Analyze sends the current text through `classify` in `predictor.py` on the server.
3. The function checks that the input is text, removes surrounding whitespace, and rejects empty or oversized input.
4. The trusted saved pipeline transforms the text and produces four class probabilities.
5. The function returns the label, class code, scores, word count, and measured inference time.
6. The interface displays these values and any length warning. Invalid input receives a readable message. An unexpected inference failure receives a general error message instead of exposing a traceback.

`st.cache_resource` keeps the loaded model available between interactions, avoiding repeated loading for every prediction. Session state tracks the current text and result. A result is displayed only when it belongs to the current text, so editing a post does not leave an old prediction presented as the new answer. Clear and the example buttons reset the previous result.

The joblib file contains both the fitted vectorizer and classifier. Its path is resolved relative to `predictor.py`, so users do not need to edit an absolute path. Only load the trusted project artifact: joblib files use Python serialization and should not be replaced with files from unknown sources.

### Performance and what the numbers mean

The selected model achieved **0.4402 macro F1** and **57.7% accuracy** on the full 52-post test set.

| Class | Precision | Recall | F1 | Test examples |
|---|---:|---:|---:|---:|
| Buy / Increase | 0.300 | 0.231 | 0.261 | 13 |
| Sell / Decrease / Short | 0.333 | 0.250 | 0.286 | 4 |
| Hold | 1.000 | 0.333 | 0.500 | 3 |
| No Clear Trade Intent | 0.658 | 0.781 | 0.714 | 32 |

The model performs best on the largest class and misses many Buy, Sell, and Hold examples. Hold precision of 1.000 is based on very few predictions and should not be read as reliable performance on future Hold posts.

The saved model is 58,297 bytes, approximately 58.3 KB. This is its compressed file size, not the application's memory use. Local measurements of 520 single-post calls after 30 warmups gave a median of about 0.274 ms and a 95th percentile of 0.372 ms. These measure the pipeline, not the whole browser experience. The separate deployed observation of 1.33 ms is one server measurement and is not directly a deployed average.

### Error analysis and reference-label uncertainty

I compared errors using one best available full-test run per participant, giving six participants equal representation. Seventeen items were misclassified by at least four of the six models. Two were missed by all six: one expressed a position through call-option shorthand, and another referred indirectly to a lump-sum purchase with informal spelling.

Some references also appear questionable. For example, one Sell-labeled item says the writer is strongly increasing a position. I preserved the historical references and scores rather than changing labels to improve results. The original item-level annotation vote table was not available for this analysis, so I cannot establish whether the exact common-error items also had annotator disagreement.

### Tools and responsibilities

| Tool or file | Role |
|---|---|
| Potato | Human annotation interface during dataset creation |
| Kaggle | Competition, participant submissions, and public/private scoring |
| scikit-learn | TF-IDF transformation and Logistic Regression inference |
| NumPy and SciPy | Numeric operations and sparse feature support |
| joblib | Saving and loading the fitted pipeline |
| Streamlit | Browser interface, session state, and model caching |
| Streamlit Community Cloud | Public hosting |
| GitHub | Source code and documentation |

The app runs the selected classifier on its hosting server. It does not contact Kaggle, Potato, Reddit, or a language-model provider when analyzing a post. Dataset preparation and model fitting were completed before deployment.

### Privacy and data handling

Text is sent to the Streamlit server for processing, so it is not processed entirely inside your browser. The application code does not intentionally write submitted posts to disk, add them to the dataset, or send them to an external LLM. The current input and result are kept in Streamlit session state while interacting with the app. Clear resets those application fields; it is not a promise to erase infrastructure logs. Hosting services may retain operational information. Avoid submitting private or identifying information.

### Troubleshooting

| Problem | What to do |
|---|---|
| The public app is waking up | Wait for startup, then try again; startup is excluded from the displayed model time. |
| Empty-input message | Paste a post or choose an example before clicking Analyze. |
| Length-limit message | Shorten the input to at most 5,000 characters and 500 words. |
| Warning about long input | Prefer a short self-contained post; performance above the training range has not been evaluated. |
| Python 3.14 is not found locally | Check that Python 3.14 is installed and available to the Windows `py` launcher. |
| Model file cannot be loaded | Download the complete repository, preserve the `models/` folder, and install the pinned dependencies. |
| Prediction seems wrong | Review the label rules and limitations. A new click gives the same model another input; it does not teach the model a correction. |

### Files

- `streamlit_app.py`: Streamlit interface and session state.
- `predictor.py`: validation and model inference.
- `models/trader_intent_pipeline.joblib`: trusted fitted vectorizer and classifier.
- `.streamlit/config.toml`: optional interface theme and Streamlit settings when included. The app also defines styling in `streamlit_app.py`.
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

### My work and credited sources


I defined the task, prepared the data, organized annotation, constructed reference labels, hosted the competition, evaluated approaches, and packaged the selected model and app with AI assistance. Subas Subedi supplied the selected model approach and original notebook. Emil Partow supplied the source Reddit dataset. scikit-learn and Streamlit provide the main model and interface tools.

Original notebook: https://colab.research.google.com/drive/1hX-pHQbIGzA6soU0-cDZn3vQm9kPaJAd?usp=sharing

## Limitations

### Data and annotation limits

The 257 retained posts are a small, selected sample. The source used company keywords, and my later screening also shaped which items were included. The data should not be treated as a representative survey of investors. Its posts span different periods and communities, and some depend on context that is unavailable. Agreement was limited, many references came from one annotator, and excluding unresolved disagreements may have removed particularly difficult examples.

### Language and model limits

TF-IDF learns word patterns rather than fully understanding a conversation. It may confuse a question with a decision, an opinion with an action, or someone else's action with the writer's own intention. Negation, sarcasm, mixed actions, options notation, misspellings, and unseen slang can all cause mistakes. It cannot inspect linked pages or screenshots. Non-English text and long documents are outside the evaluated setting.

### Evaluation and system limits

The test set contains only four Sell and three Hold examples. A small number of changed predictions can substantially change macro F1. I have not estimated confidence intervals or completed fairness, robustness, calibration, concurrent-user load, or end-to-end latency studies. The model always chooses a class for valid input; it does not have an evaluated “unsure” option. Hosting can sleep or become unavailable, and the displayed inference timer does not measure total user waiting time.

### Appropriate use


The dataset is small, imbalanced, and imperfectly labeled; 179 retained examples have one annotation. Full-test accuracy is 57.7%, with few Sell and Hold items. The model can mistake a question or ownership statement for an action, miss negation, and fail on unfamiliar slang, sarcasm or options shorthand. English stop-word removal can discard meaningful words. Some frequent errors may instead involve questionable reference labels. The confidence scores have not been calibrated.

The app does not assess investment quality, predict stock prices or establish that a writer actually traded. It should not be used for financial decisions. Source posts may contain offensive language. No fairness or robustness evaluation has been completed.

## License and release status

The original dataset declares CC BY 4.0; attribution is in the dataset card. Existing libraries retain their licenses. No explicit public redistribution license for the classmate's original materials was supplied; confirm permission and the final code/model license before release. Do not publish the unrelated original notebook containing a hardcoded credential.
