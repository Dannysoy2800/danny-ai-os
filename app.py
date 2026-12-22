from typing import TypedDict

from langgraph.graph import END, StateGraph

from ai_providers import ProviderError, get_provider_manager


class State(TypedDict, total=False):
    message: str
    response: str
    provider_error: str


def manager(state: State) -> State:
    print("🧠 Manager:", state["message"])
    try:
        response = get_provider_manager().generate(state["message"])
        return {**state, "response": response}
    except ProviderError as exc:
        # Keep local startup and smoke tests usable before API keys are added.
        print("⚠️ AI provider unavailable:", exc)
        return {**state, "provider_error": str(exc)}


def build_graph():
    builder = StateGraph(State)
    builder.add_node("manager", manager)
    builder.set_entry_point("manager")
    builder.add_edge("manager", END)
    return builder.compile()


graph = build_graph()


def main() -> None:
    graph.invoke({"message": "Hello Danny AI OS!"})


if __name__ == "__main__":
    main()
