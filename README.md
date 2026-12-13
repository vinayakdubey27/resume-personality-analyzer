# Resume Personality Analyzer

A terminal app that estimates Big Five personality traits from resume text.

## Features
- Loads a .txt resume or accepts pasted text
- Extracts top words, action verbs, achievement lines and years of experience
- Scores the five traits from 0 to 100
- Compares the scores with a chosen job role and suggests interview topics

## How to run
```
python -m pip install -r requirements.txt
python main.py
```

## How it works
For each trait, TF-IDF turns example sentences into numbers and a Ridge regression model learns to separate high from low examples. Each matching resume line is scored and the results are averaged. Role match is 100 minus the average gap from the role's target scores.

## Limitations
- The training data is a small set of hand-written sentences, so accuracy has not been measured
- Resume wording is not a reliable measure of personality
- Job role targets are assumed values
- English and .txt only
- Should never be used alone to hire or reject anyone

## Future improvements
- Train and evaluate on a larger labelled dataset
- Support PDF and DOCX resumes
- Add a web interface