#!/usr/bin/env python3
"""
Retail Analysis Launcher
========================

This script handles the complete workflow:
1. Checks if dataset exists
2. Runs the complete analysis
3. Provides summary of outputs
"""

import os
import sys
from pathlib import Path

def check_dataset_exists():
    """Check if the retail dataset exists."""
    return os.path.exists('Retail_Transactions_Dataset.csv')

def run_analysis():
    """Run the main retail analysis."""
    print("\n🚀 Starting retail transaction analysis...")
    try:
        from retail_analysis import main as analysis_main
        analysis_main()
        return True
    except Exception as e:
        print(f"❌ Error running analysis: {e}")
        return False

def check_outputs():
    """Check if output files were generated."""
    output_files = [
        'retail_dashboard.png',
        'seasonal_spending.png'
    ]
    
    generated_files = []
    for file in output_files:
        if os.path.exists(file):
            generated_files.append(file)
    
    return generated_files

def main():
    """Main launcher function."""
    print("🏪 RETAIL TRANSACTION ANALYSIS LAUNCHER")
    print("=" * 60)
    print("Comprehensive analysis of retail data for business insights")
    print("=" * 60)
    
    # Step 1: Check for dataset
    if not check_dataset_exists():
        print("❌ Error: Retail_Transactions_Dataset.csv not found!")
        print("Please ensure your CSV file is named 'Retail_Transactions_Dataset.csv'")
        print("and is located in the current directory.")
        return
    else:
        print("✅ Dataset found: Retail_Transactions_Dataset.csv")
    
    # Step 2: Run analysis
    if not run_analysis():
        print("❌ Analysis failed. Please check error messages above.")
        return
    
    # Step 3: Check outputs
    generated_files = check_outputs()
    
    print(f"\n{'='*60}")
    print("🎉 ANALYSIS COMPLETE!")
    print("=" * 60)
    
    if generated_files:
        print("📈 Generated visualizations:")
        for file in generated_files:
            file_size = os.path.getsize(file) / 1024  # KB
            print(f"   • {file} ({file_size:.1f} KB)")
    
    print(f"\n📋 Project files:")
    project_files = [
        'retail_analysis.py',
        'Retail_Transactions_Dataset.csv',
        'README.md'
    ]
    
    for file in project_files:
        if os.path.exists(file):
            print(f"   ✅ {file}")
        else:
            print(f"   ❌ {file} (missing)")
    
    print(f"\n💡 Next steps:")
    print("   1. Review the console output above for key insights")
    print("   2. Open the generated PNG files to view visualizations")
    print("   3. Use insights for strategic business decisions")
    print("   4. Customize the analysis code for your specific needs")

if __name__ == "__main__":
    main()