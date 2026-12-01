
import uuid
from langgraph.types import Command
from graph import graph

thread_id = str(uuid.uuid4())

config = {
    "configurable": {
        "thread_id": thread_id
    }
}

print("Welcome to Sweet Crumbs Bakery!")

message = input("\nEnter customer order: ")

try:
    result = graph.invoke(
        {"message": message},
        config=config
    )

    if "__interrupt__" in result:
        for interruption in result["__interrupt__"]:
            print("\nOwner Approval Required:")
            print(interruption.value)

        answer = input("\nApprove this order? (yes/no): ").strip().lower()

        result = graph.invoke(
            Command(resume=answer),
            config=config
        )

    print("\nFinal Response:")
    print(result["reply"])

except ValueError as e:
    print("\nOrder Error:")
    print(e)
