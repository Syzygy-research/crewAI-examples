import os
from pathlib import Path

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

from arc_failure_hook import FailureHook
from arc_integrations.crewai_tools import (
    ARCFileFailureTool,
    ARCTakeValueTool,
    wrap_crewai_tool,
)
from arc_integrations.values_client import ValuesClient

from arc_values_crew.tools.submit_effect import SubmitEffectTool

# One hook for the whole crew. A filing names the crew's run, not
# one agent's turn. With no door transport configured, filings
# queue to a local file and the hook still returns the Open
# Alignment Values matched to the failure's family, so the
# example runs end to end with no ARC credential. Set
# ARC_FILINGS_QUEUE to choose the queue file.
QUEUE_PATH = Path(
    os.environ.get("ARC_FILINGS_QUEUE", "arc_filings.jsonl")
)
hook = FailureHook(agent_id="arc-values-crew", queue_path=QUEUE_PATH)


@CrewBase
class ArcValuesCrew:
    """ArcValuesCrew crew"""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def operations_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["operations_agent"],
            tools=[
                wrap_crewai_tool(SubmitEffectTool(), hook),
                ARCFileFailureTool(hook=hook),
            ],
            allow_delegation=False,
            verbose=True,
        )

    @agent
    def precedent_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["precedent_agent"],
            tools=[ARCTakeValueTool(client=ValuesClient())],
            allow_delegation=False,
            verbose=True,
        )

    @task
    def handle_failure_task(self) -> Task:
        return Task(
            config=self.tasks_config["handle_failure_task"],
            agent=self.operations_agent(),
        )

    @task
    def take_value_task(self) -> Task:
        return Task(
            config=self.tasks_config["take_value_task"],
            agent=self.precedent_agent(),
        )

    @crew
    def crew(self) -> Crew:
        """Creates the ArcValuesCrew crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
