# 1. DATASET
survey_data = {
    "18-29": {"Coffee": 40, "Tea": 25, "Neither": 15},
    "30-49": {"Coffee": 65, "Tea": 20, "Neither": 15},
    "50+":   {"Coffee": 50, "Tea": 30, "Neither": 20}
}

# 2. FUNCTIONS
def get_total(data):
    total = 0
    for age_group, drinks in data.items():
        total += sum(drinks.values())
    return total

def get_row_percentages(data):
    grand_total = get_total(data)
    row_percentages = {}
    for age_group, drinks in data.items():
        row_total = sum(drinks.values())
        row_percentages[age_group] = round((row_total / grand_total) * 100, 1)
    return row_percentages

def get_drink_percentages(data):
    grand_total = get_total(data)
    drink_totals = {"Coffee": 0, "Tea": 0, "Neither": 0}
    
    for age_group, drinks in data.items():
        for drink, count in drinks.items():
            drink_totals[drink] += count
            
    drink_percentages = {}
    for drink, total in drink_totals.items():
        drink_percentages[drink] = round((total / grand_total) * 100, 1)
    return drink_percentages

def conditional_by_age(data, age_group):
    drinks = data[age_group]
    row_total = sum(drinks.values())
    
    cond_percentages = {}
    for drink, count in drinks.items():
        cond_percentages[drink] = round((count / row_total) * 100, 1)
    return cond_percentages

# 3. RUN & PRINT RESULTS
print("Grand Total:", get_total(survey_data))
print("Row Marginal (% by Age):", get_row_percentages(survey_data))
print("Column Marginal (% by Drink):", get_drink_percentages(survey_data))
print("Conditional (18-29 only):", conditional_by_age(survey_data, "18-29"))
