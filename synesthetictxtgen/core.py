import random
from typing import Dict, List

from synesthetictxtgen.models import SynestheticConfig

def generate_sensory_description(concept: str, config: SynestheticConfig) -> Dict[str, str]: 
    """Generates a multisensory description for a given abstract concept."""
    description = {"concept": concept}
    
    for mapping in config.mappings:
        if concept in config.abstract_concepts and mapping.source_sense in config.abstract_concepts[concept]:
            possible_targets = mapping.mapping.get(mapping.source_sense, {})
            if possible_targets:
                chosen_target = random.choice(list(possible_targets.keys()))
                description[mapping.target_sense] = chosen_target
    return description

def get_available_concepts(config: SynestheticConfig) -> List[str]:
    """Returns a list of all defined abstract concepts."""
    return list(config.abstract_concepts.keys())

def get_available_senses(config: SynestheticConfig) -> List[str]:
    """Returns a list of all senses involved in the mappings."""
    senses = set()
    for mapping in config.mappings:
        senses.add(mapping.source_sense)
        senses.add(mapping.target_sense)
    return list(senses)
