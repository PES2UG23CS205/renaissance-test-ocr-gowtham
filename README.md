# RenAIssance Test I – OCR + LLM Pipeline

Applicant: Gowtham  
GSoC 2026 – HumanAI

---

## Overview

Prototype hybrid OCR + LLM pipeline for historical printed documents.

Pipeline:  
Scanned Image → OCR → LLM Correction → Evaluation

---

## Repository Structure

### src/

- pdf_to_images.py → converts PDFs to images  
- ocr_to_images.py → runs OCR on images  
- llm_correction.py → LLM post-processing stage  
- evaluation.py → WER & CER metrics  

### notebook/

- Renaissance_Test_I.ipynb → full pipeline demo  

### Other Files

- requirements.txt → dependencies  

---

## Results

Baseline OCR Accuracy: ~29.7%  
After LLM Correction: ~30.1%

---

## Run

pip install -r requirements.txt  

Open `notebook/Renaissance_Test_I.ipynb` and run all cells.

---

## Future Work

- CNN-RNN OCR  
- Spanish lexicon integration  
- Beam search decoding  
- LLM fine-tuning
  