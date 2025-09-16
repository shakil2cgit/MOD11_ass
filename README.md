# README for Crew AI Instagram Content Generator

## Project Overview

The Crew AI Instagram Content Generator is a multi-agent system designed to collaboratively produce engaging Instagram-ready content. The project utilizes a set of specialized agents that work together to research, write, review, and generate image prompts for various topics.

## Project Structure

```
crew-ai-instagram-content-generator
├── src
│   ├── agents
│   │   ├── research_agent.py       # Responsible for gathering information about a given topic.
│   │   ├── writer_agent.py         # Creates compelling Instagram captions and hashtags.
│   │   ├── reviewer_agent.py       # Reviews and edits content for clarity and engagement.
│   │   └── image_prompt_agent.py   # Generates image prompts for text-to-image APIs.
│   ├── workflows
│   │   └── instagram_content_workflow.py  # Orchestrates the workflow of the agents.
│   ├── utils
│   │   └── api_clients.py          # Utility functions for interacting with external APIs.
│   └── main.py                     # Entry point for the application.
├── .env.example                     # Example of environment variables needed for the project.
├── requirements.txt                 # Lists the dependencies required for the project.
├── README.md                        # Documentation for the project.
└── crewai_config.yaml              # Configuration settings for the crewAI framework.
```

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/crew-ai-instagram-content-generator.git
   cd crew-ai-instagram-content-generator
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   - Copy `.env.example` to `.env` and fill in the necessary API keys and configuration settings.

## Usage

To run the application, execute the following command:
```
python src/main.py
```

## Agents

- **Research Agent**: Gathers information and key points about the specified topic.
- **Writer Agent**: Generates short-form and long-form Instagram captions, including hashtags and calls to action.
- **Reviewer Agent**: Edits the content for clarity, grammar, tone, and engagement.
- **Image Prompt Agent**: Creates detailed prompts for image generation to be sent to a text-to-image API.

## Workflows

The workflow orchestrates the collaboration between the agents in the following sequence:
1. Research Agent collects key points.
2. Writer Agent drafts the Instagram post.
3. Reviewer Agent edits and approves the content.
4. Image Prompt Agent generates prompts for image creation.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.