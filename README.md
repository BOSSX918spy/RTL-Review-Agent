# RTL Review Agent

RTL Review Agent is a browser based application that combines traditional RTL linting with local AI powered analysis for SystemVerilog designs.

The tool uses Verilator to perform lint checks and a locally hosted Qwen model through Ollama to explain findings and suggest fixes.

## Features

* Run SystemVerilog lint analysis using Verilator
* Highlight errors and warnings in a clean interface
* Explain lint findings using a local LLM
* Generate suggested RTL fixes
* Re-run lint checks on corrected RTL
* Fully local workflow with no cloud dependencies

## Tech Stack

* SystemVerilog
* Verilator
* Python
* Streamlit
* Ollama
* Qwen3

## Installation

Clone the repository:

```bash
git clone https://github.com/<username>/rtl-review-agent.git
cd rtl-review-agent
```

Create a virtual environment:

```bash
python3 -m venv lint
source lint/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Verilator:

```bash
brew install verilator
```

Install Ollama and pull the model:

```bash
ollama pull qwen3:4b
```

Start the application:

```bash
streamlit run app.py
```

## Architecture

RTL Code

↓

Verilator

↓

Lint Findings

↓

Qwen3 via Ollama

↓

Explanation and Suggested Fixes

## Future Improvements

* Auto-fix verification loop
* RTL diff visualization
* Expanded lint rule knowledge base
* Multi-file project support
* Integration with additional EDA tools

```
```
## Acknowledgement

This project was developed at Chitkara University, Punjab, as part of independent work in the Department of Electronics and Communication Engineering.

The project reflects an effort to explore the intersection of RTL design, verification methodologies, EDA workflows, and AI-assisted engineering tools.
