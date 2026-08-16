import pandas as pd

def generate_weekly_report(five9_file="mock_five9_export.csv", epic_file="mock_epic_export.csv"):
    """
    Aggregates telephonic routing logs and EHR interaction notes into a weekly KPI summary.
    Includes relational KPI tracking via AHM patient identifiers.
    """
    try:
        five9_df = pd.read_csv(five9_file)
        epic_df = pd.read_csv(epic_file)
        
        # --- Calculate Telephony KPIs ---
        total_dials = len(five9_df)
        outbound_dials = len(five9_df[five9_df['Call_Type'] == 'Outbound'])
        
        # --- Calculate Clinical Engagement KPIs ---
        total_engagements = len(epic_df)
        unique_members = epic_df['AHM_Number'].nunique()
        avg_engagement_duration = epic_df['Engagement_Duration_Minutes'].mean()
        
        # --- Calculate Enrollment Conversions ---
        successful_enrollments = len(epic_df[epic_df['Enrollment_Status'] == 'Enrolled'])
        declined_enrollments = len(epic_df[epic_df['Enrollment_Status'] == 'Declined'])
        
        conversion_rate = (successful_enrollments / outbound_dials) * 100 if outbound_dials > 0 else 0
        decline_ratio = (declined_enrollments / successful_enrollments) * 100 if successful_enrollments > 0 else 0

        report_lines = [
            "Weekly Productivity Summary Report",
            "Target Audience: Member Engagement Team Lead",
            "Program: Lifestyle and Condition Coaching",
            "",
            "Telephony Metrics (Five9):",
            f"Total System Dials: {total_dials}",
            f"Total Outbound Dials: {outbound_dials}",
            "",
            "Engagement Metrics (Epic):",
            f"Total EHR Interactions Logged: {total_engagements}",
            f"Unique Members Documented: {unique_members}",
            f"Average Engagement Duration: {avg_engagement_duration:.2f} minutes",
            "",
            "Enrollment Metrics:",
            f"Successful Enrollments: {successful_enrollments}",
            f"Declined Enrollments: {declined_enrollments}",
            f"Decline to Enrollment Ratio: {decline_ratio:.1f}% (Target: ~20.0%)",
            f"Overall Conversion Rate: {conversion_rate:.2f}%"
        ]
        
        output_filename = "weekly_productivity_report.txt"
        with open(output_filename, "w") as file:
            file.write("\n".join(report_lines))
            
    except FileNotFoundError as e:
        print(f"Error: Missing required file. {e}")
    except KeyError as e:
        print(f"Error: Column mapping issue. {e}")
    except Exception as e:
        print(f"Execution failed: {e}")

if __name__ == "__main__":
    generate_weekly_report()