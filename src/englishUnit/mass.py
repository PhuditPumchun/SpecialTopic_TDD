# mass.py
# Unit conversion between Metric units (gram, kilogram) and English units (ounce, pound, stone, short ton)

def kg2lb(kg):
    """Convert Kilograms (kg) to Pounds (lb)"""
    return kg * 2.20462262

def lb2kg(lb):
    """Convert Pounds (lb) to Kilograms (kg)"""
    return lb * 0.45359237

def g2oz(g):
    """Convert Grams (g) to Ounces (oz)"""
    return g * 0.03527396

def oz2g(oz):
    """Convert Ounces (oz) to Grams (g)"""
    return oz * 28.349523125

def kg2st(kg):
    """Convert Kilograms (kg) to Stones (st)"""
    return kg * 0.15747304

def st2kg(st):
    """Convert Stones (st) to Kilograms (kg)"""
    return st * 6.35029318

def kg2ton(kg):
    """Convert Kilograms (kg) to Short Tons (US ton)"""
    return kg * 0.00110231

def ton2kg(ton):
    """Convert Short Tons (US ton) to Kilograms (kg)"""
    return ton * 907.18474
