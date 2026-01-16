from crewai import Agent, Task, Crew, LLM
from crewai_tools import SerperDevTool
import streamlit as st 
from dotenv import load_dotenv

load_dotenv()

#Streamlit page config

st.set_page_config(page_title = "Content Researcher & Writer", page_icon = "🧑‍💻", layout = "wide")

# Title and description
st.title("🧑‍💻 Content Researcher & Writer, powered by AgenticAI")
st.markdown("Generate blog posts about any topic using a team of AI agents specialized in research and content writing.")

# Sidebar 
with st.sidebar:
        st.header("Content Settings")

        #Make the text input take up more pace
        topic = st.text_area("Enter the topic you want the blog post to be about:", 
                             value="Medical Industry using Generative AI", 
                             height=100
                             placeholder="Enter the topic"
                             )
        # Add more sidebar controls if needed
        st.markdown("### LLM Settings")
        temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.7, step=0.1)

        # Add some spacing
        st.markdown("---")

        # Make the generate button more easily accesible in the sidebar 

        generate_button = st.button("Generate Content", type ="primary", use_container_width=True)

        # Add some step by step instructions
        with st.expander("Instructions on How to use"):
            st.markdown("""
            1. Enter the topic you want the blog post to be about in the text area above.
            2. Adjust the LLM temperature slider to control the creativity of the output.
            3. Click the 'Generate Content' button to start the content generation process.
            4. Wait for the agents to research and write the blog post.
            5. Review the generated content displayed on the main page.
            """)

def generate_content(topic):
    llm - LLM(model="gpt-4o")

    search_tool = SerperDevTool(n_results=10)

# Agent 1 
    senior_research_analyst = Agent(
        role = "Senior Research Analyst",
        goal = f"Research, analyze, and synthesize comprehensive information on {topic} from reliable web sources",
        backstory = "You're an expert research analyst with a deep understanding of the medical industry and generative AI."
                "You excel at finding, analyzing, and synthesizing information from"
                "across the internet using search tools. You're skilled at"
                "distinguishing reliable sources from unreliable ones,"
                "fact-checking, cross-referencing information, and "
                "identifying key patterns and insights. You provide "
                "well-organized research briefs with proper citations"
                "and source verification. Your analysis includes both"
                "raw data and interpreted insights, making comlex"
                "infoormation accessible and actionable",
    allow_delegation = False,
    verbose = True, 
    tools = [search_tool],
    llm = llm
    )

# Agent 2 - Content writer 

    content_writer = Agent(
        role = "Content Writer",
        goal = f"Create a comprehensive, well-structured report on {topic} based on the research provided by the Senior Research Analyst",
        backstory = "You're a skilled content writer with expertise in the medical industry and generative AI."
                "You work closely with the Senior Research Analyst."
                "You excel at transforming complex research findings into clear,"
                "engaging, and informative content. You have a knack for"
                "structuring reports logically, ensuring a smooth flow of"
                "information. Your writing is accessible to a broad audience,"
                "while still being detailed and accurate. You pay close"
                "attention to citations and ensure that all information is"
                "properly attributed to its sources. Your reports are"
                "professionally formatted and visually appealing.",
        allow_delegation = False,
        verbose = True,
        llm = llm
    )

# Define the tasks 

    research_task = Task(
        name = "Research Task",
        description = ("""
                  1. Conduct thorough research on {topic} using reliable web sources. Include:
                  - Recent developments and news
                  - Key industry trends and innoovations
                  - Expert opinions and analyses
                  - Statistical data and market insights
                  2. Evaluate source credibility and fact-check information
                  3. Organize findings into a structured research brief
                  4. Compile findings into a detailed research brief with citations.
                  """),
        agent = senior_research_analyst,
        expected_output = """A detailed research report containing:
                        - An executive summary
                        - Key findings and insights
                        - Clear categorization of main themes and patterns
                        - Data visualizations (charts, graphs)
                        - Proper citations and references
                        Please format with clear selections and bullet points for easy references
                        """
    )

# Content Writing Task

    content_writing_task = Task(
        description = ( """Using the research brief provided by the Senior Research Analyst, create a comprehensive blog post on {topic} that:
                   1. Transform technical information into accesible content
                   2. Maintains all factual accuracy and citations from the research
                   3. Includes:
                     - An engaging introduction
                     - Well-structured body sections
                     - A concise conclusion summarizing key points
                   4. Preserves all citations and references from the research brief in [Source: URL] format
                   5. Includes a References section at the end
        """),
        expected_output = """A polished and interesting blog post markdown format that:
                    - Engages readers while maintaining accuracy
                    - Contains properly sturctured sections
                    - Includes Inline citations hyperlinked to the original source url 
                    - Presents information in an accesible yet informative way
                    - Follows proper markdown formatting, use H1 for the title and H3 for the sub sections""",
        agent = content_writer                    

    )
    crew = Crew(
        agents = [senior_research_analyst, content_writer],
        tasks = [research_task, content_writing_task],
        verbose = True
    )
    return crew.kickoff(inputs={"topic": topic})

if generate_button:
    with st.spinner("Generating content, please wait..."):
        try:
            result = generate_content(topic)
            st.markdown("### Generated Content")
            st.markedown(result)
    
            st.download_button(
                 label = "Download Content",
                 data = result.raw,
                 file_name=f"{topic.lower().replace(' ' , '_')}_article.md",
                 mime="text/markdown"

            )
        except Exception as e:
            st.error(f"An error occurred during content generation: {e}")

st.markedown("---")
st.markdown("Built with love")               
    # Display the results in an organized manner
    # st.header("Generated Blog Post")
    # blog_post = result.get_task_output("Content Writing Task")
    # st.markdown(blog_post)