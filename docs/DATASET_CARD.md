---
language:
- en
license: cc-by-4.0
task_categories:
- text-classification
pretty_name: Retail Trader Intent Classification
size_categories:
- n<1K
---

# Dataset Card: Retail Trader Intent Classification

## What this dataset is for

I created this dataset to study the trading intentions expressed in short finance-related Reddit posts. The task is to identify Buy / Increase, Sell / Decrease / Short, Hold, or No Clear Trade Intent. The main challenge is understanding the writer's action in context, including informal language such as “loading up,” “cashing out,” and “HODL.” A positive or negative opinion alone does not establish an action.

This is a small educational dataset for text-classification research. Its labels describe expressed intentions, not the quality of an investment or whether a trade will succeed. It should not be used to give investment advice, profile individual users, or infer actual trades that are not stated in the text.

## Source and collection

I used Emil Partow's Reddit Finance Posts S&P 500 dataset on Hugging Face:

https://huggingface.co/datasets/emilpartow/reddit_finance_posts_sp500

The source dataset describes 431,923 posts collected using the Reddit API and PRAW with S&P 500 company keywords. I downloaded the source on October 5, 2026; I did not collect these posts directly from Reddit. I initially selected an 800-post candidate pool from the source. Those candidates cover 15 finance-related subreddits and publication dates from May 2010 to July 2025. These dates describe the candidate pool, not necessarily every final split's date range.

One instance represents a post's title and available body combined into one text field. The original company field was based on keyword matching and contained inaccurate matches, so I did not use it as a model input or show it to annotators.

## Preparation and selection

I combined available titles and bodies, removed URLs and unnecessary formatting, normalized spacing, and screened empty, deleted, removed, and duplicate items. The preparation aimed to remove visible usernames and contact details, but I cannot guarantee that every identifying detail in the source text has been removed. Financial language, spelling, slang, and emojis were generally preserved.

The original candidate pool used random sampling with a fixed seed. After the pilot, I screened obvious missing-context items, automatic ticker tables, and extremely short posts. An automatic screen flagged 36 candidates. From the remaining candidates, I prepared 300 posts for annotation. The shared set intentionally included possible actions, difficult No Clear cases, and available Hold candidates; the distributed set included action-language candidates and random general posts. Candidate retrieval did not automatically assign labels.

This is therefore an enriched convenience sample, not a representative estimate of all Reddit trading intentions. Screening was imperfect: some retained posts still mention missing screenshots or contain ambiguous statements.

## Labels

| Code | Label | Meaning |
|---|---|---|
| 0 | Buy / Increase | A clear action or recommendation to buy, add to a position, or go long |
| 1 | Sell / Decrease / Short | A clear action or recommendation to sell, reduce, exit, or short |
| 2 | Hold | A clear decision or recommendation to keep an existing investment |
| 3 | No Clear Trade Intent | No single clear action, including news, opinions, or questions without a decision |

The guidelines focus on the writer's own action or recommendation. Reporting someone else's trade does not establish the writer's intent. Recent completed actions can count; old trades without present intent do not. Conflicting actions without a final choice receive No Clear Trade Intent. Basic options and slang have decision rules, but complicated strategies can remain ambiguous.

## Annotation process

I used Potato to show one item at a time with four single-choice labels. Annotators received label definitions, decision rules, explained examples, a slang glossary, and contact information.

The first internal pilot contained 50 posts. It revealed missing context and confusion between sentiment and action. Recorded activity lasted about 23.6 minutes, or approximately 28 seconds per post; this span may include pauses. I revised the guidelines after the pilot. Pilot labels were not treated as the final shared-set reference labels.

The final setup contained 50 shared posts and five non-overlapping groups of 50 additional posts. Six external annotators participated. Two received assignment 1, so its unique items received two annotations. I independently annotated the shared 50, giving those posts seven labels each. Five external annotators saved 100 labels each; one saved 79, including all 50 shared items. Overall there were 579 external annotations and 50 internal annotations. Twenty-one planned unique items remained unlabeled.

