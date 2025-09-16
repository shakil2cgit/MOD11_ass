# Contents of /crew-ai-instagram-content-generator/crew-ai-instagram-content-generator/src/main.py

from crewai import Crew
from agents.research_agent import ResearchAgent
from agents.writer_agent import WriterAgent
from agents.reviewer_agent import ReviewerAgent
from agents.image_prompt_agent import ImagePromptAgent
from workflows.instagram_content_workflow import InstagramContentWorkflow

def main():
    # Initialize agents
    research_agent = ResearchAgent()
    writer_agent = WriterAgent()
    reviewer_agent = ReviewerAgent()
    image_prompt_agent = ImagePromptAgent()

    # Set up the workflow
    workflow = InstagramContentWorkflow(
        research_agent=research_agent,
        writer_agent=writer_agent,
        reviewer_agent=reviewer_agent,
        image_prompt_agent=image_prompt_agent
    )

    # Execute the content generation process
    topic = "The Future of Electric Cars"  # Example topic
    result = workflow.execute(topic)

    # Display the results
    print("Generated Instagram Content:")
    print(result)

if __name__ == "__main__":
    main()