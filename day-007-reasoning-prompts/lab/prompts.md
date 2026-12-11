CoT: "A train leaves at 2 PM at 60 km/h. How far by 4:30 PM? Think step by step."
Step1: difference in time is 2.5 hrs
Step2: 2.5 * 60 = 150km

ReAct style: "You can use get_weather(city). Answer in the format Thought, Action, Observation, Answer: should I carry an umbrella in Delhi today?" The model will stop at Action since it has no real tool.

Think: I need the weather of a city
Action: get_weather("Delhi")
Observation: Rain, 22 C