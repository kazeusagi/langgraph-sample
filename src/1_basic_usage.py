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
    ## 基本的な使い方
    """)
    return


@app.cell
def _():
    from langgraph.graph import StateGraph, START, END
    from typing import TypedDict


    class State(TypedDict):
        input_value: str
        output_value: str


    def node(state: State):
        return {"output_value": f"Hello {state['input_value']} !"}


    graph = StateGraph(State)
    graph.add_node(node)
    graph.add_edge(START, "node")
    graph.add_edge("node", END)
    graph = graph.compile()

    graph.invoke(State(input_value="LangGraph"))
    return (graph,)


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
