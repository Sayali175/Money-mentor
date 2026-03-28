from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent

@CrewBase
class MoneyMentor():
    agents: list[BaseAgent]
    tasks: list[Task]

    @agent
    def financial_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config['financial_advisor'],
            verbose=True
        )

    @agent
    def investment_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config['investment_advisor'],
            verbose=True
        )

    @agent
    def tax_expert(self) -> Agent:
        return Agent(
            config=self.agents_config['tax_expert'],
            verbose=True
        )

    @task
    def budget_planning(self) -> Task:
        return Task(config=self.tasks_config['budget_planning'])

    @task
    def investment_planning(self) -> Task:
        return Task(config=self.tasks_config['investment_planning'])

    @task
    def tax_optimization(self) -> Task:
        return Task(
            config=self.tasks_config['tax_optimization'],
            output_file='tax_report.md'
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )