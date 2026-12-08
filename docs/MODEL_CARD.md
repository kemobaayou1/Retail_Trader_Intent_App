# Model Card: Retail Trader Intent Classifier

## Model summary

I selected a TF-IDF + Logistic Regression classifier based on Subas Subedi's competition submission. I reproduced the pipeline and confirmed that it generates the same predictions for all 52 test posts as submission 58861740. This is a traditional supervised text classifier, not an LLM and not a stock-price forecasting model.

Input is a short English finance-related post, including its title and available body. Output is one of four labels: Buy / Increase, Sell / Decrease / Short, Hold, or No Clear Trade Intent.

## Why I chose it

The strongest available participant run used GPT-OSS-120B through Groq and scored 0.4810 macro F1 on the full test set. Subas's model scored 0.4402, a difference of about 0.041. I chose the local classifier because it is small, runs quickly on a CPU, and does not require an API key or a remote language-model service for inference. I accepted the performance tradeoff for a simpler educational application.

The comparison and measurements are documented in MODEL_SELECTION.md. This decision used the competition test results retrospectively. It is not a new unbiased estimate of generalization.

## Architecture and training

| Component | Exact configuration |
|---|---|
| Text representation | scikit-learn TfidfVectorizer |
| N-grams | Word unigrams and bigrams |
| Vocabulary limit | 2,000 features |
| Stop words | scikit-learn English stop-word list |
| Other vectorizer settings | Library defaults |
| Classifier | scikit-learn LogisticRegression |
| Class weighting | balanced |
| Maximum iterations | 1,000 |
| Random seed | 42 |
| Regularization | Default L2, C=1.0 |
| Solver | Default lbfgs |

The original approach used 154 training examples and 51 validation examples. I reproduced validation macro F1 of 0.3186 and accuracy of 0.5490. The selected pipeline was then refitted on all 205 training and validation examples, including fitting the vocabulary again. No test text or test labels were used to fit the vectorizer or classifier.

Text labels are explicitly mapped to integers: 0 Buy, 1 Sell/Short, 2 Hold, 3 No Clear. Missing text is replaced with an empty string during reproduction. The application should reject empty user input rather than silently classifying it.

I reproduced the fixed notebook configuration. I did not search additional settings against the test results. Removing stop-word filtering, changing n-grams, or adding a confidence threshold would be new variants that require separate development evaluation.

## Dataset

The model uses the Retail Trader Intent dataset described in DATASET_CARD.md. It contains 257 retained reference-labeled posts, with 205 available for final fitting and 52 for competition testing. Data is imbalanced and reference-label support varies across items. The model did not train on all 257 examples.

## Full-test evaluation

| Metric | Value |
|---|---:|
| Macro F1 | 0.4402 |
| Accuracy | 0.5769 |
| Test examples | 52 |
| Predictions matching original submitted run | 52 of 52 |

| Class | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| Buy / Increase | 0.300 | 0.231 | 0.261 | 13 |
| Sell / Decrease / Short | 0.333 | 0.250 | 0.286 | 4 |
| Hold | 1.000 | 0.333 | 0.500 | 3 |
| No Clear Trade Intent | 0.658 | 0.781 | 0.714 | 32 |

Hold precision of 1.000 is based on very few predictions and does not establish reliable Hold detection. Low recall means the model misses many expressed actions. These figures describe the small competition sample, not expected production accuracy.

## Runtime measurements

The compressed pipeline is 58,297 bytes, about 58.3 KB or 56.9 KiB. This is the artifact size, not total application memory. Python and scikit-learn consume additional memory.

On the current x86_64 CPU environment, 520 sequential single-post predict_proba calls after 30 warmups had a median of approximately 0.274 ms and a 95th percentile of 0.372 ms. The measurement includes text transformation and probabilities, but excludes model loading, server overhead, network delay and cold starts. The CPU model was not recorded beyond x86_64. These are local measurements; deployment measurements are pending.

## Intended use

The model is intended for an educational demonstration of classifying expressed trading intentions in short English finance discussions. It can help users explore how a small supervised text model behaves on slang, opinions, and explicit actions.

It is not intended for financial advice, automated trading, suitability assessments, market forecasting, surveillance of individual users, or decisions with financial consequences. It does not establish that a writer actually completed a trade.

## Confidence interpretation

The pipeline provides predict_proba values. The app can display the largest value as a model score with the predicted label. These probabilities have not been calibrated. A score of 0.80 does not mean an 80% demonstrated chance of correctness. It is the classifier's internal distribution across the four learned classes and may be overconfident on unfamiliar or ambiguous text. No low-confidence rejection threshold has been validated.

## Known limitations

- The training set is small and imbalanced, especially for Hold and Sell.
- Many reference labels have one annotator; some common errors point to label ambiguity.
- Word features do not fully reason about who is trading, negation, sarcasm, or conditional statements.
- English stop-word removal is part of the reproduced pipeline and can remove meaningful negations. For example, differences between buying and not buying may be harder to represent.
- Unseen slang, indirect purchase descriptions, options notation and misspellings may not match learned features.
- Multiple assets with different actions can be difficult to assign one label.
- The model may favor No Clear Trade Intent and miss genuine actions.
- Non-English text, long documents and text unlike the Reddit training sample are outside the tested setting.
- No fairness evaluation, robustness study, calibrated uncertainty evaluation or deployed-system latency test has been completed.

Examples from the common-error analysis and reference-label concerns appear in MODEL_SELECTION.md. Original test references remain unchanged so historical scores stay reproducible.

## Reproduction and environment

The saved file is trader_intent_pipeline.joblib. It includes the vectorizer and classifier together. Only load this trusted project artifact; Python joblib/pickle files can execute code when loaded.

Reproduction environment:

- Python 3.12.16
- scikit-learn 1.8.0
- numpy 2.3.5
- scipy 1.17.0
- pandas 2.2.3
- joblib 1.5.3

The bundled reproduction script expects the project CSV files in the documented upload directory. The application bundles the model artifact and loads it with a path relative to predictor.py. The repository README provides run commands and an optional Windows launcher. No public deployment is claimed yet.

## Attribution and licensing

Original model approach and notebook: Subas Subedi, competition run 58861740. I reproduced the pipeline, evaluated it, measured local runtime, and am responsible for integrating it into the application.

Original notebook link: https://colab.research.google.com/drive/1hX-pHQbIGzA6soU0-cDZn3vQm9kPaJAd?usp=sharing

Dataset source: Emil Partow, Reddit Finance Posts S&P 500, declared CC BY 4.0. scikit-learn supplies the model implementation.

No explicit redistribution license for Subas's notebook was supplied. I have not assumed that a shared notebook grants an open-source license. Confirm the license or permission before publishing copied code, and state the final code and model licenses in the release. The assignment allows using classmates' approaches with credit; that course permission should not be presented as a general public license.
