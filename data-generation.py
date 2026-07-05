import pandas as pd
import numpy as np

# Seed for reproducibility
np.random.seed(42)

# Total number of corporate clients
num_clients = 1000

# Generating Raw Data Columns
client_ids = [f"COMP_{i:04d}" for i in range(1, num_clients + 1)]
company_names = [f"Global Tech Solutions {i}" if i%3==0 else f"Apex Industries {i}" if i%3==1 else f"Alpha Logistics {i}" for i in range(1, num_clients + 1)]
segments = np.random.choice(['Enterprise', 'Mid-Market', 'SMB'], size=num_clients, p=[0.2, 0.5, 0.3])

# Contract Metrics
contract_types = np.random.choice(['Annual', 'Monthly'], size=num_clients, p=[0.6, 0.4])
# MRR (Monthly Recurring Revenue) based on segment
mrr = np.where(segments == 'Enterprise', np.random.randint(5000, 15000, size=num_clients),
       np.where(segments == 'Mid-Market', np.random.randint(1500, 4999, size=num_clients), 
                 np.random.randint(500, 1499, size=num_clients)))

# Usage Metrics (Last 30 days)
login_frequency_baseline = np.random.randint(10, 30, size=num_clients)
# Introduce a usage drop for some clients (this will be our churn indicator)
usage_drop_corrupted = np.random.choice([0, 1], size=num_clients, p=[0.75, 0.25])
usage_drop_percentage = np.where(usage_drop_corrupted == 1, np.random.randint(40, 85, size=num_clients), np.random.randint(0, 15, size=num_clients))

# Support & Engagement
support_tickets_raised = np.random.randint(0, 10, size=num_clients) + (usage_drop_corrupted * np.random.randint(3, 7, size=num_clients))
nps_score = np.clip(np.random.randint(5, 11, size=num_clients) - (usage_drop_corrupted * np.random.randint(3, 6, size=num_clients)), 1, 10)

# Create DataFrame
df = pd.DataFrame({
    'CustomerID': client_ids,
    'CompanyName': company_names,
    'Segment': segments,
    'ContractType': contract_types,
    'MRR': mrr,
    'MonthlyLogins': np.clip(login_frequency_baseline - (usage_drop_percentage * 0.2), 1, 30).astype(int),
    'UsageDrop%': usage_drop_percentage,
    'SupportTicketsRaised': support_tickets_raised,
    'NPS_Score': nps_score,
    'Churn_Label': usage_drop_corrupted # 1 = At Risk / Churned, 0 = Healthy
})

# Save to CSV
df.to_csv('saas_churn_data.csv', index=False)
print("🔥 Boom! 'saas_churn_data.csv' is generated.")