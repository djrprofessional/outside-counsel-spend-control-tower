import pandas as pd

PARTNER_RATE_CAP = 1000
ASSOCIATE_RATE_CAP = 700

def flag_invoices(invoices: pd.DataFrame, matters: pd.DataFrame) -> pd.DataFrame:
    merged = invoices.merge(matters[['matter_id', 'budget_usd', 'actual_usd']], on='matter_id', how='left')
    def evaluate(row):
        reasons = []
        if row['timekeeper_role'] == 'Partner' and row['rate'] > PARTNER_RATE_CAP:
            reasons.append('Partner rate exceeds cap')
        if row['timekeeper_role'] == 'Associate' and row['rate'] > ASSOCIATE_RATE_CAP:
            reasons.append('Associate rate exceeds cap')
        if row['actual_usd'] > row['budget_usd']:
            reasons.append('Matter already over budget')
        if row['amount_usd'] > 25000:
            reasons.append('High-value invoice line')
        return '; '.join(reasons) if reasons else 'OK'

    merged['review_status'] = merged.apply(evaluate, axis=1)
    return merged
