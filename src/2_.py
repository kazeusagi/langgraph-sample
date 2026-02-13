import marimo

__generated_with = "0.19.10"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Command

    https://docs.langchain.com/oss/python/langgraph/graph-api#command
    """)
    return


@app.cell
def _():
    from langgraph.graph import StateGraph, START, END
    from langgraph.types import Command
    from typing import TypedDict, Literal


    class State(TypedDict):
        goto_a: bool
        output_value: str


    def node(state: State) -> Command[Literal["node_a", "node_b"]]:
        if state["goto_a"]:
            return Command(goto="node_a")
        return Command(goto="node_b")

    def node_a(state: State):
        return {"output_value": "Node A"}

    def node_b(state: State):
        return {"output_value": "Node B"}


    graph = StateGraph(State)
    graph.add_node(node)
    graph.add_node(node_a)
    graph.add_node(node_b)
    graph.add_edge(START, "node")
    graph.add_edge("node", END)
    graph = graph.compile()
    return State, graph


@app.cell
def _(mo):
    goto_a_switch = mo.ui.switch(label="Goto Node A ?")
    goto_a_switch
    return (goto_a_switch,)


@app.cell
def _(State, goto_a_switch, graph):
    graph.invoke(State(goto_a = goto_a_switch.value))
    return


@app.cell
def _(graph, mo):
    from langchain_core.runnables.graph_mermaid import NodeStyles, CurveStyle

    mermaid_code = graph.get_graph().draw_mermaid(
        curve_style=CurveStyle.BASIS,
        node_colors=NodeStyles(
            default='fill: #332244',
            last='fill-opacity: 0'
        )
    )
    mo.mermaid(mermaid_code)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
