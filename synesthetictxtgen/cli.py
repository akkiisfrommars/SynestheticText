import argparse
import json

from synesthetictxtgen.config import load_config, save_config, DEFAULT_CONFIG_PATH
from synesthetictxtgen.core import generate_sensory_description, get_available_concepts
from synesthetictxtgen.utils import parse_config_data, export_to_json

def add_mapping(config_data, source_sense, target_sense, mapping_str):
    if "mappings" not in config_data:
        config_data["mappings"] = []
    
    mapping_dict = json.loads(mapping_str)
    new_mapping = {
        "source_sense": source_sense,
        "target_sense": target_sense,
        "mapping": mapping_dict
    }
    config_data["mappings"].append(new_mapping)
    return config_data

def add_concept(config_data, concept_name, associated_senses_str):
    if "abstract_concepts" not in config_data:
        config_data["abstract_concepts"] = {}
    
    associated_senses = [s.strip() for s in associated_senses_str.split(',')]
    config_data["abstract_concepts"][concept_name] = associated_senses
    return config_data

def main():
    parser = argparse.ArgumentParser(description="Synesthetic Text Generator")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Generate command
    parser_generate = subparsers.add_parser("generate", help="Generate a sensory description for a concept")
    parser_generate.add_argument("concept", help="The abstract concept to describe")
    parser_generate.add_argument("--config", default=DEFAULT_CONFIG_PATH, help="Path to the configuration file")

    # Add mapping command
    parser_add_mapping = subparsers.add_parser("add-mapping", help="Add a new sensory mapping")
    parser_add_mapping.add_argument("source_sense", help="The source sense (e.g., color)")
    parser_add_mapping.add_argument("target_sense", help="The target sense (e.g., sound)")
    parser_add_mapping.add_argument("mapping", help="JSON string representing the mapping (e.g., '{\"red\": \"loud\", \"blue\": \"soft\"}')")
    parser_add_mapping.add_argument("--config", default=DEFAULT_CONFIG_PATH, help="Path to the configuration file")

    # Add concept command
    parser_add_concept = subparsers.add_parser("add-concept", help="Add a new abstract concept")
    parser_add_concept.add_argument("name", help="The name of the abstract concept")
    parser_add_concept.add_argument("senses", help="Comma-separated list of associated senses (e.g., color,texture)")
    parser_add_concept.add_argument("--config", default=DEFAULT_CONFIG_PATH, help="Path to the configuration file")

    # List concepts command
    parser_list_concepts = subparsers.add_parser("list-concepts", help="List all available abstract concepts")
    parser_list_concepts.add_argument("--config", default=DEFAULT_CONFIG_PATH, help="Path to the configuration file")

    # Export command
    parser_export = subparsers.add_parser("export", help="Export the current configuration to a JSON file")
    parser_export.add_argument("output_file", help="The file to export the configuration to")
    parser_export.add_argument("--config", default=DEFAULT_CONFIG_PATH, help="Path to the configuration file")

    args = parser.parse_args()

    if args.command == "generate":
        config_data = load_config(args.config)
        config = parse_config_data(config_data)
        if args.concept not in config.abstract_concepts:
            print(f"Error: Concept '{args.concept}' not found in configuration.")
            return
        description = generate_sensory_description(args.concept, config)
        print(json.dumps(description, indent=4))

    elif args.command == "add-mapping":
        config_data = load_config(args.config)
        config_data = add_mapping(config_data, args.source_sense, args.target_sense, args.mapping)
        save_config(config_data, args.config)
        print(f"Mapping added successfully to {args.config}.")

    elif args.command == "add-concept":
        config_data = load_config(args.config)
        config_data = add_concept(config_data, args.name, args.senses)
        save_config(config_data, args.config)
        print(f"Concept '{args.name}' added successfully to {args.config}.")

    elif args.command == "list-concepts":
        config_data = load_config(args.config)
        config = parse_config_data(config_data)
        concepts = get_available_concepts(config)
        if concepts:
            print("Available concepts:")
            for concept in concepts:
                print(f"- {concept}")
        else:
            print("No concepts defined yet.")

    elif args.command == "export":
        config_data = load_config(args.config)
        export_to_json(config_data, args.output_file)
        print(f"Configuration exported to {args.output_file}.")

if __name__ == "__main__":
    main()
