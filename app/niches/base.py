from dataclasses import dataclass
from typing import List, Dict


@dataclass
class NicheConfig:
    name: str
    search_terms: List[str]
    locations: List[str]
    sources: List[str]
    cta_words: List[str]
    important_pages: List[str]
    issue_weights: Dict[str, int]
    pitch_focus: str