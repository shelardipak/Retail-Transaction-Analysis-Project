"""
Retail Transaction Analysis Project
==================================

A comprehensive analysis of retail transaction data to uncover customer behavior,
seasonal trends, and promotional impact for strategic decision-making.

Author: Data Analyst
Date: February 2026
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class RetailAnalyzer:
    """
    A comprehensive retail transaction analyzer for uncovering business insights.
    """
    
    def __init__(self, csv_file_path):
        """
        Initialize the analyzer with the dataset.
        
        Args:
            csv_file_path (str): Path to the CSV file containing transaction data
        """
        self.csv_file_path = csv_file_path
        self.df = None
        self.insights = []
        
    def load_and_prepare_data(self):
        """
        Task 1: Data Preparation
        Load the CSV file and prepare the data for analysis.
        """
        print("=" * 60)
        print("TASK 1: DATA PREPARATION")
        print("=" * 60)
        
        try:
            # Read the CSV file
            self.df = pd.read_csv(self.csv_file_path)
            print(f"✓ Successfully loaded {len(self.df)} transactions from {self.csv_file_path}")
            
            # Validate required columns
            required_columns = [
                'Transaction_ID', 'Date', 'Customer_Name', 'Product', 'Total_Items',
                'Total_Cost', 'Payment_Method', 'City', 'Store_Type', 'Discount_Applied',
                'Customer_Category', 'Season', 'Promotion'
            ]
            
            missing_columns = [col for col in required_columns if col not in self.df.columns]
            if missing_columns:
                print(f"❌ Error: Missing required columns: {missing_columns}")
                print(f"Available columns: {list(self.df.columns)}")
                return False
            
            print("✓ All required columns found")
            
            # Display basic info about the dataset
            print(f"\nDataset Shape: {self.df.shape}")
            print(f"Columns: {list(self.df.columns)}")
            
            # Parse and convert Date column
            self.df['Date'] = pd.to_datetime(self.df['Date'])
            print("✓ Date column converted to datetime format")
            
            # Extract additional date information
            self.df['Year'] = self.df['Date'].dt.year
            self.df['Month'] = self.df['Date'].dt.month
            self.df['DayOfWeek'] = self.df['Date'].dt.day_name()
            self.df['MonthName'] = self.df['Date'].dt.month_name()
            print("✓ Extracted Year, Month, DayOfWeek, and MonthName from Date")
            
            # Check for missing values
            missing_values = self.df.isnull().sum()
            if missing_values.sum() > 0:
                print(f"\n⚠️  Missing values found:")
                for col, count in missing_values[missing_values > 0].items():
                    print(f"   {col}: {count} missing values")
                
                # Handle missing values if any
                print("✓ Handling missing values...")
                # Fill missing numeric values with median
                numeric_cols = self.df.select_dtypes(include=[np.number]).columns
                for col in numeric_cols:
                    if self.df[col].isnull().sum() > 0:
                        self.df[col].fillna(self.df[col].median(), inplace=True)
                
                # Fill missing categorical values with mode
                categorical_cols = self.df.select_dtypes(include=['object']).columns
                for col in categorical_cols:
                    if col != 'Date' and self.df[col].isnull().sum() > 0:
                        self.df[col].fillna(self.df[col].mode()[0], inplace=True)
            else:
                print("✓ No missing values found")
            
            # Data validation
            print(f"\n📊 Data validation:")
            print(f"   Date range: {self.df['Date'].min().date()} to {self.df['Date'].max().date()}")
            print(f"   Total cost range: ${self.df['Total_Cost'].min():.2f} to ${self.df['Total_Cost'].max():.2f}")
            print(f"   Items per transaction: {self.df['Total_Items'].min()} to {self.df['Total_Items'].max()}")
            
            # Display first few rows
            print(f"\nFirst 5 rows of the dataset:")
            print(self.df.head())
            
        except FileNotFoundError:
            print(f"❌ Error: Could not find the file '{self.csv_file_path}'")
            print("Please ensure the CSV file is in the current directory.")
            print("Expected filename: 'Retail_Transactions_Dataset.csv'")
            return False
        except pd.errors.EmptyDataError:
            print(f"❌ Error: The file '{self.csv_file_path}' is empty")
            return False
        except pd.errors.ParserError as e:
            print(f"❌ Error parsing CSV file: {str(e)}")
            print("Please check the CSV file format")
            return False
        except Exception as e:
            print(f"❌ Error loading data: {str(e)}")
            return False
            
        return True
    def basic_exploration(self):
        """
        Task 2: Basic Exploration
        Perform basic exploratory analysis on the dataset.
        """
        print("\n" + "=" * 60)
        print("TASK 2: BASIC EXPLORATION")
        print("=" * 60)
        
        # Total number of transactions
        total_transactions = len(self.df)
        print(f"📊 Total number of transactions: {total_transactions:,}")
        
        # Number of unique customers
        unique_customers = self.df['Customer_Name'].nunique()
        print(f"👥 Number of unique customers: {unique_customers:,}")
        
        # Top 5 most common products
        print(f"\n🏆 Top 5 most common products:")
        # Split products and count occurrences
        all_products = []
        for products in self.df['Product'].dropna():
            if isinstance(products, str):
                # Split by comma and clean up
                product_list = [p.strip() for p in products.split(',')]
                all_products.extend(product_list)
        
        product_counts = pd.Series(all_products).value_counts().head(5)
        for i, (product, count) in enumerate(product_counts.items(), 1):
            print(f"   {i}. {product}: {count:,} transactions")
        
        # Cities with highest number of transactions
        print(f"\n🏙️ Top 5 cities by transaction count:")
        city_counts = self.df['City'].value_counts().head(5)
        for i, (city, count) in enumerate(city_counts.items(), 1):
            print(f"   {i}. {city}: {count:,} transactions")
        
        # Store insights
        self.insights.extend([
            f"Dataset contains {total_transactions:,} transactions from {unique_customers:,} unique customers",
            f"Most popular product: {product_counts.index[0]} ({product_counts.iloc[0]:,} transactions)",
            f"Busiest city: {city_counts.index[0]} ({city_counts.iloc[0]:,} transactions)"
        ])
    
    def customer_behavior_analysis(self):
        """
        Task 3: Customer Behaviour Analysis
        Analyze customer spending patterns and preferences.
        """
        print("\n" + "=" * 60)
        print("TASK 3: CUSTOMER BEHAVIOUR ANALYSIS")
        print("=" * 60)
        
        # Average spending by customer category
        print("💰 Average spending by customer category:")
        avg_spending = self.df.groupby('Customer_Category')['Total_Cost'].mean().sort_values(ascending=False)
        for category, avg_cost in avg_spending.items():
            print(f"   {category}: ${avg_cost:.2f}")
        
        # Payment method preferences by customer category
        print(f"\n💳 Payment method preferences by customer category:")
        payment_prefs = pd.crosstab(self.df['Customer_Category'], self.df['Payment_Method'], normalize='index') * 100
        print(payment_prefs.round(1))
        
        # Average items per transaction by store type
        print(f"\n🛒 Average items per transaction by store type:")
        avg_items = self.df.groupby('Store_Type')['Total_Items'].mean().sort_values(ascending=False)
        for store_type, avg_items_count in avg_items.items():
            print(f"   {store_type}: {avg_items_count:.1f} items")
        
        # Store insights
        highest_spending_category = avg_spending.index[0]
        self.insights.extend([
            f"Highest spending customer category: {highest_spending_category} (${avg_spending.iloc[0]:.2f} average)",
            f"Store type with most items per transaction: {avg_items.index[0]} ({avg_items.iloc[0]:.1f} items)"
        ])
    
    def promotion_discount_analysis(self):
        """
        Task 4: Promotion & Discount Impact
        Analyze the effectiveness of promotions and discounts.
        """
        print("\n" + "=" * 60)
        print("TASK 4: PROMOTION & DISCOUNT IMPACT")
        print("=" * 60)
        
        # Average cost with vs without discount
        print("🎯 Impact of discounts on transaction cost:")
        discount_impact = self.df.groupby('Discount_Applied')['Total_Cost'].agg(['mean', 'count'])
        for discount_status, stats in discount_impact.iterrows():
            status_text = "With Discount" if discount_status else "Without Discount"
            print(f"   {status_text}: ${stats['mean']:.2f} average (n={stats['count']:,})")
        
        # Average items by promotion type
        print(f"\n🎁 Average items purchased by promotion type:")
        promo_items = self.df.groupby('Promotion')['Total_Items'].agg(['mean', 'count']).sort_values('mean', ascending=False)
        for promotion, stats in promo_items.iterrows():
            print(f"   {promotion}: {stats['mean']:.1f} items average (n={stats['count']:,})")
        
        # Most effective promotion by total cost
        print(f"\n💎 Most effective promotions by average transaction value:")
        promo_cost = self.df.groupby('Promotion')['Total_Cost'].agg(['mean', 'count']).sort_values('mean', ascending=False)
        for promotion, stats in promo_cost.iterrows():
            print(f"   {promotion}: ${stats['mean']:.2f} average (n={stats['count']:,})")
        
        # Store insights
        most_effective_promo = promo_cost.index[0]
        discount_diff = discount_impact.loc[True, 'mean'] - discount_impact.loc[False, 'mean'] if True in discount_impact.index and False in discount_impact.index else 0
        
        self.insights.extend([
            f"Most effective promotion: {most_effective_promo} (${promo_cost.iloc[0]['mean']:.2f} average)",
            f"Discount impact: {'Increases' if discount_diff > 0 else 'Decreases'} average spending by ${abs(discount_diff):.2f}"
        ])
    def seasonality_analysis(self):
        """
        Task 5: Seasonality Trends
        Analyze seasonal patterns in the data.
        """
        print("\n" + "=" * 60)
        print("TASK 5: SEASONALITY TRENDS")
        print("=" * 60)
        
        # Total revenue by season
        print("🌟 Total revenue by season:")
        seasonal_revenue = self.df.groupby('Season')['Total_Cost'].sum().sort_values(ascending=False)
        for season, revenue in seasonal_revenue.items():
            print(f"   {season}: ${revenue:,.2f}")
        
        # Average spending per season
        print(f"\n📈 Average spending per season:")
        seasonal_avg = self.df.groupby('Season')['Total_Cost'].mean().sort_values(ascending=False)
        for season, avg_spending in seasonal_avg.items():
            print(f"   {season}: ${avg_spending:.2f}")
        
        # Seasonal preferences for store types
        print(f"\n🏪 Store type preferences by season (% of transactions):")
        store_season = pd.crosstab(self.df['Season'], self.df['Store_Type'], normalize='index') * 100
        print(store_season.round(1))
        
        # Create seasonal spending plot
        plt.figure(figsize=(10, 6))
        seasonal_avg.plot(kind='bar', color='skyblue', edgecolor='navy')
        plt.title('Average Spending per Season', fontsize=16, fontweight='bold')
        plt.xlabel('Season', fontsize=12)
        plt.ylabel('Average Spending ($)', fontsize=12)
        plt.xticks(rotation=45)
        plt.grid(axis='y', alpha=0.3)
        
        # Add value labels on bars
        for i, v in enumerate(seasonal_avg.values):
            plt.text(i, v + 1, f'${v:.0f}', ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        plt.savefig('seasonal_spending.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        # Store insights
        highest_revenue_season = seasonal_revenue.index[0]
        self.insights.extend([
            f"Highest revenue season: {highest_revenue_season} (${seasonal_revenue.iloc[0]:,.2f})",
            f"Highest average spending season: {seasonal_avg.index[0]} (${seasonal_avg.iloc[0]:.2f})"
        ])
    
    def create_visualization_dashboard(self):
        """
        Task 6: Visualisation Dashboard
        Create comprehensive visualizations for business insights.
        """
        print("\n" + "=" * 60)
        print("TASK 6: VISUALIZATION DASHBOARD")
        print("=" * 60)
        
        # Create a figure with subplots
        fig = plt.figure(figsize=(20, 15))
        
        # 1. Bar plot of transactions per city (top 10)
        plt.subplot(2, 3, 1)
        city_counts = self.df['City'].value_counts().head(10)
        city_counts.plot(kind='bar', color='lightcoral')
        plt.title('Top 10 Cities by Transaction Count', fontsize=14, fontweight='bold')
        plt.xlabel('City')
        plt.ylabel('Number of Transactions')
        plt.xticks(rotation=45)
        plt.grid(axis='y', alpha=0.3)
        
        # 2. Pie chart of payment methods
        plt.subplot(2, 3, 2)
        payment_counts = self.df['Payment_Method'].value_counts()
        colors = plt.cm.Set3(np.linspace(0, 1, len(payment_counts)))
        plt.pie(payment_counts.values, labels=payment_counts.index, autopct='%1.1f%%', 
                colors=colors, startangle=90)
        plt.title('Distribution of Payment Methods', fontsize=14, fontweight='bold')
        
        # 3. Line chart of monthly revenue trends
        plt.subplot(2, 3, 3)
        monthly_revenue = self.df.groupby(['Year', 'Month'])['Total_Cost'].sum().reset_index()
        monthly_revenue['Date'] = pd.to_datetime(monthly_revenue[['Year', 'Month']].assign(day=1))
        
        if len(monthly_revenue['Year'].unique()) > 1:
            # Group by year if multiple years
            for year in sorted(monthly_revenue['Year'].unique()):
                year_data = monthly_revenue[monthly_revenue['Year'] == year]
                plt.plot(year_data['Month'], year_data['Total_Cost'], marker='o', label=f'{year}')
            plt.legend()
        else:
            plt.plot(monthly_revenue['Month'], monthly_revenue['Total_Cost'], marker='o', color='green')
        
        plt.title('Monthly Revenue Trends', fontsize=14, fontweight='bold')
        plt.xlabel('Month')
        plt.ylabel('Total Revenue ($)')
        plt.grid(True, alpha=0.3)
        
        # 4. Heatmap of revenue by season and customer category
        plt.subplot(2, 3, 4)
        season_customer_revenue = self.df.groupby(['Season', 'Customer_Category'])['Total_Cost'].sum().unstack()
        sns.heatmap(season_customer_revenue, annot=True, fmt='.0f', cmap='YlOrRd', cbar_kws={'label': 'Total Revenue ($)'})
        plt.title('Revenue Heatmap: Season vs Customer Category', fontsize=14, fontweight='bold')
        plt.xlabel('Customer Category')
        plt.ylabel('Season')
        
        # 5. Store type distribution
        plt.subplot(2, 3, 5)
        store_counts = self.df['Store_Type'].value_counts()
        store_counts.plot(kind='bar', color='lightgreen')
        plt.title('Transactions by Store Type', fontsize=14, fontweight='bold')
        plt.xlabel('Store Type')
        plt.ylabel('Number of Transactions')
        plt.xticks(rotation=45)
        plt.grid(axis='y', alpha=0.3)
        
        # 6. Customer category spending distribution
        plt.subplot(2, 3, 6)
        self.df.boxplot(column='Total_Cost', by='Customer_Category', ax=plt.gca())
        plt.title('Spending Distribution by Customer Category', fontsize=14, fontweight='bold')
        plt.xlabel('Customer Category')
        plt.ylabel('Total Cost ($)')
        plt.xticks(rotation=45)
        
        plt.tight_layout()
        plt.savefig('retail_dashboard.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print("✓ Visualization dashboard created and saved as 'retail_dashboard.png'")
        print("✓ Seasonal spending chart saved as 'seasonal_spending.png'")
    
    def generate_summary_report(self):
        """
        Generate a comprehensive summary of key insights.
        """
        print("\n" + "=" * 60)
        print("KEY BUSINESS INSIGHTS SUMMARY")
        print("=" * 60)
        
        print("📋 Executive Summary:")
        print("-" * 40)
        
        for i, insight in enumerate(self.insights, 1):
            print(f"{i}. {insight}")
        
        # Additional calculated insights
        print(f"\n📊 Additional Key Metrics:")
        print("-" * 40)
        
        # Revenue metrics
        total_revenue = self.df['Total_Cost'].sum()
        avg_transaction_value = self.df['Total_Cost'].mean()
        
        print(f"• Total Revenue: ${total_revenue:,.2f}")
        print(f"• Average Transaction Value: ${avg_transaction_value:.2f}")
        print(f"• Revenue per Customer: ${total_revenue / self.df['Customer_Name'].nunique():.2f}")
        
        # Operational metrics
        avg_items_per_transaction = self.df['Total_Items'].mean()
        most_popular_payment = self.df['Payment_Method'].mode()[0]
        
        print(f"• Average Items per Transaction: {avg_items_per_transaction:.1f}")
        print(f"• Most Popular Payment Method: {most_popular_payment}")
        
        # Seasonal insights
        peak_season = self.df.groupby('Season')['Total_Cost'].sum().idxmax()
        print(f"• Peak Revenue Season: {peak_season}")
        
        print(f"\n💡 Strategic Recommendations:")
        print("-" * 40)
        print("1. Focus marketing efforts on high-value customer categories")
        print("2. Optimize inventory for peak seasons and popular products")
        print("3. Enhance promotion strategies based on effectiveness analysis")
        print("4. Consider location-based strategies for top-performing cities")
        print("5. Leverage payment method preferences for customer experience")
    
    def run_complete_analysis(self):
        """
        Execute the complete retail analysis workflow.
        """
        print("🚀 RETAIL TRANSACTION ANALYSIS")
        print("=" * 60)
        print("Analyzing customer behavior, seasonal trends, and promotional impact")
        print("=" * 60)
        
        # Execute all analysis tasks
        if not self.load_and_prepare_data():
            return
        
        self.basic_exploration()
        self.customer_behavior_analysis()
        self.promotion_discount_analysis()
        self.seasonality_analysis()
        self.create_visualization_dashboard()
        self.generate_summary_report()
        
        print(f"\n✅ Analysis complete! Check the generated visualizations:")
        print("   • retail_dashboard.png - Comprehensive dashboard")
        print("   • seasonal_spending.png - Seasonal spending trends")


def main():
    """
    Main function to run the retail analysis.
    """
    # Initialize the analyzer
    analyzer = RetailAnalyzer('Retail_Transactions_Dataset.csv')
    
    # Run the complete analysis
    analyzer.run_complete_analysis()


if __name__ == "__main__":
    main()