# Bayesian Analysis of Neuroscience Data with R and Stan Code Blocks

This repository contains implementations of Bayesian analyses from the "Practical Bayesian Inference in Neuroscience" tutorial using pure R, tidyverse, and Stan through cmdstanr, presented in Quarto format with proper native Stan code blocks.

## Files

- `bayesian_neuroscience_r_stan.qmd` - Main Quarto document with Bayesian analyses in R using native Stan code blocks
- `bayesian_neuroscience_r_stan.html` - Rendered HTML output
- `bayes_regression.stan` - Stan model for Bayesian linear regression (auto-generated from code block)
- `group_comparison.stan` - Stan model for group comparison analysis (auto-generated from code block)
- `depthData.csv` - Original neuroscience data file

## Requirements

To run these analyses, you'll need:

1. R (>= 4.0)
2. cmdstanr R package
3. Quarto (https://quarto.org/)
4. Required R packages: cmdstanr, posterior, bayesplot, ggplot2, dplyr, tidyr, readr

## Installation

1. Install Quarto from https://quarto.org/docs/get-started/
2. Install cmdstanr:
   ```r
   install.packages("cmdstanr")
   cmdstanr::install_cmdstan()
   ```
3. Install required R packages:
   ```r
   install.packages(c("posterior", "bayesplot", "ggplot2", "dplyr", "tidyr", "readr"))
   ```

## Usage

To render the Quarto document:

```bash
quarto render bayesian_neuroscience_r_stan.qmd
```

This will generate an HTML report with Bayesian analyses of the neuroscience data using pure R and proper native Stan code blocks.

## Analysis Overview

The Quarto document implements two main Bayesian analyses using only R and tidyverse packages:

1. **Bayesian Linear Regression**: Models the relationship between firing rates and modulation depth
2. **Group Comparison**: Compares firing rates across different modulation depth groups

Both analyses use Stan through the cmdstanr interface with proper native Stan code blocks, providing a flexible framework for Bayesian modeling entirely within the R ecosystem with clean code display.

## Key Features

- Uses pure R with tidyverse for data manipulation and visualization
- Implements Stan models using native `{stan}` code blocks with `cmdstanr::register_knitr_engine()`
- Auto-generates Stan model files during execution using the `file` chunk option
- Provides comprehensive Bayesian analysis with diagnostics
- Fully reproducible workflow with proper model compilation and fitting