# Retail Transaction Analysis Project

A comprehensive Python-based analysis of retail transaction data to uncover customer behavior, seasonal trends, and promotional impact for strategic decision-making.

## Project Overview

This project analyzes retail transaction data to help a nationwide retail chain understand:
- Customer behavior patterns
- Seasonal trends and preferences  
- Promotional effectiveness
- Revenue optimization opportunities

## Files Structure

```
├── retail_analysis.py          # Main analysis script
├── run_analysis.py            # Simple launcher script
├── requirements.txt            # Python dependencies
├── README.md                  # This file
└── Retail_Transactions_Dataset.csv  # Your dataset (place here)
```

## Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Prepare Your Dataset**
   - Place your `Retail_Transactions_Dataset.csv` file in this directory
   - Ensure it contains the required columns (see Dataset Format section)

3. **Run the Analysis**
   ```bash
   python run_analysis.py
   ```
   
   Or run directly:
   ```bash
   python retail_analysis.py
   ```

## Analysis Tasks

### Task 1: Data Preparation
- Loads and cleans the CSV dataset
- Converts date formats and extracts time features
- Handles missing values and data validation

### Task 2: Basic Exploration  
- Total transactions and unique customers
- Top 5 most common products
- Cities with highest transaction volumes

### Task 3: Customer Behavior Analysis
- Average spending by customer category
- Payment method preferences by segment
- Items per transaction by store type

### Task 4: Promotion & Discount Impact
- Cost comparison with/without discounts
- Effectiveness of different promotion types
- ROI analysis of promotional campaigns

### Task 5: Seasonality Trends
- Revenue patterns across seasons
- Seasonal preferences for store types
- Monthly spending trend analysis

### Task 6: Visualization Dashboard
- Transaction distribution by city (bar chart)
- Payment method breakdown (pie chart)  
- Monthly revenue trends (line chart)
- Season vs customer category heatmap

## Output Files

The analysis generates:
- `retail_dashboard.png` - Comprehensive visualization dashboard
- `seasonal_spending.png` - Seasonal spending trends chart
- Console output with detailed insights and recommendations

## Key Features

- **Comprehensive Analysis**: Covers all major business questions
- **Professional Visualizations**: Publication-ready charts and graphs
- **Actionable Insights**: Strategic recommendations for business growth
- **Modular Design**: Easy to extend and customize
- **Error Handling**: Robust data validation and error management

## Sample Insights Generated

- Customer segmentation and spending patterns
- Most effective promotional strategies
- Peak revenue seasons and trends
- Geographic performance analysis
- Payment preference insights

## Requirements

- Python 3.7+
- pandas, numpy, matplotlib, seaborn
- CSV dataset with required columns (see dataset description)

## Dataset Format Expected

Your `Retail_Transactions_Dataset.csv` must contain these columns:

| Column Name | Description |
|-------------|-------------|
| Transaction_ID | Unique identifier for each transaction |
| Date | Timestamp of the transaction |
| Customer_Name | Name of the customer |
| Product | List of items bought in the transaction |
| Total_Items | Number of different items purchased |
| Total_Cost | Total cost paid by the customer |
| Payment_Method | Mode of payment used |
| City | City in which the transaction took place |
| Store_Type | Type of store (e.g., Supermarket, Warehouse Club) |
| Discount_Applied | Whether a discount was used (True/False) |
| Customer_Category | Segment the customer belongs to |
| Season | Season in which the transaction happened |
| Promotion | Type of promotion applied, if any |

## Usage Tips

1. Ensure your CSV file is named exactly `Retail_Transactions_Dataset.csv`
2. Place the CSV file in the same directory as the Python scripts
3. Check console output for detailed insights
4. Review generated visualizations for trends
5. Use insights for strategic decision-making

## Troubleshooting

- **File not found**: Ensure CSV is named correctly and in the same directory
- **Import errors**: Install requirements with `pip install -r requirements.txt`
- **Data format issues**: Check column names match expected format exactly
- **Visualization issues**: Ensure matplotlib backend is properly configured

---

*This analysis provides actionable insights for retail strategy optimization and data-driven decision making.*