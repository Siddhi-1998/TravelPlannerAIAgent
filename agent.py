from dotenv import load_dotenv
load_dotenv()
from google.adk.agents import Agent
from google.adk.tools import google_search
from google.adk.agents.sequential_agent import SequentialAgent



travel_research_agent=Agent(
    name="TravelResearchAgent", 
    model="gemini-2.0-flash",       
    tools=[google_search],
    description="An agent that researches for the travelling",
    instruction="""
     You are travel agent who will research as follows
    -Travel plans available according to the current weather
    -Type of people involved for the travelling
    -Travelling budget
    -suggest the place as per the type of people travelling
    -provide the summary that will be helpful for the people to travel
    -travelling option to get there like train, plane
    -hotels nearby the places
    -number of days travelling
    """,
    output_key="travel_researcher",
)


trave_discounts_agent=Agent(
     model="gemini-2.0-flash",
    name="TravelDiscountAgent",   
     tools=[google_search],
    description="An agent that show the discount available for the hotels and places where travelling ",
    instruction="""
            You are an travel agent who will Create an iternary as per the resrach done by travel_researcher
            as professional travel agent for the places suggested
            -Start with the title place name
            -travelling option to get there
            -total budget required 
            -Near by places to explore
""",
output_key="TravelDiscountAgent",

)


travel_planner_agent=Agent(
     model="gemini-2.0-flash",
    name="TravelPlannerAgent",   
    description="An agent that creates travel iternary with the given description with places and budget",
    instruction="""
            You are an travel agent who will Create an iternary as per the resrach done by travel_researcher and TravelDiscountAgent
            as professional travel agent for the places suggested format as follows
            **Tour Name:= Name of the Place
            **Transportation:= travelling option to get to that place
            **Accommodation:=Hotels in the nearby places
            **Offers:= Discount and offers available for the travel for hotel or in Transportation
            **Budget:= total budget required with offers
           **Nearby Places to Explore:=Nearby Places to Explore with how far that from the places we are checking for in KM
            
""",
output_key="FinalIternary",
)

root_agent=SequentialAgent(
    name="Travel_Planner_System",
    description="A simple agent that research, creates an iternary to travel",
    sub_agents=[travel_planner_agent]
)