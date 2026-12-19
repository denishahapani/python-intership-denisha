imp = int(input("Impressions: "))
clicks = int(input("Clicks: "))
spend = float(input("spend: "))
leads = int(input("Leads: "))

ctr = (clicks / imp) * 100
cpc = spend / clicks
cpl = spend /leads

print(f"CTR: {ctr:.2f}% cpc: {cpc:.2f}, CPL:{cpl:>2f}")