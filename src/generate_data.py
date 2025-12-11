import pandas as pd
import numpy as np
import os

def generate_synthetic_data(n_patients=5200):
    np.random.seed(42)
    
    # Patient IDs
    patient_ids = [f'PT-{i:05d}' for i in range(1, n_patients + 1)]
    
    # Demographics
    ages = np.random.randint(18, 75, size=n_patients)
    genders = np.random.choice(['Male', 'Female', 'Non-binary'], size=n_patients, p=[0.6, 0.38, 0.02])
    
    # Treatment Regimens
    regimens = ['Regimen A (Novel)', 'Regimen B (Standard)', 'Regimen C (Comparator)']
    treatment_groups = np.random.choice(regimens, size=n_patients, p=[0.4, 0.4, 0.2])
    
    # Baseline Metrics
    baseline_viral_load = np.random.lognormal(mean=4.5, sigma=1.0, size=n_patients) # copies/mL
    baseline_cd4 = np.random.normal(loc=350, scale=100, size=n_patients) # cells/mm3
    
    # Outcomes (6 months)
    # Efficacy: Viral suppression (<50 copies/mL) depends partly on regimen
    suppression_probs = {'Regimen A (Novel)': 0.92, 'Regimen B (Standard)': 0.88, 'Regimen C (Comparator)': 0.85}
    
    viral_suppression = []
    final_cd4 = []
    
    for i in range(n_patients):
        regimen = treatment_groups[i]
        prob = suppression_probs[regimen]
        suppressed = np.random.choice([True, False], p=[prob, 1-prob])
        viral_suppression.append(suppressed)
        
        # CD4 recovery
        recovery = np.random.normal(loc=150 if suppressed else 50, scale=50)
        final_cd4.append(max(0, baseline_cd4[i] + recovery))
        
    # Safety / Adverse Events
    ae_types = ['None', 'Nausea', 'Headache', 'Rash', 'Insomnia', 'Renal Impairment']
    # Novel regimen might have different AE profile
    ae_probs_A = [0.7, 0.1, 0.1, 0.05, 0.04, 0.01]
    ae_probs_std = [0.6, 0.15, 0.1, 0.05, 0.05, 0.05]
    
    adverse_events = []
    for i in range(n_patients):
        regimen = treatment_groups[i]
        if regimen == 'Regimen A (Novel)':
            ae = np.random.choice(ae_types, p=ae_probs_A)
        else:
            ae = np.random.choice(ae_types, p=ae_probs_std)
        adverse_events.append(ae)

    # Create DataFrame
    df = pd.DataFrame({
        'PatientID': patient_ids,
        'Age': ages,
        'Gender': genders,
        'TreatmentRegimen': treatment_groups,
        'Baseline_ViralLoad': baseline_viral_load,
        'Baseline_CD4': baseline_cd4,
        'ViralSuppression_6Month': viral_suppression,
        'Final_CD4': final_cd4,
        'AdverseEvent': adverse_events
    })
    
    return df

if __name__ == "__main__":
    print("Generating synthetic HIV treatment data...")
    df = generate_synthetic_data()
    
    output_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'hiv_treatment_data.csv')
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    df.to_csv(output_path, index=False)
    print(f"Data saved to {output_path}")
    print(df.head())
