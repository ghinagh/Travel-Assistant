from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class TravelAssistant():
    """TravelAssistant crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def flight_checker(self) -> Agent:
        return Agent(
            config=self.agents_config['flight_checker'],  # type: ignore[index]
            verbose=True
        )

    @agent
    def hotel_suggester(self) -> Agent:
        return Agent(
            config=self.agents_config['hotel_suggester'],  # type: ignore[index]
            verbose=True
        )

    @agent
    def tour_guide(self) -> Agent:
        return Agent(
            config=self.agents_config['tour_guide'],  # type: ignore[index]
            verbose=True
        )

    @agent
    def travel_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config['travel_advisor'],  # type: ignore[index]
            verbose=True
        )

    @task
    def flight_check_task(self) -> Task:
        return Task(
            config=self.tasks_config['flight_check_task'],  
            output_file="flights.md",  
        )

    @task
    def hotel_suggestion_task(self) -> Task:
        return Task(
            config=self.tasks_config['hotel_suggestion_task'],  
            output_file="hotels.md",

        )

    @task
    def tour_recommendation_task(self) -> Task:
        return Task(
            config=self.tasks_config['tour_recommendation_task'], 
            output_file="tours.md", 
        )

    @task
    def travel_advice_task(self) -> Task:
        return Task(
            config=self.tasks_config['travel_advice_task'],  
           
        )

    @crew
    def crew(self) -> Crew:
        """Creates the TravelAssistant crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
