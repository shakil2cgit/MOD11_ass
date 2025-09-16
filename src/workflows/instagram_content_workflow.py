from crewai import Crew, Task

class InstagramContentWorkflow:
    def __init__(self, research_agent, writer_agent, reviewer_agent, image_prompt_agent):
        self.research_agent = research_agent
        self.writer_agent = writer_agent
        self.reviewer_agent = reviewer_agent
        self.image_prompt_agent = image_prompt_agent

    def execute(self, topic):
        # Define tasks
        research_task = Task(
            description="Gather information about {topic}",
            expected_output="A report with key points and relevant data about {topic}.",
            agent=self.research_agent
        )

        write_task = Task(
            description="Create compelling Instagram captions for {topic} based on the research.",
            expected_output="A short-form and a long-form Instagram caption, complete with relevant hashtags and a call-to-action (CTA).",
            agent=self.writer_agent,
            context=[research_task]
        )

        review_task = Task(
            description="Review the drafted Instagram captions for clarity, grammar, tone, and engagement. Ensure the content is accurate based on the research.",
            expected_output="The final, polished Instagram captions (short and long form), hashtags, and CTA, with any necessary revisions.",
            agent=self.reviewer_agent,
            context=[write_task]
        )

        image_prompt_task = Task(
            description="Generate 2-3 detailed and engaging image prompts for the topic '{topic}' based on the final reviewed content.",
            expected_output="A list of 2-3 distinct, detailed, and creative image prompts suitable for a text-to-image generation API.",
            agent=self.image_prompt_agent,
            context=[review_task]
        )

        # Create crew
        crew = Crew(
            agents=[self.research_agent, self.writer_agent, self.reviewer_agent, self.image_prompt_agent],
            tasks=[research_task, write_task, review_task, image_prompt_task],
            verbose=2
        )

        # Execute workflow
        result = crew.kickoff(inputs={"topic": topic})
        return result