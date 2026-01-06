import pandas as pd

class SalesProcessor:
    def __init__(self, file_path):
        self.df = pd.read_csv(file_path)
        self._preprocess()

    def _preprocess(self):
        """Standardizes types and dates."""
        self.df['Date'] = pd.to_datetime(self.df['Date'])
        
    def get_regional_performance(self):
        """Calculates total sales per region."""
        return self.df.groupby('Region')['Total_Sales'].sum().sort_values(ascending=False)

    def get_product_trends(self):
        """Calculates total quantity sold per product."""
        return self.df.groupby('Product')['Quantity'].sum().sort_values(ascending=False)

    def get_monthly_revenue(self):
        """Groups sales by month for trend analysis."""
        return self.df.resample('M', on='Date')['Total_Sales'].sum()