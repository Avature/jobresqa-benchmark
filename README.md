# JobResQA: A Benchmark for LLM Machine Reading Comprehension on Multilingual Résumés and Job Descriptions

[![License: CC BY-SA 2.0](https://img.shields.io/badge/License-CC%20BY--SA%202.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/2.0/)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

## 📊 Overview

JobResQA is a multilingual Question Answering benchmark for evaluating LLM capabilities on HR-specific tasks. The dataset contains **581 QA pairs** across **105 synthetic résumé-job description pairs** in 5 languages (en, es, it, de, zh), with three complexity levels from basic extraction to cross-document reasoning.

**Key Features:**
- **Multilingual**: Parallel data in 5 languages ([`data/`](data/))
- **Privacy-Preserving**: Synthetic data with anonymization ([`resources/placeholders/`](resources/placeholders/))
- **Three Complexity Levels**: Basic (26.5%), Intermediate (36.7%), Complex (36.8%)
- **Fairness-Aware**: Controlled demographic attributes for bias analysis

## 📁 Dataset

### 📄 Files

The benchmark consists of 5 language-specific TSV files ([`data/`](data/)):

- [`jobresqa.en.tsv`](data/jobresqa.en.tsv) - English
- [`jobresqa.de.tsv`](data/jobresqa.de.tsv) - German
- [`jobresqa.es.tsv`](data/jobresqa.es.tsv) - Spanish
- [`jobresqa.it.tsv`](data/jobresqa.it.tsv) - Italian
- [`jobresqa.zh.tsv`](data/jobresqa.zh.tsv) - Chinese

### 🔧 Format

Each TSV file contains: `example_id`, `resume_id`, `resume`, `jd_id`, `jd`, `question`, `short_answer`, `explanation`, `notes`, `complexity_level`, `language`

**Anonymization**: All personal information uses placeholders like `[NAME]`, `[EMAIL]`, `[PHONE]`, `[COMPANY]`, etc. See [`resources/placeholders/`](resources/placeholders/) for the complete list.

### 💻 Load JobResQA Dataset

```python
import pandas as pd
df = pd.read_csv('data/jobresqa.en.tsv', sep='\t')
```

## 📂 Repository Structure

- [`data/`](data/) - Benchmark dataset (5 language TSV files)
- [`resources/`](resources/) - Prompts and resources
  - [`prompts/`](resources/prompts/) - LLM prompts for QA, generation, and translation
  - [`placeholders/`](resources/placeholders/) - Anonymization placeholders
  - [`mqm_annotation/`](resources/mqm_annotation/) - Translation quality metrics
- [`scripts/`](scripts/) - Example scripts for QA, evaluation, generation, and translation
- [`src/`](src/) - Source code

## 🚀 Quick Start

### ⚙️ Installation

```bash
git clone https://github.com/yourusername/jobresqa-benchmark.git
cd jobresqa-benchmark
bash install.sh
cp .env.example .env  # Add your API keys
```

Required environment variables:
- `OPENAI_API_KEY` - OpenAI API key
- `REPO_DIR` - Path to this repository

## 📖 Usage

The [`scripts/`](scripts/) directory contains example scripts:

- [`run_qa.py`](scripts/run_qa.py) - Question answering
- [`run_eval_qa.py`](scripts/run_eval_qa.py) - Evaluate answers using G-Eval
- [`run_resume_synthetic_generation.py`](scripts/run_resume_synthetic_generation.py) - Generate synthetic résumés
- [`run_JD_synthetic_generation.py`](scripts/run_JD_synthetic_generation.py) - Generate job descriptions
- [`run_translation.py`](scripts/run_translation.py) - TEaR translation framework

```bash
python scripts/run_qa.py
```

## 🔗 Resources

### 💬 Prompts

[`resources/prompts/`](resources/prompts/) contains LLM prompts:
- [`qa/`](resources/prompts/qa/) - Question answering and evaluation
- [`resume_jd_generation/`](resources/prompts/resume_jd_generation/) - Synthetic data generation
- [`tear_human_in_the_loop/`](resources/prompts/tear_human_in_the_loop/) - Translation framework (TEaR)

### 🏷️ Placeholders

[`resources/placeholders/`](resources/placeholders/) contains anonymization placeholders:
- `placeholders.{lang}.txt` - Language-specific lists
- `placeholders_translations_dictionary.json` - Cross-language translations

### ✅ MQM Annotation

[`resources/mqm_annotation/`](resources/mqm_annotation/) contains translation quality metrics:
- `mqm_error_categories.txt` - Error taxonomy
- `mqm_human_translations.{lang_pair}.txt` - Human translation examples
- `mqm_human_errors.{lang_pair}.txt` - Annotated errors

## Citation
This work is available at arXiv as a preprint with the title [JobResQA: A Benchmark for LLM Machine Reading Comprehension on Multilingual Résumés and Job Descriptions](https://arxiv.org/abs/2601.23183).

If you use this benchmark, please cite the following paper:

```bibtex
@misc{carrino2026jobresqabenchmarkllmmachine,
      title={JobResQA: A Benchmark for LLM Machine Reading Comprehension on Multilingual R\'esum\'es and JDs}, 
      author={Casimiro Pio Carrino and Paula Estrella and Rabih Zbib and Carlos Escolano and José A. R. Fonollosa},
      year={2026},
      eprint={2601.23183},
      archivePrefix={arXiv},
      primaryClass={cs.CL},
      url={https://arxiv.org/abs/2601.23183}, 
}
```

## 📄 License

Licensed under [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/legalcode.en). Copyright © 2025 Avature.

## 📧 Contact

For questions, please open an issue on GitHub.