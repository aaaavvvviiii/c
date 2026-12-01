from itertools import combinations

transactions = [
    ['Milk', 'Bread', 'Butter'],
    ['Bread', 'Butter'],
    ['Milk', 'Bread'],
    ['Milk', 'Butter'],
    ['Milk', 'Bread', 'Butter']]

min_support = 2
items = set(item for t in transactions for item in t)

for size in range(1, len(items) + 1):
    print(f"\nFrequent {size}-itemsets:")
    for combo in combinations(sorted(items), size):
        count = sum(set(combo).issubset(t) for t in transactions)
        if count >= min_support:
            print(combo, "Support:", count)
