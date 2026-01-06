from data_processor import SalesProcessor
from visualizer import SalesVisualizer

def main():
    # 1. Initialize
    processor = SalesProcessor('sales_data (2).csv')
    viz = SalesVisualizer()
    viz.set_style()

    # 2. Regional Analysis (Bar Chart)
    regional_data = processor.get_regional_performance()
    viz.plot_bar(
        regional_data, 
        "Total Revenue by Region", 
        "Region", 
        "Sales (USD)", 
        color='royalblue'
    )

    # 3. Product Popularity (Bar Chart)
    product_data = processor.get_product_trends()
    viz.plot_bar(
        product_data, 
        "Units Sold by Product Category", 
        "Product", 
        "Quantity", 
        color='coral'
    )

    # 4. Revenue Over Time (Line Chart)
    monthly_data = processor.get_monthly_revenue()
    viz.plot_line(
        monthly_data, 
        "Monthly Revenue Trend", 
        "Month", 
        "Total Sales"
    )

if __name__ == "__main__":
    main()