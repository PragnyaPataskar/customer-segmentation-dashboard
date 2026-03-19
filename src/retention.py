import pandas as pd

def cohort_analysis(df):
    # Convert to month start timestamps
    df['InvoiceMonth'] = df['InvoiceDate'].dt.to_period('M').dt.to_timestamp()
    df['CohortMonth'] = df.groupby('CustomerID')['InvoiceDate']\
                          .transform('min').dt.to_period('M').dt.to_timestamp()

    df['CohortIndex'] = (
        (df['InvoiceMonth'].dt.year - df['CohortMonth'].dt.year) * 12 +
        (df['InvoiceMonth'].dt.month - df['CohortMonth'].dt.month)
    )

    # Grouping
    cohort_data = df.groupby(['CohortMonth', 'CohortIndex'])['CustomerID']\
                    .nunique().reset_index()

    # Pivot
    cohort_pivot = cohort_data.pivot(index='CohortMonth',
                                     columns='CohortIndex',
                                     values='CustomerID')

    # Retention
    retention = cohort_pivot.divide(cohort_pivot.iloc[:, 0], axis=0)

    return retention