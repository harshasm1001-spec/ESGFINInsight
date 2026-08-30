from sqlalchemy import Column, Integer, String, Float, Boolean, Text
from app.database.session import Base

class ESGIndicator(Base):
    __tablename__ = "esg_indicators"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(20), unique=True, index=True, nullable=False) # e.g. E1, S1
    category = Column(String(50), nullable=False) # Environmental, Social, Governance
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)


class FinancialRatio(Base):
    __tablename__ = "financial_ratios"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, index=True, nullable=False) # e.g. CURRENT_RATIO
    name = Column(String(255), nullable=False)
    formula_description = Column(Text, nullable=True)
    higher_is_better = Column(Boolean, default=True)
    is_active = Column(Boolean, default=True)


class Benchmark(Base):
    __tablename__ = "benchmarks"

    id = Column(Integer, primary_key=True, index=True)
    financial_year = Column(String(20), nullable=False)
    ratio_code = Column(String(50), nullable=False)
    
    min_value = Column(Float, nullable=False)
    max_value = Column(Float, nullable=False)
    
    universe = Column(String(100), default="DEFAULT") # To support multiple benchmark sets
