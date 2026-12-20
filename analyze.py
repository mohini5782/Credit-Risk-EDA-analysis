"""Run from the project root. Only aggregated results leave this script."""
from pathlib import Path
from zipfile import ZipFile
import sys
import pandas as pd

# Load only the columns needed for analysis.
source = Path(sys.argv[1]) if len(sys.argv)>1 else Path('data/Credit_Loan_EDA_Dataset.zip')
with ZipFile(source) as archive:
    def read(name, columns):
        member, = [n for n in archive.namelist() if Path(n).name == name]
        with archive.open(member) as stream:
            return pd.read_csv(stream, usecols=columns)
    current = read('application_data.csv', ['SK_ID_CURR','TARGET','NAME_CONTRACT_TYPE','AMT_CREDIT','AMT_ANNUITY'])
    prior = read('previous_application.csv', ['SK_ID_CURR','SK_ID_PREV','NAME_CONTRACT_STATUS'])

# Validate the keys before combining the tables.
assert current.SK_ID_CURR.is_unique and current.SK_ID_CURR.notna().all()
assert prior.SK_ID_PREV.is_unique and prior.SK_ID_CURR.notna().all()
assert current.TARGET.isin([0,1]).all()
print(len(current), len(prior), current.TARGET.sum(), current.TARGET.mean())
print(current.isna().sum())
history = prior.assign(refused=prior.NAME_CONTRACT_STATUS.eq('Refused')).groupby('SK_ID_CURR').agg(
    applications=('SK_ID_PREV','size'), any_refusal=('refused','max'))
df = current.join(history, on='SK_ID_CURR', validate='one_to_one')
assert len(df)==len(current)
df['history'] = df.any_refusal.map({True:'Prior refusal',False:'History without refusal'}).fillna('No matching history')
df['records'] = pd.cut(df.applications.fillna(0), [-1,0,1,3,6,float('inf')], labels=['0','1','2–3','4–6','7+'])

# Keep the denominator for every rate.
Path('results').mkdir(exist_ok=True)
for col in ['history','NAME_CONTRACT_TYPE','records']:
    summary = df.groupby(col,observed=True).TARGET.agg(applicants='size', flagged='sum')
    summary['rate_pct'] = (100*summary.flagged/summary.applicants).round(2)
    assert summary.applicants.sum()==len(df)
    print(summary)
    summary.to_csv(f'results/{col}.csv')
