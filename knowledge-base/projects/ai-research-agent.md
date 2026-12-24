# AI Research Agent

An AI agent that takes a research question, decides which tools to use, and writes a structured report. It runs as a Streamlit web app.

## How it works

The agent follows the ReAct pattern (Reason and Act). It has no fixed list of steps. In a loop, the model either asks for a tool or gives its final answer:

1. The user asks a research question.
2. The model chooses a tool and the input for it.
3. The app runs the tool and sends the result back to the model.
4. The model decides whether it needs more information.
5. When it has enough, it writes the report.

The loop is written directly with the OpenAI API's function calling, without an agent framework.

## Tools the agent can use

- Web search, using DuckDuckGo, for current information
- Wikipedia, for background information
- A calculator, for arithmetic

The system prompt tells the agent to use at least two tools before its final answer.

## Limits and visibility

- The loop stops after 5 rounds, which prevents endless loops and controls API cost.
- Every tool call and a preview of its result are shown on the page while the agent works.
- The last 6 chat messages are sent with each question, so follow-up questions work.
- If a tool fails, the error text goes back to the model instead of crashing the app.

## Tools and libraries

Python, OpenAI API with function calling (GPT-6 Luna), DuckDuckGo search, the Wikipedia library and Streamlit.
