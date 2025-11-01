# main.py
import os
from crewai import Crew, Process
from agents import PerformanceAgents
from tasks import PerformanceTasks
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI  # Import the Gemini model

# Load environment variables (e.g., GOOGLE_API_KEY)
load_dotenv()

# --- 1. Initialize the Gemini LLM ---
# Create an instance of the Gemini model
# Make sure to set your GOOGLE_API_KEY in the .env file
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",  # Using gemini-1.5-flash for better rate limits
    verbose=True,
    temperature=0.5
)

# --- 2. Initialize Agents and Tasks ---
agents = PerformanceAgents()
tasks = PerformanceTasks()

# Create the agents, passing the LLM to each
analyst_agent = agents.make_analyst_agent(llm=llm)
strategist_agent = agents.make_strategist_agent(llm=llm)

# Read the performance log data
with open('data/performance_log.csv', 'r') as f:
    log_data = f.read()

# Create the tasks
analysis_task = tasks.analyze_data_task(analyst_agent, log_data)
report_task = tasks.generate_report_task(strategist_agent)

# --- 3. Assemble and Run the Crew ---
crew = Crew(
    agents=[analyst_agent, strategist_agent],
    tasks=[analysis_task, report_task],
    process=Process.sequential,
    verbose=2
)

# Create output directory if it doesn't exist
os.makedirs('output', exist_ok=True)

# Kick off the crew's work
print("Starting crew execution...")
result = crew.kickoff()

# --- 4. Save and Print the Results ---
print("\n\n########################")
print("## Crew Execution Finished!")
print("########################\n")
print("Final Report:")
print(result)

# Save the report to a file
with open('output/optimization_report.md', 'w') as f:
    f.write(result)

print("\n--- The final report has been saved to output/optimization_report.md ---")
