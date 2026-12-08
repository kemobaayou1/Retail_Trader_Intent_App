# Retail Trader Intent — Data

This folder contains the data I prepared for my Retail Trader Intent Classification project. The task is to identify whether a short English finance post expresses **Buy / Increase**, **Sell / Decrease / Short**, **Hold**, or **No Clear Trade Intent**. The focus is on the action expressed by the writer, including informal trading language, rather than whether the writer sounds positive or negative about an investment.

There are two parts: the original annotation setup and the final competition splits. They show different stages of the same project and should not be combined as additional independent training examples.

## Folder overview

| Folder | Purpose |
|---|---|
| [annotation_setup/](annotation_setup/) | The 300 posts prepared for annotation, the shared set, assignment files, and assignment manifest |
| [Final_data/](Final_data/) | The training, validation, and test files used for the competition, plus its sample submission |

For more detail about collection, annotation rules, agreement, and limitations, see the [dataset card](../docs/DATASET_CARD.md). The [model card](../docs/MODEL_CARD.md) explains how the selected model uses the data. The [main user guide](../README.md) explains the application.

## 1. Original annotation setup

The files in `annotation_setup/` record what was distributed for annotation. They are **input and assignment files, not completed annotation exports**. In particular, the `label` columns in the master and shared files are empty.

| File | Rows | What it contains |
|---|---:|---|
| [annotation_master_300.csv](annotation_setup/annotation_master_300.csv) | 300 | All distinct posts selected for the main annotation stage: 50 shared and 250 distributed posts |
| [shared_agreement_50.csv](annotation_setup/shared_agreement_50.csv) | 50 | The common posts used to measure agreement among annotators |
| [annotator_1.csv](annotation_setup/annotator_1.csv) | 100 | Shared 50 plus assignment 1's unique 50 |
| [annotator_2.csv](annotation_setup/annotator_2.csv) | 100 | Shared 50 plus assignment 2's unique 50 |
| [annotator_3.csv](annotation_setup/annotator_3.csv) | 100 | Shared 50 plus assignment 3's unique 50 |
| [annotator_4.csv](annotation_setup/annotator_4.csv) | 100 | Shared 50 plus assignment 4's unique 50 |
| [annotator_5.csv](annotation_setup/annotator_5.csv) | 100 | Shared 50 plus assignment 5's unique 50 |
| [assignment_manifest.csv](annotation_setup/assignment_manifest.csv) | 500 | Assignment-slot, post ID, and shared/unique membership for all five assignment files |

The five assignment files contain 500 rows altogether, but only **300 distinct posts**. The shared 50 appear in every assignment. The 500 manifest rows describe planned assignments; they are not 500 completed labels or 500 unique posts.

### Column meanings

| Column | Meaning |
|---|---|
| `item_id` | Stable identifier for a post in the annotation setup |
| `text` | Prepared post text |
| `display_text` | Text prepared for display in the annotation interface |
| `subreddit` | Source community |
| `created_datetime` | Source post's recorded publication date/time |
| `word_count` | Recorded length of the prepared text |
| `annotation_group` | Whether the post belonged to the shared or distributed pool |
| `assignment_section` | Whether a row was shared or unique within an assignment |
| `annotator` | Assignment-slot identifier in the manifest, such as `annotator_1` |
| `label` | Empty annotation field in these setup files; not a final reference label |

Not every file contains every column. File names identify assignment groups rather than a guaranteed one-to-one mapping to people: six external annotators participated, and two completed assignment 1.

## 2. How the final dataset was created

The source was Emil Partow's [Reddit Finance Posts S&P 500 dataset](https://huggingface.co/datasets/emilpartow/reddit_finance_posts_sp500). I prepared an initial 800-post candidate pool and selected 300 posts for the main annotation stage after reviewing the pilot. The 800-post pool is not included in this folder.

Annotators used Potato with four single-choice labels, written decision rules, explained examples, and a trading-language glossary. Six external annotators participated, and I also annotated the shared 50. This gave the shared posts seven labels each. Assignment 1's unique posts received two external annotations; other completed unique posts had one available label. One external annotator completed only part of the unique section.

I used these rules to construct the final reference labels:

| Portion | Rule | Retained posts |
|---|---|---:|
| Shared 50 | At least 4 of 7 matching votes | 43 |
| Assignment 1 unique 50 | Both external annotators agreed | 35 |
| Other completed unique posts | Keep the single available annotation | 179 |
| **Total** | | **257** |

I excluded 7 shared posts without a strict majority, 15 two-person disagreements, and 21 posts without a saved annotation. That explains why the original setup has 300 posts but the final splits contain 257.

