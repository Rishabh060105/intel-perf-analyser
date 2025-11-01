# tasks.py
from crewai import Task

class PerformanceTasks:
    def analyze_data_task(self, agent, log_data):
        return Task(
            description=f"""
                Analyze the provided CPU performance log data to identify key issues.
                Focus on metrics like Thermal Headroom, L3 Cache Misses, and CPU Utilization.
                A Thermal Headroom of 0 or near 0 indicates critical thermal throttling.
                High L3 Cache Misses suggest memory access bottlenecks.
                Sudden drops in CPU utilization followed by high C-State Residency can indicate workload completion or scheduling issues.
                
                Your final output must be a bullet-point summary of the key findings, with specific data points to support each finding.
                
                Log Data:
                ---
                {log_data}
                ---
            """,
            expected_output="""A bullet-point summary of identified performance bottlenecks, 
                               each supported by specific metrics and timestamps from the log data.""",
            agent=agent,
        )

    def generate_report_task(self, agent):
        return Task(
            description="""
                Create a comprehensive technical report based on the performance analysis findings.
                The report should have three sections:
                1.  **Executive Summary**: A brief, high-level overview of the main performance issue(s).
                2.  **Detailed Analysis**: A deeper explanation of each finding from the analysis task.
                3.  **Actionable Recommendations**: A numbered list of concrete steps to mitigate each identified issue. 
                    Suggest potential software (e.g., code optimization, power settings) and hardware (e.g., cooling improvements) solutions.
                
                Frame the recommendations with Intel technologies in mind, such as mentioning BIOS settings or OS power management features relevant to Intel CPUs.
            """,
            expected_output="""A markdown-formatted technical report containing an Executive Summary, 
                               Detailed Analysis, and Actionable Recommendations.""",
            agent=agent,
            output_file="output/optimization_report.md"
        )
