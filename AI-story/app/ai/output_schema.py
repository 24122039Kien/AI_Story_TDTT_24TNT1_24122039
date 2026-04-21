from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class NarrativeOutput:
    narrative: str
    choices: List[str] = field(default_factory=list)
    new_npcs: List[str] = field(default_factory=list)
    quest_hooks: List[str] = field(default_factory=list)


@dataclass
class DirectorOutput:
    current_situation: str
    current_tension: str
    current_objective: str
    unresolved_questions: List[str] = field(default_factory=list)
    possible_quest_title: Optional[str] = None
    possible_quest_summary: Optional[str] = None
    possible_quest_objective: Optional[str] = None
    possible_quest_stakes: Optional[str] = None