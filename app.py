from flask import Flask, render_template
from src.analytics import load_data, portfolio_summary, add_forecast, firm_rollup
from src.rules import flag_invoices

app = Flask(__name__)

@app.route('/')
def index():
    matters, invoices = load_data()
    forecasted = add_forecast(matters)
    summary = portfolio_summary(matters)
    top_matters = forecasted.sort_values('forecast_variance_usd', ascending=False).to_dict(orient='records')
    return render_template('index.html', summary=summary, top_matters=top_matters)

@app.route('/firms')
def firms():
    matters, _ = load_data()
    firms = firm_rollup(matters).to_dict(orient='records')
    return render_template('firms.html', firms=firms)

@app.route('/invoices')
def invoices():
    matters, invoices = load_data()
    flagged = flag_invoices(invoices, matters).to_dict(orient='records')
    return render_template('invoices.html', invoices=flagged)

if __name__ == '__main__':
    app.run(debug=True)
