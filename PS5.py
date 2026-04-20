import pandas as pd
data = {
    'Matrix Factor': [
        'Incumbency Effect',
        'Party Strength',
        'Past Work (OSINT)',
        'Personal Base',
        'Religious/Caste Base',
        'Digital Sentiment'
    ],
    'Candidate A (Incumbent)': [
        'High (Anticipated Anti-incumbency)',   
        'Strong National Presence',             
        'Verified Dev. Projects',               
        'Traditional Loyalists',                
        'Split Support',                        
        'Neutral/Negative'                      
    ],
    'Candidate B (Challenger)': [
        'N/A',                           
        'Regional Powerhouse',        
        'High Social Activism',              
        'Youth/Urban Appeal',               
        'Solidified Block',                    
        'Highly Positive'                       
    ],
    'Candidate C (Independent)': [
        'N/A',                              
        'Weak / Local Only',                    
        'Limited Record',                    
        'Hyper-Local Community',           
        'Minority Niche',                      
        'Low Visibility'                    
    ]
}
df = pd.DataFrame(data)
score_map = {
    'High (Anticipated Anti-incumbency)': 0.3,
    'Strong National Presence': 0.9,
    'Verified Dev. Projects': 0.8,
    'Traditional Loyalists': 0.7,
    'Split Support': 0.5,
    'Neutral/Negative': 0.4,
    'N/A': 0.0,
    'Regional Powerhouse': 0.7,
    'High Social Activism': 0.6,
    'Youth/Urban Appeal': 0.8,
    'Solidified Block': 0.9,
    'Highly Positive': 0.9,
    'Weak / Local Only': 0.3,
    'Limited Record': 0.2,
    'Hyper-Local Community': 0.6,
    'Minority Niche': 0.4,
    'Low Visibility': 0.2
}
numeric_df = df.copy()
for col in ['Candidate A (Incumbent)', 'Candidate B (Challenger)', 'Candidate C (Independent)']:
    numeric_df[col] = numeric_df[col].map(score_map)
weights = pd.Series({
    'Incumbency Effect': 0.25,
    'Party Strength': 0.20,
    'Past Work (OSINT)': 0.15,
    'Personal Base': 0.15,
    'Religious/Caste Base': 0.15,
    'Digital Sentiment': 0.10
})
weighted_matrix = numeric_df.copy()
for col in ['Candidate A (Incumbent)', 'Candidate B (Challenger)', 'Candidate C (Independent)']:
    weighted_matrix[col] = numeric_df[col] * weights.values
print("Candidate Comparison Matrix (with scores):\n")
print(df.to_string(index=False))
print("\nWeighted Score Matrix:\n")
print(weighted_matrix[['Matrix Factor', 'Candidate A (Incumbent)', 'Candidate B (Challenger)', 'Candidate C (Independent)']].round(3).to_string(index=False))
totals = weighted_matrix[['Candidate A (Incumbent)', 'Candidate B (Challenger)', 'Candidate C (Independent)']].sum()
pow_scores = (totals / totals.sum()).round(3) * 100  

print("\nProbability of Win (PoW) Forecast:")
for candidate, score in pow_scores.items():
    print(f"{candidate}: {score}%")
print("\nStrategic Gaps:")
print("1. Candidate B leads strongly in Digital Sentiment and Religious/Caste Base")
print("2. Candidate A has strong Party Strength but suffers from Anti-incumbency")
print("3. Candidate C is weak across most factors (lowest PoW)")
print("4. while Candidate A's incumbency is a double-edged sword. Candidate C remains a long shot.")