"""
Indian Income Tax Calculator (New Regime FY 2024-25)

This module calculates progressive income tax based on the new tax regime
with slab-wise taxation and standard deduction of ₹75,000.
"""

import logging
from typing import Dict, List, Tuple


class TaxCalculator:
    """Indian Income Tax Calculator for New Regime FY 2024-25."""
    
    def __init__(self):
        """Initialize tax calculator with tax slabs and rates."""
        self.standard_deduction = 75000
        self.tax_slabs = [
            (0, 300000, 0),
            (300000, 700000, 5),
            (700000, 1000000, 10),
            (1000000, 1200000, 15),
            (1200000, 1500000, 20),
            (1500000, float('inf'), 30)
        ]
    
    def calculate_tax(self, annual_income: float) -> Dict:
        """
        Calculate progressive tax on annual income.
        
        Args:
            annual_income: Annual income in rupees
            
        Returns:
            Dictionary containing detailed tax breakdown
            
        Raises:
            ValueError: If annual_income is negative
            TypeError: If annual_income is not a number
        """
        if not isinstance(annual_income, (int, float)):
            raise TypeError("Annual income must be a number")
        
        if annual_income < 0:
            raise ValueError("Annual income cannot be negative")
        taxable_income = max(0, annual_income - self.standard_deduction)
        
        slab_details = []
        total_tax = 0.0
        remaining_income = taxable_income
        
        for lower_limit, upper_limit, rate in self.tax_slabs:
            if remaining_income <= 0:
                break
                
            slab_upper = min(upper_limit, lower_limit + remaining_income)
            income_in_slab = slab_upper - lower_limit
            
            if income_in_slab > 0:
                tax_in_slab = income_in_slab * (rate / 100)
                total_tax += tax_in_slab
                
                slab_details.append({
                    'slab': f'{self._format_amount(lower_limit)} - {self._format_amount(upper_limit) if upper_limit != float("inf") else "Above"}',
                    'rate': f'{rate}%',
                    'income_in_slab': income_in_slab,
                    'tax_in_slab': tax_in_slab
                })
                
                remaining_income -= income_in_slab
        
        effective_rate = (total_tax / annual_income * 100) if annual_income > 0 else 0
        
        return {
            'annual_income': annual_income,
            'standard_deduction': self.standard_deduction,
            'taxable_income': taxable_income,
            'total_tax': total_tax,
            'effective_tax_rate': effective_rate,
            'slab_breakdown': slab_details
        }
    
    def _format_amount(self, amount: float) -> str:
        """Format amount in rupees with appropriate notation."""
        if amount >= 100000:
            return f'{amount/100000:.1f}L'
        elif amount >= 1000:
            return f'{amount/1000:.0f}K'
        else:
            return f'{amount:.0f}'
    
    def display_tax_breakdown(self, tax_details: Dict) -> None:
        """Display detailed tax breakdown in formatted manner."""
        print("\n" + "="*60)
        print("INDIAN INCOME TAX CALCULATOR (NEW REGIME FY 2024-25)")
        print("="*60)
        
        print(f"\nAnnual Income: ₹{tax_details['annual_income']:,.2f}")
        print(f"Standard Deduction: ₹{tax_details['standard_deduction']:,.2f}")
        print(f"Taxable Income: ₹{tax_details['taxable_income']:,.2f}")
        
        print("\n" + "-"*50)
        print("TAX SLAB BREAKDOWN:")
        print("-"*50)
        
        for slab in tax_details['slab_breakdown']:
            print(f"Slab: {slab['slab']} @ {slab['rate']}")
            print(f"  Income in slab: ₹{slab['income_in_slab']:,.2f}")
            print(f"  Tax on slab: ₹{slab['tax_in_slab']:,.2f}")
            print()
        
        print("-"*50)
        print(f"Total Tax: ₹{tax_details['total_tax']:,.2f}")
        print(f"Effective Tax Rate: {tax_details['effective_tax_rate']:.2f}%")
        print(f"Net Income (After Tax): ₹{tax_details['annual_income'] - tax_details['total_tax']:,.2f}")
        print("="*60)


def setup_logging():
    """Setup logging configuration for tax calculator."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('tax_calculator.log'),
            logging.StreamHandler()
        ]
    )


def get_valid_income():
    """Get and validate user input for annual income."""
    while True:
        try:
            income_input = input("\nAnnual Income (₹): ").strip()
            
            if income_input.lower() in ['quit', 'exit', 'q']:
                return None
            
            annual_income = float(income_input)
            
            if annual_income < 0:
                raise ValueError("Income cannot be negative")
                
            if annual_income > 100000000:  # 100 crore limit
                raise ValueError("Income exceeds maximum limit (₹100 crore)")
            
            return annual_income
            
        except ValueError as e:
            if "could not convert" in str(e):
                print("Invalid input. Please enter a valid number.")
            else:
                print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\nOperation cancelled by user.")
            raise
        except Exception as e:
            print(f"Unexpected error: {e}")


def main():
    """Main function to run the tax calculator with comprehensive error handling."""
    setup_logging()
    logger = logging.getLogger(__name__)
    calculator = TaxCalculator()
    
    print("Indian Income Tax Calculator (New Regime FY 2024-25)")
    print("Enter your annual income in rupees (or 'quit' to exit):")
    
    while True:
        try:
            annual_income = get_valid_income()
            
            if annual_income is None:
                print("Exiting calculator...")
                break
            
            try:
                tax_details = calculator.calculate_tax(annual_income)
                calculator.display_tax_breakdown(tax_details)
                
                logger.info(f"Tax calculated successfully for income: ₹{annual_income:,.2f}")
                
            except (ValueError, TypeError) as e:
                logger.error(f"Input validation error: {e}")
                print(f"\nError: {e}")
                print("Please check your input and try again.")
                continue
            
            except Exception as e:
                logger.error(f"Unexpected calculation error: {e}")
                print(f"\nAn error occurred during calculation: {e}")
                print("Please try again or contact support if the issue persists.")
                continue
            
            else:
                print("\nCalculation completed successfully!")
                
            finally:
                print("-" * 60)
                
        except KeyboardInterrupt:
            print("\n\nCalculator interrupted by user. Exiting...")
            logger.info("Calculator session ended by user (KeyboardInterrupt)")
            break
            
        except Exception as e:
            logger.error(f"Unexpected error in main loop: {e}")
            print(f"\nAn unexpected error occurred: {e}")
            print("The calculator will continue running. Please try again.")
            
    logger.info("Tax calculator session ended")


if __name__ == "__main__":
    main()
