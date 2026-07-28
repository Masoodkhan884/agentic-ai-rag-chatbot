from typing import TypedDict, List, Dict


class GraphState(TypedDict):

    question: str

    context: str

    retrieved_chunks: List[str]

    scores: List[float]

    metadata: List[Dict]

    answer: str