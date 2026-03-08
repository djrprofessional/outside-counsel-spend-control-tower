from pathlib import Path
import pandas as pd

data_dir = Path('data')
data_dir.mkdir(exist_ok=True)

matters = pd.DataFrame([
    {'matter_id':'M-1001','matter_name':'Commercial Contract Dispute','firm':'Firm Alpha','phase':'Early Case Assessment','budget_usd':45000,'actual_usd':28000,'status':'Open','strategic_value':'High'},
    {'matter_id':'M-1002','matter_name':'Regulatory Inquiry','firm':'Firm Beta','phase':'Investigation','budget_usd':60000,'actual_usd':73000,'status':'Open','strategic_value':'High'},
    {'matter_id':'M-1003','matter_name':'Employment Matter','firm':'Firm Alpha','phase':'Discovery','budget_usd':90000,'actual_usd':52000,'status':'Open','strategic_value':'Medium'},
    {'matter_id':'M-1004','matter_name':'IP Portfolio Review','firm':'Firm Gamma','phase':'Advisory','budget_usd':35000,'actual_usd':19000,'status':'Open','strategic_value':'Medium'},
    {'matter_id':'M-1005','matter_name':'Class Action Response','firm':'Firm Delta','phase':'Pleadings','budget_usd':120000,'actual_usd':141000,'status':'Open','strategic_value':'Critical'}
])

invoices = pd.DataFrame([
    {'invoice_id':'INV-9001','matter_id':'M-1001','firm':'Firm Alpha','timekeeper_role':'Partner','hours':12,'rate':925,'amount_usd':11100,'phase':'Early Case Assessment'},
    {'invoice_id':'INV-9002','matter_id':'M-1002','firm':'Firm Beta','timekeeper_role':'Partner','hours':18,'rate':975,'amount_usd':17550,'phase':'Investigation'},
    {'invoice_id':'INV-9003','matter_id':'M-1002','firm':'Firm Beta','timekeeper_role':'Associate','hours':31,'rate':590,'amount_usd':18290,'phase':'Investigation'},
    {'invoice_id':'INV-9004','matter_id':'M-1003','firm':'Firm Alpha','timekeeper_role':'Contract Attorney','hours':44,'rate':245,'amount_usd':10780,'phase':'Discovery'},
    {'invoice_id':'INV-9005','matter_id':'M-1005','firm':'Firm Delta','timekeeper_role':'Partner','hours':30,'rate':1100,'amount_usd':33000,'phase':'Pleadings'},
    {'invoice_id':'INV-9006','matter_id':'M-1005','firm':'Firm Delta','timekeeper_role':'Associate','hours':55,'rate':650,'amount_usd':35750,'phase':'Pleadings'}
])

matters.to_csv(data_dir / 'matters.csv', index=False)
invoices.to_csv(data_dir / 'invoices.csv', index=False)
print('Demo data written to data/*.csv')
