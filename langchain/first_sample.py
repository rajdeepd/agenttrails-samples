from langgraph.prebuilt import create_react_agent

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

agent = create_react_agent(
    model="anthropic:claude-3-7-sonnet-latest",
    tools=[get_weather],
    prompt="You are a helpful assistant"
)

# Run the agent
output = agent.invoke(
    {"messages": [{"role": "user", "content": "what is the weather in sf"}]}
)

messages = output['messages']

for m in messages:
    type_name = type(m).__name__
    if type_name ==  'HumanMessage':
        content =  m.content
    elif type_name == 'AIMessage':
        type_content = type(m.content).__name__
        if type_content == 'str':
            content = m.content
        else:
            content = m.content[0]['text']
    elif type_name == 'ToolMessage':
        content = m.content
    else:
        content = m.content
    print(type_name,": ",content)