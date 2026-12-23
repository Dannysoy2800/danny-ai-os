import argparse
from typing import TypedDict

from langgraph.graph import END, StateGraph


class State(TypedDict):
    message: str


def manager(state: State) -> State:
    return state


def build_graph():
    builder = StateGraph(State)
    builder.add_node("manager", manager)
    builder.set_entry_point("manager")
    builder.add_edge("manager", END)
    return builder.compile()


graph = build_graph()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run the Danny AI OS manager workflow."
    )
    parser.add_argument(
        "--message",
        default="Hello Danny AI OS!",
        help="Message to pass through the workflow.",
    )
    args = parser.parse_args()

    result = graph.invoke({"message": args.message})
    print(result["message"])


if __name__ == "__main__":
    main()
