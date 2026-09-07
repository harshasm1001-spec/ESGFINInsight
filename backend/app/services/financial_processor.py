import pandas as pd
from typing import Dict, Any, List

class FinancialProcessor:
    """Extracts data from Excel Balance Sheets and Income Statements and calculates financial ratios."""
    
    def __init__(self):
        # Define row mappings for robust extraction
        self.bs_mappings = {
            "current_assets": ["current assets and loans & advances", "current assets"],
            "current_liabilities": ["current liabilities & provisions", "current liabilities"],
            "cash_balance": ["cash & bank balance", "cash and cash equivalents"],
            "total_assets": ["total assets"],
            "total_liabilities": ["total liabilities", "total outside liabilities"],
            "total_capital": ["total capital", "share capital"],
            "reserves_funds": ["reserves and funds", "reserves & surplus"]
        }
        
        self.ie_mappings = {
            "pat": ["profit after tax", "net profit"],
            "revenue": ["sales", "net sales", "total income", "revenue from operations"]
        }

    def _find_value(self, df: pd.DataFrame, mappings: List[str]) -> float:
        """Helper to find a value in the dataframe matching the given row name mappings."""
        for idx, row in df.iterrows():
            name = str(row.iloc[0]).strip().lower()
            val = row.iloc[-1]
            if pd.notna(val) and isinstance(val, (int, float)):
                for mapping in mappings:
                    if mapping == name or name.startswith(mapping):
                        return float(val)
        return 0.0

    def process_financials(self, bs_path: str, ie_path: str) -> Dict[str, Any]:
        """Reads both Excel files and calculates the 6 requested ratios."""
        try:
            df_bs = pd.read_excel(bs_path)
            df_ie = pd.read_excel(ie_path)
            
            # Extract Balance Sheet variables
            current_assets = self._find_value(df_bs, self.bs_mappings["current_assets"])
            current_liabilities = self._find_value(df_bs, self.bs_mappings["current_liabilities"])
            cash_balance = self._find_value(df_bs, self.bs_mappings["cash_balance"])
            total_assets = self._find_value(df_bs, self.bs_mappings["total_assets"])
            total_liabilities = self._find_value(df_bs, self.bs_mappings["total_liabilities"])
            total_capital = self._find_value(df_bs, self.bs_mappings["total_capital"])
            reserves_funds = self._find_value(df_bs, self.bs_mappings["reserves_funds"])
            
            # Extract Income Statement variables
            pat = self._find_value(df_ie, self.ie_mappings["pat"])
            revenue = self._find_value(df_ie, self.ie_mappings["revenue"])
            
            # Derived Equity
            equity = total_capital + reserves_funds
            
            # Calculate Ratios safely
            current_ratio = (current_assets / current_liabilities) if current_liabilities else 0.0
            cash_ratio = (cash_balance / current_liabilities) if current_liabilities else 0.0
            net_profit_margin = (pat / revenue) * 100 if revenue else 0.0
            roa = (pat / total_assets) * 100 if total_assets else 0.0
            debt_to_equity = (total_liabilities / equity) if equity else 0.0
            asset_turnover = (revenue / total_assets) if total_assets else 0.0
            
            return {
                "success": True,
                "raw_values": {
                    "Current Assets": current_assets,
                    "Current Liabilities": current_liabilities,
                    "Cash & Bank Balance": cash_balance,
                    "Total Assets": total_assets,
                    "Total Liabilities": total_liabilities,
                    "Equity": equity,
                    "PAT": pat,
                    "Revenue": revenue
                },
                "ratios": [
                    {"name": "Current Ratio", "value": round(current_ratio, 2), "min_val": 0.5, "max_val": 3.0},
                    {"name": "Cash Ratio", "value": round(cash_ratio, 2), "min_val": 0.1, "max_val": 2.0},
                    {"name": "Net Profit Margin", "value": round(net_profit_margin, 2), "min_val": -10.0, "max_val": 40.0},
                    {"name": "Return on Assets (ROA)", "value": round(roa, 2), "min_val": -5.0, "max_val": 25.0},
                    {"name": "Debt-to-Equity Ratio", "value": round(debt_to_equity, 2), "min_val": 0.0, "max_val": 5.0},
                    {"name": "Asset Turnover Ratio", "value": round(asset_turnover, 2), "min_val": 0.1, "max_val": 3.0}
                ]
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
