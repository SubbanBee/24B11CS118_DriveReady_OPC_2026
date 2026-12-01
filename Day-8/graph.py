
from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from tools import llm, MENU, save_order


class Order(BaseModel):
    name: str
    item: Literal["plum cake", "chocolate cake", "cupcake"]
    qty: int = Field(ge=1)
    date: str
    eggless: bool


class BakeryState(TypedDict):
    message: str
    order: dict
    approved: bool
    reply: str


def sales(state: BakeryState):
    message = state["message"].lower()

    if not any(item in message for item in MENU):
        raise ValueError(
            "Sorry, this item is not available on our menu."
        )

    extractor = llm.with_structured_output(Order)

    order = extractor.invoke(
        f"""
        Extract the bakery order from this message:
        {state['message']}

        Only accept these menu items:
        plum cake, chocolate cake, cupcake.

        Do not convert an unsupported item into another item.
        If the date is not provided, ask for clarification.
        """
    )

    order_dict = order.model_dump()
    order_dict["total"] = MENU[order.item] * order.qty

    print("\nSales & Support: Order details extracted.")
    return {"order": order_dict}


def owner_approval(state: BakeryState):
    order = state["order"]

    answer = interrupt({
        "message": "Owner approval required",
        "order": order
    })

    return {"approved": answer.lower() == "yes"}


def operations(state: BakeryState):
    save_order(state["order"])

    return {
        "reply": (
            f"Order confirmed! {state['order']['qty']} "
            f"x {state['order']['item']} for Rs. "
            f"{state['order']['total']}."
        )
    }


def decline(state: BakeryState):
    return {
        "reply": "Order was not approved. Nothing has been saved."
    }


def approval_route(state: BakeryState):
    return "operations" if state["approved"] else "decline"


builder = StateGraph(BakeryState)

builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "sales")
builder.add_edge("sales", "owner_approval")

builder.add_conditional_edges(
    "owner_approval",
    approval_route,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

builder.add_edge("operations", END)
builder.add_edge("decline", END)

memory = InMemorySaver()

graph = builder.compile(checkpointer=memory)
