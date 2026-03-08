import pandas as pd

def load_data():
    matters = pd.read_csv('data/matters.csv')
    invoices = pd.read_csv('data/invoices.csv')
    return matters, invoices

def portfolio_summary(matters: pd.DataFrame) -> dict:
    total_budget = matters['budget_usd'].sum()
    total_actual = matters['actual_usd'].sum()
    variance = total_actual - total_budget
    return {
        'total_budget': float(total_budget),
        'total_actual': float(total_actual),
        'variance': float(variance),
        'over_budget_count': int((matters['actual_usd'] > matters['budget_usd']).sum())
    }

def add_forecast(matters: pd.DataFrame) -> pd.DataFrame:
    m = matters.copy()
    burn_factor = (m['actual_usd'] / m['budget_usd']).clip(lower=0.25)
    m['forecast_to_complete_usd'] = (m['actual_usd'] * (1.15 + burn_factor / 5)).round(2)
    m['forecast_variance_usd'] = (m['forecast_to_complete_usd'] - m['budget_usd']).round(2)
    m['variance_pct'] = ((m['actual_usd'] - m['budget_usd']) / m['budget_usd'] * 100).round(2)
    return m

def firm_rollup(matters: pd.DataFrame) -> pd.DataFrame:
    grouped = matters.groupby('firm', as_index=False).agg(
        total_budget_usd=('budget_usd', 'sum'),
        total_actual_usd=('actual_usd', 'sum')
    )
    grouped['variance_usd'] = grouped['total_actual_usd'] - grouped['total_budget_usd']
    grouped['variance_pct'] = (grouped['variance_usd'] / grouped['total_budget_usd'] * 100).round(2)
    return grouped.sort_values('variance_usd', ascending=False)
