import pandas as pd

def load_and_clean_data(path):
    df = pd.read_csv(path, encoding='ISO-8859-1')

    df.columns = df.columns.str.strip().str.replace(' ', '')

    print("Columns:", df.columns.tolist())

    # Now safe
    df = df.dropna(subset=['CustomerID'])

    df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]
    df = df[df['Quantity'] > 0]

    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], format='mixed', errors='coerce')
    df['TotalAmount'] = df['Quantity'] * df['UnitPrice']

    return df