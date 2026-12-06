from mailroom import count_by_group, joined_since, next_send_date, total_subscribers

assert total_subscribers() == 24, "total subscribers should be 24"

counts = count_by_group()
assert counts["tea-curious"] == 8, "tea-curious should have 8"
assert counts["gift-buyers"] == 8, "gift-buyers should have 8"
assert counts["daily-drinkers"] == 8, "daily-drinkers should have 8"

assert joined_since("2026-11-20", 30) == 7, "2026-11-20 should have 7 joined in the last 30 days"

assert next_send_date("2026-11-20") == "2026-12-07", "next send after 2026-11-20 should be 2026-12-07"
assert next_send_date("2026-12-07") == "2027-01-04", "next send after 2026-12-07 should be 2027-01-04"

print("all checks passed")
