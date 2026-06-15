# SynestheticTextGenerator

This Python project generates fictional, multisensory descriptions of abstract concepts. It allows users to define custom cross-modal mappings and then applies these to create evocative text.

## Features

*   Define custom mappings between senses (e.g., color to sound, texture to smell).
*   Generate descriptive text for abstract ideas or emotions.
*   Export generated sensory profiles as JSON.

## Setup

Install the project dependencies using pip:

```bash
pip install -r requirements.txt
```

## Usage

To generate a description, run the `main.py` script with the desired concept and an optional configuration file.

```bash
python main.py generate "happiness" --config config.json
```

## License

This project is MIT licensed.
