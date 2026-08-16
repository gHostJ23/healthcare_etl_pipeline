import uuid
import random
from datetime import datetime, timedelta
import pandas as pd

def generate_relational_mock_data(num_records=500, agent_name="Associate_Mock"):
    """
    Generates 100% relational mock datasets for Five9 and Epic.
    Simulates the workflow where every telephonic dial results in a documented EHR interaction.
    """
    outcomes = [
        "No answer (vm full/busy)", 
        "Left voice mail", 
        "Did not verify", 
        "Requested future call back", 
        "Opt out", 
        "Declined", 
        "Scheduled appointment", 
        "Live transfer", 
        "Scheduled group coaching series"
    ]
    # Weights maintain the 15% enrollment to 3% decline ratio
    weights = [0.25, 0.25, 0.10, 0.15, 0.07, 0.03, 0.08, 0.04, 0.03]
    
    start_date = datetime.now() - timedelta(days=7)
    five9_data = []
    epic_data = []

    for i in range(num_records):
        disposition = random.choices(outcomes, weights=weights)[0]
        call_date = (start_date + timedelta(days=random.randint(0, 6))).strftime("%Y-%m-%d")
        
        # Telephony routing logic
        if disposition in ["No answer (vm full/busy)", "Left voice mail"]:
            duration_sec = random.randint(5, 45)
            call_type = "Outbound"
            enrollment_status = "Not Enrolled"
        else:
            duration_sec = random.randint(60, 1500)
            call_type = random.choices(["Outbound", "Inbound"], weights=[0.85, 0.15])[0]
            
            # Direct mapping from Five9 disposition to Epic enrollment status
            if disposition in ["Scheduled appointment", "Live transfer", "Scheduled group coaching series"]:
                enrollment_status = "Enrolled"
            elif disposition == "Declined":
                enrollment_status = "Declined"
            else:
                enrollment_status = "Not Enrolled"

        # Generate unique patient identifiers
        call_id = str(uuid.uuid4())[:8]
        ahm_number = f"AHM{random.randint(10000000, 99999999)}"
        member_name = f"MockPatient_{uuid.uuid4().hex[:4].upper()}"

        five9_data.append({
            "Call_ID": call_id,
            "Agent_Name": agent_name,
            "Call_Date": call_date,
            "Call_Type": call_type,
            "Disposition": disposition,
            "Call_Duration_Seconds": duration_sec
        })
        
        epic_data.append({
            "Interaction_ID": f"EPIC-{random.randint(10000, 99999)}",
            "AHM_Number": ahm_number,
            "Member_Name": member_name,
            "Interaction_Date": call_date,
            "Program_Type": "Lifestyle and Condition Coaching",
            "Enrollment_Status": enrollment_status,
            # Converts seconds to minutes, ensuring at least 1 minute is logged
            "Engagement_Duration_Minutes": max(1, duration_sec // 60) 
        })

    pd.DataFrame(five9_data).to_csv("mock_five9_export.csv", index=False)
    pd.DataFrame(epic_data).to_csv("mock_epic_export.csv", index=False)

if __name__ == "__main__":
    generate_relational_mock_data()