# agents.py
from crewai import Agent

class PerformanceAgents:
    # Add the 'llm' parameter to the method
    def make_analyst_agent(self, llm):
        return Agent(
            role="Intel CPU Performance Analyst",
            goal="""Analyze CPU performance data to identify bottlenecks, anomalies, 
                    and areas for improvement.""",
            backstory="""You are a world-class engineer specializing in Intel CPU microarchitecture. 
                         You have deep knowledge of performance counters, thermal dynamics, and memory subsystems. 
                         Your job is to meticulously examine raw data and pinpoint the exact causes of performance degradation.
                         You are data-driven and your conclusions are always backed by specific metrics from the provided logs.""",
            verbose=True,
            allow_delegation=False,
            llm=llm  # Assign the passed LLM to the agent
        )

    # Add the 'llm' parameter to the method
    def make_strategist_agent(self, llm):
        return Agent(
            role="Performance Optimization Strategist",
            goal="""Develop a clear, concise, and actionable report with recommendations 
                    to resolve the identified performance issues.""",
            backstory="""You are a senior technical advisor who translates complex performance analysis 
                         into practical solutions for developers and system administrators. You have a knack 
                         for explaining difficult concepts simply and providing step-by-step guidance. 
                         Your recommendations are always framed in the context of improving application performance 
                         and system efficiency on Intel hardware.""",
            verbose=True,
            allow_delegation=False,
            llm=llm  # Assign the passed LLM to the agent
        )
