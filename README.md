**create environment:**
- Ubuntu: python3.12 -m venv venv
- Window: python -m venv venv  

**activate environment:**
- Ubuntu: source venv/bin/activate
- Window: venv\Scripts\activate hoặc .\venv\Scripts\Activate.ps1

**download library:**
pip install --upgrade pip
pip install nltk scikit-learn pandas numpy scipy matplotlib jupyter
python -c "import nltk; nltk.download(['punkt', 'punkt_tab', 'stopwords', 'wordnet', 'averaged_perceptron_tagger', 'omw-1.4'])"

**requirements:**
- pip freeze > requirements.txt
- pip install -r requirements.txt

**code suggestion:**
Ctrl shift p + Preferences: Open User Settings
offf add them:
    "editor.quickSuggestions": {
        "other": "off",
        "comments": "off",
        "strings": "off"
    },
    "editor.wordBasedSuggestions": "off",
    "editor.parameterHints.enabled": false,
    "editor.inlineSuggest.enabled": false
