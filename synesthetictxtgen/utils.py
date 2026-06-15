import json
from typing import Dict, List

from synesthetictxtgen.models import SynestheticConfig, SensoryMapping

def parse_config_data(data: Dict) -> SynestheticConfig:
    """Parses raw dictionary data into a SynestheticConfig object."""
    config = SynestheticConfig()
    if "mappings" in data:
        for mapping_data in data["mappings"]:
            mapping = SensoryMapping(
                source_sense=mapping_data["source_sense"],
                target_sense=mapping_data["target_sense"],
                mapping=mapping_data["mapping"]
            )
            config.mappings.append(mapping)
    if "abstract_concepts" in data:
        config.abstract_concepts = data["abstract_concepts"]
    return config

def export_to_json(data: Dict, filename: str):
    """Exports a dictionary to a JSON file."""
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)
