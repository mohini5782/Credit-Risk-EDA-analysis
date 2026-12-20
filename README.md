# Credit risk analysis | Loan repayment difficulty

**Mohini Patil** · Python · pandas · Matplotlib

How does reported payment difficulty vary with prior credit applications? Across **307,511 current applications**, 24,825 carried the payment difficulty flag (8.07%). The analysis links these applications to **1,670,214 previous application records**.

[View the notebook](credit_eda.ipynb) · [Explore aggregate results](results/) · [Review the join logic](analyze.py)

## Prior application history

![Payment difficulty by previous application outcome](charts/history.png)

| Previous applications | Applicants | Flagged | Rate |
|---|---:|---:|---:|
| At least one refusal | 100,294 | 10,352 | 10.32% |
| Matched history without refusal | 190,763 | 13,493 | 7.07% |
| No matching history | 16,454 | 980 | 5.96% |

The difference between the two matched groups was **3.25 percentage points**. More applications create more opportunities for a refusal. Comparing applicants with similar numbers of previous applications would help assess that explanation.

## Contract type

![Cash and revolving loan rates](charts/NAME_CONTRACT_TYPE.png)

Cash loans had an 8.35% flag rate versus 5.48% for revolving loans. Comparing rates accounts for the substantial difference in group sizes.

## Data quality and interpretation

The script checks unique identifiers, validates the binary outcome and aggregates prior records by applicant before a one-to-one left join. This keeps each current application in the denominator exactly once. Twelve missing annuities do not affect these comparisons. A missing history match remains a separate category.

TARGET = 1 indicates payment difficulty in this case study. It does not establish a final loan loss. The comparisons are descriptive and cannot establish causation or determine individual credit eligibility.

## Reproduce the results

With Python 3.12, run the following from the repository root. The aggregate charts work without the private source archive.

```bash
python -m pip install -r requirements.txt
python plot.py
```

For the full analysis, follow the [local data instructions](data/README.md), then run `python analyze.py` followed by `python plot.py`. The notebook uses the same scripts. This portfolio edition focuses on repayment outcomes and omits raw case-study records and lecture materials.

<img width="1200" height="405" alt="history" src="https://github.com/user-attachments/assets/cbbbe56c-66f7-480d-b280-e078d063ff22" />

<img width="1200" height="405" alt="NAME_CONTRACT_TYPE" src="https://github.com/user-attachments/assets/5f6a78e2-7ee0-49d3-8587-f41d4e6d58a3" />

