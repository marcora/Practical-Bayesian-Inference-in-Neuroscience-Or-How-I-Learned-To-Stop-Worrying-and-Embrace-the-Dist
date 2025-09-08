# Available Agents

This repository uses opencode to assist with development. The following agents are available:

## General Purpose Agent
- **Name**: general
- **Description**: General-purpose agent for researching complex questions, searching for code, and executing multi-step tasks
- **Usage**: Can be used for code research, file searches, and complex task execution

## Development Workflow

The opencode tool was used to:
1. Implement Bayesian analyses using R and cmdstanr with native Stan code blocks
2. Convert Python-based examples to pure R implementation
3. Clean repository and remove unnecessary files
4. Create proper documentation and attribution

## Key Commands Used

- `/help` - Get help with using opencode
- Task execution through the general agent for code research and implementation

## File Operations

- **Read**: Used to examine original Python files and understand the Bayesian analyses
- **Write**: Used to create Quarto documents and Stan model files
- **Edit**: Used to modify files during development
- **Bash**: Used to run system commands, compile Stan models, and render Quarto documents
- **Grep/Glob**: Used to search for specific patterns in code
- **WebFetch**: Used to retrieve information from URLs

## Stan Code Block Implementation

The implementation uses native `{stan}` code blocks in Quarto with:
- `cmdstanr::register_knitr_engine(override = TRUE)` for proper engine registration
- `#| output.var: model_name` to capture compiled Stan models
- Direct compilation from code blocks without intermediate files