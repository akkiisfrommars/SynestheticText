from dataclasses import dataclass, field
from typing import Dict, List

@dataclass
class SensoryMapping:
    source_sense: str
    target_sense: str
    mapping: Dict[str, str]

@dataclass
class SynestheticConfig:
    mappings: List[SensoryMapping] = field(default_factory=list)
    abstract_concepts: Dict[str, List[str]] = field(default_factory=dict)
