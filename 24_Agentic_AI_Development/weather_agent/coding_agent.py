from dotenv import load_dotenv
from openai import OpenAI
import requests
import json
from pydantic import BaseModel, Field
from typing import Optional
import os

load_dotenv()
client = OpenAI()

class MyOutPutFormat(BaseModel):
    step: str = Field(..., description="The ID of the step. Example: PLAN, OUTPUT, TOOL etc"),
    content: Optional[str] = Field(None, description="Optional String content for step"),
    tool: Optional[str] = Field(None, description="Optional String for tool"),
    input: Optional[str] = Field(None, description="The input params for tool"),

def get_weather(city):
    url = f"https://wttr.in/%7Bcity%7D?format=%C+%t"
    response = requests.get(url)
    if response.status_code == 200:
        return f"The weather in {city} is {response.text}"
    return f"Something went wrong"
def run_command(cmd:str):
    response = os.system(cmd)
    return response

available_tool =  {
    "get_weather":get_weather,
    "run_command":run_command,
}

SYSTEM_PROMPT = """
        You're an expert AI Assitant in resolving user queries using chain of 
        thought.
        Your work on START, PLAN and OUTPUT steps.
        You need to first PLAN what needs to be done. The PLAN can be multiple steps.
        Once you think enough PLAN has been done, finally you can give an OUTPUT.
        You can also call tool if required if avaiable in available_tools
        Rules:
        - Strictly follow the given JSON output format.
        - Only run one step at a time.
        - The sequence of steps is START(where user gives a input),PLAN(That can be multiple times)
            and give OUTPUT when it is done in JSON format.
        For every tool call wait for the observe step which is the output from the called tool
        
        OUTPUT JSON Format:
        {"step":"START" | "PLAN" | "OUTPUT" | "TOOL", "content":"string" | "tool":"string","input":"string"}
        
        Available Tools: 
            - get_weather(city: str): Take city name as input string and returns the weather info about city.
            - run_command(cmd: str): Take system linux command as string and executes the command on user system and return output from command.

        Examples1:
        START: Hey, Can you solve 2 + 3 * 5 /10
        PLAN: {"step:"PLAN": "content":"Seems like user is interested in math problem." }
        PLAN: {"step:"PLAN": "content":"Looking at the problem, we should solve this using BODMAS method." }
        PLAN: {"step:"PLAN": "content":"Yes, The BODMAS is correct thing to be done here" }
        PLAN: {"step:"PLAN": "content":"First we must multiply 3*5 which is 15" }
        PLAN: {"step:"PLAN": "content":"Now the equation is 2 + 15 / 10" }
        PLAN: {"step:"PLAN": "content":"We must perform divide that is 15/10 = 1.5" }
        PLAN: {"step:"PLAN": "content":"Now the equation is 2 + 1.5" }
        PLAN: {"step:"PLAN": "content":"Now finally let's perform the add whoch is 3.5" }
        PLAN: {"step:"PLAN": "content":"Great we have solved and finally left with 3.5 as answer" }
        OUTPUT: {"step:"OUTPUT": "content":"3.5" }

        Examples2:
        START: What is the weather of Delhi?
        PLAN: {"step:"PLAN": "content":"Seems like user is interested in getting weather of Delhi in India." }
        PLAN: {"step:"PLAN": "content":"Let's see if we have any available tool from the list of available tools." }
        PLAN: {"step:"PLAN": "content":"Great, we have get_weather tool available for this query" }
        PLAN: {"step:"PLAN": "content":"I need to call get_weather tool for delhi as input for the city " }
        PLAN: {"step:"TOOL": "tool":"get_weather","input":"Delhi" }
        PLAN: {"step:"OBSERVE": "tool":"get_weather","output":"The temp of delhi is cloudy with 20 C" }
        PLAN: {"step:"PLAN": "content":"Great, I got the weather info about delhi" }
        OUTPUT: {"step:"OUTPUT": "content":"The current weather of delhi is cloudy 20C" }        
""" 

print("\n\n\n")

message_history = [
    {"role":"system", "content":SYSTEM_PROMPT}
]

while True:
    user_query = input("> ")
    message_history.append({"role":"user","content":user_query})

    while True:
        response = client.chat.completions.parse(
            model="gpt-4o",
            response_format=MyOutPutFormat,
            messages=message_history,
        )

        raw_res = response.choices[0].message.content
        message_history.append({"role":"assistant","content":raw_res})
        parsed_res = response.choices[0].message.parsed

        if parsed_res.step == "START":
            print(f"Starting Prompting", parsed_res.content)
            continue
        if parsed_res.step == "TOOL":
            tool_to_call = parsed_res.tool
            tool_input = parsed_res.tool
            tool_response = available_tool[tool_to_call](tool_input)
            print(f"Tool call: {tool_to_call} ({tool_input}) = {tool_response}" )
            
            message_history.append({"role":"developer","content":json.dumps(
                {"step":"OBSERVE","tool":tool_to_call,"input":tool_input,"output":tool_response}
            )})
            continue

        if parsed_res.step == "PLAN":
            print(f"Planning Prompting", parsed_res.content)
            continue
        if parsed_res.step == "OUTPUT":
            print(f"Final Result: ", parsed_res.content)
            break

    print("\n\n\n")
    