## Agreement

Agreement was calculated on the original responses before constructing reference labels.

| Shared-set analysis | Fleiss' kappa | Mean pairwise agreement |
|---|---:|---:|
| Six external annotators, 50 posts | 0.286 | 51.6% |
| Six external annotators plus me, 50 posts | 0.305 | 54.0% |

Six shared posts were unanimous across all seven annotators. Agreement is limited, so the final labels should be treated as imperfect reference labels. Mean pairwise agreement averages agreement across annotator pairs; it is not the percentage of posts that were unanimous.

## Reference-label rules

I preserved the original responses and created separate final-label records. I did not manually adjudicate unresolved disagreements for this release.

| Portion | Rule | Retained posts |
|---|---|---:|
| Shared 50 | At least 4 of 7 matching votes | 43 |
| Assignment 1 unique 50 | Both external annotators agree | 35 |
| Other unique items with a saved response | Keep the single available annotation | 179 |
| Total | | 257 |

I excluded 7 shared items without a strict majority, 15 two-person disagreements, and 21 unlabeled items. That is 43 exclusions from the 300 planned posts. Singly annotated labels have weaker evidence than majority-supported labels. Excluding disagreement cases may also favor easier examples.

## Splits and label distribution

I used stratified splits with random seed 42. Training contains 154 posts, validation 51, and test 52. IDs do not overlap across splits. The original competition test set had 26 Public and 26 Private rows, stratified with seed 42; test row order was shuffled with seed 43.

| Label | Train | Validation | Test | Total | Total share |
|---|---:|---:|---:|---:|---:|
| Buy / Increase | 38 | 12 | 13 | 63 | 24.5% |
| Sell / Decrease / Short | 14 | 5 | 4 | 23 | 8.9% |
| Hold | 9 | 3 | 3 | 15 | 5.8% |
| No Clear Trade Intent | 93 | 31 | 32 | 156 | 60.7% |
| Total | 154 | 51 | 52 | 257 | 100% |

The dataset is imbalanced. Macro F1 is the main evaluation metric because each class receives equal weight. Test Hold performance depends on only three examples, and the original private leaderboard contained just one Hold example. This makes scores unstable.

The combined 257 retained texts contain 5–99 whitespace-separated words, based on the supplied split files. These length limits do not guarantee that an item is self-contained.

## File format

| File | Contents |
|---|---|
| train.csv | id, text, label; 154 labeled examples |
| validation.csv | id, text, label; 51 labeled examples |
| test.csv | id, text; original competition inputs, 52 examples |
| test_labeled.csv | id, text, numeric label; prepared for post-competition release |
| label_mapping.json | Mapping between numeric codes and label names |
| full_test_leaderboard.csv | Scores for the 17 available participant runs |

The supplied training and validation files use text labels, while the competition answer key uses numeric labels. The model loader explicitly maps these to the same four integer codes. Use the mapping above rather than inferring alphabetical order.

Only release test labels after the competition is closed. The original test set has now been used for retrospective approach selection and error analysis; it is not an untouched estimate for any new model development.

## Competition results

I scored the available participant prediction files against all 52 reference labels. Recomputed public and private scores match the All Scores export. The table retains individual submissions, including repeated predictions and initial encoding mistakes. Three Turrell submissions are identical. One scored run, 58357421, is not available, so this is a 17-of-18 run table rather than a complete competition archive.

