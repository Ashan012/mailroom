from mailroom import count_by_group, total_subscribers

assert total_subscribers() == 24, "total subscribers should be 24"

counts = count_by_group()
assert counts["tea-curious"] == 8, "tea-curious should have 8"
assert counts["gift-buyers"] == 8, "gift-buyers should have 8"
assert counts["daily-drinkers"] == 8, "daily-drinkers should have 8"

print("all checks passed")
