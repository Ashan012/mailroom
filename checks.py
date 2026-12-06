from mailroom import (
    bad_join_dates,
    count_by_group,
    joined_since,
    next_send_date,
    subscriber_lines,
    total_subscribers,
)

assert total_subscribers() == 24, "total subscribers should be 24"

counts = count_by_group()
assert counts["tea-curious"] == 8, "tea-curious should have 8"
assert counts["gift-buyers"] == 8, "gift-buyers should have 8"
assert counts["daily-drinkers"] == 8, "daily-drinkers should have 8"

assert joined_since("2026-11-20", 30) == 7, "2026-11-20 should have 7 joined in the last 30 days"

assert next_send_date("2026-11-20") == "2026-12-07", "next send after 2026-11-20 should be 2026-12-07"
assert next_send_date("2026-12-07") == "2027-01-04", "next send after 2026-12-07 should be 2027-01-04"

assert bad_join_dates(subscriber_lines()) == [], "data/subscribers.csv should have no bad dates"

sample_lines = [
    "Ayesha,Khan,ayesha.khan@example.com,tea-curious,2026-02-30,waitlist form\n",
    "Tom,Becker,tom.becker@example.com,gift-buyers,2026-09-22,waitlist form\n",
]
assert bad_join_dates(sample_lines) == [1], "row 1 of the sample has 30 February"

print("all checks passed")
