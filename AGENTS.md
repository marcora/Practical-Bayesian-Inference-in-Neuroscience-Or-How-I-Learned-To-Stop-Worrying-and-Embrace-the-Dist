# Development Guide for Agentic Coding Agents

## Build/Lint/Test Commands

- `quarto render bayesian_neuroscience_r_stan.qmd` - Render the main Quarto document
- `quarto check` - Verify Quarto installation and dependencies
- `Rscript -e "cmdstanr::check_cmdstan()"` - Check CmdStan installation
- No specific linting or testing framework is currently implemented

## Code Style Guidelines

### R Code Conventions
- Use snake_case for variable and function names
- Use descriptive variable names (e.g., `mod_depth`, `firing_rate`)
- Place spaces around operators (=, +, -, <-, etc.)
- Use 2 spaces for indentation (no tabs)
- Place opening braces on the same line as the function/loop declaration

### Stan Code Conventions
- Use standard Stan variable naming (lowercase with underscores)
- Place spaces around operators (=, +, -, ~, etc.)
- Use 2 spaces for indentation
- Follow Stan's standard parameter and data block ordering

### File Organization
- Main analysis in `.qmd` files with embedded Stan code blocks
- Data files in `.csv` format
- Output files automatically generated during rendering

### Import Conventions
- Load libraries in setup code chunk at the beginning
- Use tidyverse packages (dplyr, ggplot2, tidyr, readr) for data manipulation
- Use cmdstanr for Stan model compilation and fitting
- Use posterior and bayesplot for Bayesian analysis and visualization

### Error Handling
- Use standard R error handling with try/catch when appropriate
- Validate data inputs before modeling
- Check model convergence with R-hat and effective sample size

### Documentation
- Document code with comments explaining complex operations
- Use Quarto markdown for narrative text
- Include mathematical notation for statistical models