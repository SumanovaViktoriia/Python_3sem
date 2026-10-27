import pandas as pd

filename = 'transactions.csv' 

df = pd.read_csv(filename)

successful_payments = df[df['STATUS'] == 'OK']

top_3_payments = successful_payments.nlargest(3, 'SUM')
print("3 самых крупных реальных платежа:")
print(top_3_payments[['CONTRACTOR', 'SUM']].to_string(index=False))

umbrella_mask = successful_payments['CONTRACTOR'].str.contains('Umbrella', case=False, na=False)

umbrella_payments = successful_payments[umbrella_mask]
total_umbrella_sum = umbrella_payments['SUM'].sum()

print("\n Общая сумма платежей в Umbrella, Inc:")
print(total_umbrella_sum)
