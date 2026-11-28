# Day 6 - Workflows, Planning and LangGraph

## Project: Sweet Crumbs Home Bakery AI Assistant

### Objective
To build an AI-powered bakery assistant using LangGraph that classifies customer messages and routes them to the appropriate agent.

### Technologies Used
- Python
- LangChain
- LangGraph
- Groq LLM
- Pydantic
- Google Colab

### Intents
The assistant classifies customer messages into four intents:

1. **Order** – Helps customers place cake orders.
2. **Menu** – Answers questions about cake names, prices and availability.
3. **Policy** – Handles delivery and bakery policy questions.
4. **Other** – Handles greetings and unrelated messages.

### Workflow
- Classify the customer's message.
- Identify the intent.
- Route the message to the corresponding node.
- Generate a response.
- End the workflow.

### Bakery Information
| Cake | Price |
|---|---:|
| Chocolate Cake | Rs. 650 |
| Plum Cake | Rs. 500 |

Eggless cakes are available.

### Testing
The workflow was tested with four customer messages:
- Cake price enquiry
- Cake order request
- Home delivery enquiry
- Greeting message

All four paths were tested successfully using LangGraph streaming.

### Files
- `Sweet_Crumbs_AI_Day6.ipynb` – Complete notebook with code and outputs.
- `Sweet_Crumbs_AI_Day6.py` – Python source code.
- `README.md` – Project documentation.

### Note
Order confirmation is simulated through the tool response. Orders are not permanently stored in a database or spreadsheet.
