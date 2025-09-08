# Bayesian Analysis of Neuroscience Data with R and Stan Code Blocks

This repository contains implementations of Bayesian analyses from the "Practical Bayesian Inference in Neuroscience" tutorial using pure R, tidyverse, and Stan through cmdstanr, presented in Quarto format with proper native Stan code blocks.

## Original Work

This implementation is based on the original work:
- **GitHub Repository**: https://github.com/bscoventry/Practical-Bayesian-Inference-in-Neuroscience-Or-How-I-Learned-To-Stop-Worrying-and-Embrace-the-Dist
- **Journal Article**: [Coventry & Bartlett (2024) - Practical Bayesian Inference in Neuroscience](https://doi.org/10.1523/ENEURO.0484-23.2024)

## Files

- `bayesian_neuroscience_r_stan.qmd` - Main Quarto document with Bayesian analyses in R using native Stan code blocks
- `bayesian_neuroscience_r_stan.html` - Rendered HTML output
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
- Compiles Stan models directly from code blocks using `output.var` (no separate Stan files needed)
- Provides comprehensive Bayesian analysis with diagnostics
- Fully reproducible workflow with proper model compilation and fitting