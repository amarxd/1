from datetime import datetime

def get_motion_details(tremor_level, bradykinesia, rigidity, 
                       postural_instability, gait_issues, additional_notes):
    motion_data = {
        'Tremor Level': tremor_level,
        'Bradykinesia': bradykinesia,
        'Rigidity': rigidity,
        'Postural Instability': postural_instability,
        'Gait Issues': gait_issues,
        'Additional Notes': additional_notes if additional_notes else 'None',
        'Report Timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    return motion_data
