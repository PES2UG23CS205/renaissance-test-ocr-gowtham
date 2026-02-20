# RenAIssance Test I – OCR + LLM Pipeline

Applicant: Gowtham  
GSoC 2026 – HumanAI (RenAIssance Project)

---

## Problem Statement

Historical printed documents are difficult for traditional OCR systems due to:

- Irregular fonts  
- Degraded scans  
- Broken words and spacing  
- Historical spelling variations  

The RenAIssance project proposes a hybrid OCR + LLM pipeline to improve transcription accuracy.

This repository contains a prototype implementation of that pipeline.

---

## Project Goal

Build an end-to-end pipeline that:

1. Extracts text from historical document images  
2. Improves transcription using an LLM post-processing step  
3. Evaluates performance using standard OCR metrics  

Pipeline:

Scanned Image → OCR → LLM Correction → Evaluation

---

## Approach

### Dataset Processing
The IMPACT historical OCR dataset was used.

Each sample contains:
- TIFF page image  
- PAGE XML ground-truth transcription  

XML files were parsed to extract the reference text for evaluation.

---

### Baseline OCR Model
EasyOCR was used as the baseline OCR engine.

Reasons:
- Works well on noisy text  
- Easy to reproduce  
- Provides strong baseline  

---

### LLM Post-Processing Stage
A simulated LLM correction stage was added after OCR.

Purpose:
- Fix spelling errors  
- Correct broken words  
- Improve readability  
- Reduce OCR noise  

This demonstrates the hybrid OCR + LLM architecture.

---

### Evaluation Metrics

Word Error Rate (WER)  
Character Error Rate (CER)

---

## Results

Baseline OCR Accuracy: ~29.7%  
After LLM Correction: ~30.1%

This demonstrates feasibility of hybrid OCR pipelines.

---

## Repository Structure

src/
- pdf_to_images.py  
- ocr_to_images.py  
- llm_correction.py  
- evaluation.py  

notebook/
- Renaissance_Test_I.ipynb  

requirements.txt

---

## How to Run

pip install -r requirements.txt  
Open notebook/Renaissance_Test_I.ipynb and run all cells.

---

## Future Work

- CNN-RNN OCR models  
- Spanish lexicon integration  
- Beam search decoding  
- LLM fine-tuning  

---

Acknowledgement: HumanAI RenAIssance GSoC Evaluation Test
