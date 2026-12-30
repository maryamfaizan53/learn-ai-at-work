# Totals

As of 2 November 2026. Computed by `stage3_draft.py`.

| Figure | Amount |
| --- | ---: |
| Payments received (42) | 31,367.91 |
| Applied | 29,450.15 |
| Unallocated | 1,917.76 |
| Ledger open before the run | 65,832.94 |
| **Still open (39 invoices)** | **36,382.79** |
| Not yet due | 18,028.55 |
| 1-30 days | 11,946.45 |
| 31-60 days | 3,908.97 |
| 61-90 days | 1,414.76 |
| Over 90 days | 0.00 |
| Disputed | 1,084.06 |
| **Overdue, not disputed** | **17,270.18** |

## Accounts that meet the hold rule (4.1)

- **Harbourline Hotels Group (C001)**: 72 days overdue on INV-4141. Hold approved by Rosa. This worker did not place it.

## Every account with a balance, tested both ways

Limits are from `customers.csv` (3.2). Disputed invoices count in the balance, but not in the age (INV-4199 is 33 days overdue, so it would not change the result).

| Customer | Balance | Limit | Oldest, days overdue | Over 60 days | More than 10 percent over limit |
| --- | ---: | ---: | ---: | --- | --- |
| Harbourline Hotels Group (C001) | 10,211.79 | 25,000.00 | 72 | **Yes** | No |
| Little Fern Café (C002) | 431.80 | 2,500.00 | 0 | No | No |
| Brickyard Bistro (C004) | 1,880.25 | 6,000.00 | 0 | No | No |
| Morning Tide Coffee (C005) | 1,539.89 | 2,500.00 | 5 | No | No |
| Olive & Thyme Kitchen (C006) | 773.13 | 8,000.00 | 0 | No | No |
| Saltmarsh Inn (C007) | 2,157.01 | 10,000.00 | 0 | No | No |
| Pocket Espresso Bar (C009) | 339.22 | 1,500.00 | 37 | No | No |
| Riverside Deli (C010) | 648.97 | 3,000.00 | 0 | No | No |
| Quarry Lane Café (C014) | 208.04 | 2,000.00 | 0 | No | No |
| The Lantern Room (C015) | 6,484.91 | 7,000.00 | 0 | No | No |
| Bluebell Tea House (C016) | 50.50 | 2,000.00 | 0 | No | No |
| Ember Grill House (C017) | 471.09 | 8,000.00 | 0 | No | No |
| Station Square Kiosks (C018) | 996.85 | 6,000.00 | 0 | No | No |
| Westgate College Catering (C019) | 4,699.53 | 15,000.00 | 15 | No | No |
| Maple Court Care Home (C024) | 2,417.84 | 7,000.00 | 16 | No | No |
| Fig & Honey Patisserie (C025) | 1,316.03 | 3,000.00 | 8 | No | No |
| Corner Cup Coffee Co. (C026) | 818.52 | 10,000.00 | 0 | No | No |
| Peppercorn Noodle Bar (C028) | 596.28 | 4,000.00 | 0 | No | No |
| Seven Bridges Hostel (C030) | 341.14 | 4,000.00 | 19 | No | No |

Nothing open: The Copper Kettle, Northfield Canteen Services, Golden Crust Bakery, Tall Pines Lodge, Mango Street Eatery, Driftwood Beach Café, Hilltop Golf Club, Sunny Side Diner, The Oak Barrel, Lakeview Conference Centre, Greenway Office Cafés.