| Participant | Submission ID | Approach | Full-test macro F1 |
|---|---|---|---:|
| Reshu Jain(Team Phoenix) | 58680751 | GPT-OSS-120B via Groq, zero-shot reasoning prompt | 0.4810 |
| Subas Subedi (ImageArtifactC.. | 58861740 | Word TF-IDF + balanced Logistic Regression | 0.4402 |
| Turrell Taylor | 58544875 | Transformer / residual MLP (exact inference pipeline unverified) | 0.3898 |
| Ian Slackta (Blue Cart Check) | 58621113 | Character TF-IDF + balanced Logistic Regression | 0.3857 |
| Reshu Jain(Team Phoenix) | 58680763 | Word TF-IDF + balanced Logistic Regression | 0.3810 |
| Turrell Taylor | 58544243 | Enhanced residual neural network | 0.3749 |
| Ian Slackta (Blue Cart Check) | 58622158 | MPNet embeddings + MLP | 0.3620 |
| Solo1: Chaima Zaghouani | 58358043 | FinBERT embeddings + Logistic Regression | 0.3521 |
| Reshu Jain(Team Phoenix) | 58680738 | MiniLM embeddings + Logistic Regression | 0.3424 |
| Subas Subedi (ImageArtifactC.. | 58861764 | Sentence embeddings + MLP | 0.3208 |
| Reshu Jain(Team Phoenix) | 58680721 | MiniLM embeddings + MLP | 0.3094 |
| Turrell Taylor | 58544124 | Baseline MLP resubmission | 0.3067 |
| Turrell Taylor | 58541528 | Baseline MLP | 0.3067 |
| Turrell Taylor | 58543368 | Baseline MLP | 0.3067 |
| Solo1: Chaima Zaghouani | 58357971 | FinBERT + Logistic Regression, initial label mapping | 0.1714 |
| Luke Stemmerich (Premature) | 58866268 | Unverified approach | 0.1010 |
| Luke Stemmerich (Premature) | 58866156 | Unverified approach | 0.0394 |

The best available participant run is Reshu Jain's GPT-OSS-120B approach at 0.4810 macro F1. Subas Subedi's TF-IDF + Logistic Regression scores 0.4402. I selected Subas's approach for the application after considering local deployment; the selection explanation is in MODEL_SELECTION.md.

### Host baselines

| Approach | Evaluation items | Macro F1 | Status |
|---|---:|---:|---|
| Random dummy, training-class proportions | 52 | 0.1826 | Recorded Phase 2a full-test score |
| Host TF-IDF + balanced Logistic Regression | 52 | 0.2526 | Reproduced during Phase 3 |
| Gemini 3 zero-shot, model name as reported | 50 | 0.5572 | Recorded Phase 2a score, not a full-52 result |

The Gemini experiment used unchanged instructions without labeled examples, sent in five sequential batches in one chat. Its predictions omitted two test IDs. Do not directly rank its 50-item score against the 52-item results. Recover its original prediction file or complete the two missing items before claiming a full-test comparison.

## Data quality, bias, and limitations

- Labels are noisy, and 179 retained examples have only one annotation.
- Some frequent model errors may reflect reference-label problems rather than model failures. RTI_0265 has a Sell reference despite saying “I'm strongly increasing my position.” The original score is preserved, not silently corrected.
- Keyword-based source collection and later candidate selection introduce sampling bias.
- Reddit finance communities, company mentions, time periods, and writing styles are unevenly represented. This dataset is not representative of all investors or languages.
- Old posts may discuss companies, events, or terminology that differ from present-day discussions.
- Missing images, sarcasm, trading shorthand, options, and multiple actions can be difficult to interpret.
- Text may contain profanity, offensive language, or potentially identifying information. Review it before public redistribution.
- Small test size means small changes in predictions can substantially change macro F1. No confidence interval was estimated.

## Access, license, and attribution

The source dataset declares CC BY 4.0. I retain that attribution for the derived dataset. Original Reddit authors remain the authors of their posts; this project does not claim authorship of the text. The dataset card describes the source's declared license, not a separate legal review of all underlying posts.

Original dataset: Emil Partow, Reddit Finance Posts S&P 500, Hugging Face.

Source: https://huggingface.co/datasets/emilpartow/reddit_finance_posts_sp500

License: https://creativecommons.org/licenses/by/4.0/

Project changes include text preparation, sampling, human annotation, reference-label construction, splits, and benchmarking. The original source is a separate dataset and may change over time; the supplied CSV snapshots and item IDs identify this project release. The original 800-item sampling and manual selection cannot be reconstructed exactly from the final 257 split files alone.
