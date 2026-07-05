USE saas_analytics;

SELECT 
    Segment,
    ContractType,
    COUNT(CustomerID) AS Total_Clients,
    SUM(MRR) AS Total_Segment_MRR,
    SUM(CASE WHEN Churn_Label = 1 THEN 1 ELSE 0 END) AS At_Risk_Clients,
    SUM(CASE WHEN Churn_Label = 1 THEN MRR ELSE 0 END) AS Revenue_At_Risk,
    ROUND((SUM(CASE WHEN Churn_Label = 1 THEN MRR ELSE 0 END) / SUM(MRR)) * 100, 2) AS Revenue_Risk_Percentage,
    ROUND(AVG(MonthlyLogins), 1) AS Avg_Monthly_Logins,
    ROUND(AVG(NPS_Score), 1) AS Avg_Net_Promoter_Score
FROM 
    customer_churn
GROUP BY 
    Segment, ContractType
ORDER BY 
    Revenue_At_Risk DESC;