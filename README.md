# Text Similarity Checker

Compares two texts and estimates whether one was copied from the other.

## How it works
| Measure | Question it answers | Weight |
|---|---|---|
| Shared phrases | How many 3-word phrases appear in both? | 60% |
| Word order | Do the words line up in the same sequence? | 20% |
| Vocabulary | Are the same words used (cosine similarity)? | 20% |

A score of 60% or more means "Likely copied", 30% to 60% means "check by hand".

## Limits
- It compares only the two texts you give it. It does not search the internet.
- It finds matching wording, not heavily paraphrased or translated copying.
- The thresholds are rules of thumb. A high score is not proof of copying.

## Run on your computer (Python 3.9+)
    python -m venv .venv
    .venv\Scripts\activate          # Windows
    source .venv/bin/activate       # Mac / Linux
    pip install -r requirements.txt
    streamlit run app.py

Without the web page (no installation needed):

    python similarity.py first.txt second.txt

## Publish on GitHub
Create an empty repository on github.com, then in this folder:

    git init
    git add .
    git commit -m "Text similarity checker"
    git branch -M main
    git remote add origin https://github.com/YOUR-USERNAME/text-similarity-checker.git
    git push -u origin main

## Deploy on the internet
1. Sign in at https://share.streamlit.io with GitHub.
2. Create a new app and pick this repository, branch `main`, file `app.py`.
3. Click Deploy. You get a public link to share.
