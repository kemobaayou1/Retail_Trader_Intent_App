# Model Selection and Error Analysis

## Candidates and criteria

I compared at least three approaches using macro F1 on the full 52-post test set and practical deployment requirements. I wanted a system that could run quickly on a small CPU host without requiring an external language-model service.

| Candidate | Full-test macro F1 | Saved artifact | Local median prediction time | External inference service |
|---|---:|---|---|---|
| Reshu Jain: GPT-OSS-120B via Groq | 0.4810 | Remote model; no local artifact benchmark | Not measured | Required |
| Subas Subedi: TF-IDF + Logistic Regression | 0.4402 | 58,297 bytes | 0.274 ms | Not required |
| My Phase 2a TF-IDF + Logistic Regression | 0.2526 | 180,311 bytes | 0.353 ms | Not required |

Both local timings used 520 sequential predict_proba calls after 30 warmups in the same environment. They exclude web overhead and loading. Artifact sizes are compressed joblib sizes, not RAM requirements. I did not measure Groq latency, price, quotas, availability or runtime memory and do not claim a numeric comparison for them.

I reproduced my original baseline's recorded score using its previously documented word-unigram/bigram TF-IDF settings with sublinear TF and balanced Logistic Regression. Subas's reproduction also matched all 52 predictions from the submitted file, giving stronger direct evidence that the intended pipeline was recovered.

## Why I selected Subas's approach

I selected Subas's model because it is a practical compromise. The absolute macro F1 difference from the best participant run is 0.0407, while the local model is small and needs no remote API at inference. It also outperforms my baseline substantially on the same reference labels. I can package the vectorizer and classifier together, load them once, and run the application on a CPU.

This does not mean it is the best model for financial decisions. Its macro F1 is modest, its minority-class recall is low, and the test references are noisy. It is suitable as an educational system with clear limitations. I will report actual deployed latency after the app is running.

## Common mistakes across submitted models

For the primary analysis, I used one best full-test run per participant, giving six models equal representation. This prevents a team with more submissions from dominating the error count. Selecting the best run on the test set is retrospective analysis, not an independent model-selection protocol. The accompanying error CSV also includes all-run and distinct-prediction-set counts.

Seventeen posts were missed by at least four of the six models. Two were missed by all six:

| Item | Reference label | Relevant text | Interpretation |
|---|---|---|---|
| RTI_0264 | Buy / Increase | “My position TL;DR: $AFL 40c 1/15/21” | The action is conveyed through call-option position notation rather than a direct buying sentence. |
| RTI_0239 | Buy / Increase | “Voo is dropping today becuase I lump sum. Enjoy the dip everyone!” | The purchase is indirect, informal and misspelled. |

Possible causes include financial shorthand, indirect wording and unfamiliar lexical patterns. These explanations are based on reading the text; they are not established by a controlled causal experiment.

## Reference-label concerns

Some difficult examples do not have an obviously reliable reference label:

- RTI_0265 is labeled Sell / Decrease / Short, but the writer says “I'm strongly increasing my position.” This appears inconsistent with the stated buying rule.
- RTI_0576 is labeled Hold, but mostly requests allocation advice and discusses planned contributions. It does not clearly state a decision to keep an existing investment unchanged and also references a missing photo.
- RTI_0428 is labeled Buy / Increase, but asks which European cloud companies the writer could consider investing in. The strength of the commitment is ambiguous under the question-versus-decision rule.
- RTI_0259 combines BUY and HODL in one slogan, which can create ambiguity about a single overall action.

I did not change those labels or recompute a more favorable benchmark. The original references and historical scores remain preserved. A future revised dataset should retain a change log and use a separate evaluation version.

## Connection to annotator disagreement

The project has shared-set agreement statistics, but the current Phase 3 files do not include the original item-level vote table and provenance. I therefore cannot yet claim whether these exact error items were among annotator disagreements. That comparison remains pending recovery of the original annotation-analysis files. Aggregate kappa alone cannot answer the item-level question.

## Credits

I credit Subas Subedi for the selected approach and notebook. I credit Reshu Jain and the other competition participants for their submitted approaches. My contributions include the task definition, dataset preparation, annotation setup, reference-label rules, competition hosting, comparison, and model packaging. AI assistance was used for implementation, analysis and documentation; the required final AI-use statement must follow the instructor's Lab 1 format.