The completed vote exports are not included in the current `annotation_setup/` folder. These assignment files alone cannot reproduce the agreement calculation or final-label decisions. Shared-set Fleiss' kappa was approximately 0.286 for the six external annotators and 0.305 when my annotations were included. Full details and the limits of these reference labels are documented in the dataset card.

## 3. Final competition files

| File | Rows | Columns | Intended use |
|---|---:|---|---|
| [train.csv](Final_data/train.csv) | 154 | `id`, `text`, `label` | Fit a model and its text representation |
| [validation.csv](Final_data/validation.csv) | 51 | `id`, `text`, `label` | Compare model settings before final fitting |
| [test.csv](Final_data/test.csv) | 52 | `id`, `text` | Original competition test inputs; answers are absent |
| [sample_submission.csv](Final_data/sample_submission.csv) | 52 | `id`, `label` | Example submission structure; labels are placeholders |

**Important:** every row in the uploaded sample submission says `No Clear Trade Intent`. These values demonstrate the submission format. They are not the correct test labels and must not be used as ground truth.

The currently uploaded folder does not include `solution.csv` or `test_labeled.csv`. It therefore contains the original competition release, not all three fully labeled splits. Post-competition test evaluation requires the original solution key. A labeled test release should be created by joining the test inputs to that key on `id`, preserving the original references.

### Splits and class distribution

I used stratified splitting with random seed 42. The uploaded training, validation, and test files have no overlapping IDs.

| Class | Training | Validation | Test reference distribution* | Total |
|---|---:|---:|---:|---:|
| Buy / Increase | 38 | 12 | 13 | 63 |
| Sell / Decrease / Short | 14 | 5 | 4 | 23 |
| Hold | 9 | 3 | 3 | 15 |
| No Clear Trade Intent | 93 | 31 | 32 | 156 |
| **Total** | **154** | **51** | **52** | **257** |

*Test class counts come from the project's reference-label analysis documented in the dataset card. They cannot be recovered from the unlabeled `test.csv` or placeholder sample submission alone.*

No Clear Trade Intent represents about 60.7% of the retained dataset. I used **macro F1** as the main metric so that each class receives equal weight instead of letting the largest class dominate the comparison. Sell and Hold have very small test samples, making their scores sensitive to individual predictions.

### Label names and numeric mapping

The uploaded training and validation files store full label names. The model uses the following explicit numeric mapping:

| Code | Label | Meaning |
|---|---|---|
| 0 | Buy / Increase | A clear action or recommendation to buy, add, or go long |
| 1 | Sell / Decrease / Short | A clear action or recommendation to sell, reduce, exit, or short |
| 2 | Hold | A clear decision or recommendation to keep an existing investment |
| 3 | No Clear Trade Intent | No single clear action, including opinions, news, or undecided questions |

Use this mapping when converting labels; do not infer codes from alphabetical order. No separate `label_mapping.json` is currently uploaded.

## 4. Which files should I use?

- **For model development:** fit on `Final_data/train.csv` and evaluate candidate settings on `Final_data/validation.csv`.
- **For the original competition inputs:** use `Final_data/test.csv`. It does not contain answers.
- **For submission formatting:** inspect `Final_data/sample_submission.csv`; its labels are placeholders.
- **To understand the annotation design:** inspect `annotation_setup/` and the dataset card. Do not treat blank labels as a fifth class or as No Clear Trade Intent.
- **To understand the deployed model:** read the model card. After the configuration was selected, the saved application pipeline was refitted on the combined 205 training and validation posts. It was not trained on all 257 posts.

Keep the original split membership and IDs when reproducing historical results. The test set has already been used for competition scoring and retrospective analysis, so it is not an untouched benchmark for future model changes.

## 5. Limitations and responsible use

The dataset is small, imbalanced, and selected from finance-related Reddit communities. It is not representative of all investors or all trading language. Many final labels have only one annotation, and some references are ambiguous or questionable. Missing screenshots, sarcasm, options shorthand, multiple actions, and unfamiliar slang can make a post difficult to interpret.

The task describes an expressed intention. It does not verify that a trade happened, predict market movements, or judge whether an investment is suitable. The text may contain profanity, offensive content, or identifying details from the original posts. Use it with care and avoid using the model to profile individuals or make financial decisions.

## 6. Source, attribution, and license

Original source: **Emil Partow, Reddit Finance Posts S&P 500**, hosted on Hugging Face. Original Reddit authors remain the authors of their posts.

The source dataset declares [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Attribution and source-license information for this derived dataset are recorded in the [dataset card](../docs/DATASET_CARD.md). This does not assign that license to unrelated application code or third-party model materials.

My work includes selecting and preparing posts, designing the annotation setup, organizing annotation, constructing reference labels, creating the splits, and evaluating models. The source dataset is separate and may change; the CSV files here are the project snapshots.
