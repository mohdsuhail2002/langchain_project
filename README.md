# LangChain Restaurant Name Generator

This small Streamlit app demonstrates using a Groq-backed LangChain LLM to generate a restaurant name and menu items for a selected cuisine.

Files in this repository:
- langchain_helper.py — contains the LangChain/Groq integration and the generate_restaurant_name_and_items function.
- main.py — Streamlit app that provides a simple UI.
- secret_key.py.example — example secrets file (do NOT commit real keys).
- requirements.txt — Python dependencies.
- .gitignore — ignores local secret files and Python cache.

Setup
1. Clone the repo and create a virtual environment:
   python -m venv .venv
   source .venv/bin/activate  # on Windows use: .venv\Scripts\activate

2. Install dependencies:
   pip install -r requirements.txt

3. Provide your GROQ API key:
   - Option A (recommended): Create a file named secret_key.py by copying secret_key.py.example and filling in your keys. Make sure NOT to commit secret_key.py.
     cp secret_key.py.example secret_key.py
     # edit secret_key.py and add your real keys

   - Option B: Set the environment variable directly:
     export GROQ_API_KEY="your_real_key_here"  # Linux/macOS
     setx GROQ_API_KEY "your_real_key_here"   # Windows (PowerShell/User environment)

4. Run the app:
   streamlit run main.py

Security
- Do NOT commit real API keys to the repository. Use the secret_key.py.example as a template and add secret_key.py to your local .gitignore. For deployments, use your CI/CD provider's secret storage (e.g., GitHub Secrets).

Notes
- This project expects the langchain_groq and langchain_core packages; package names and APIs may change over time. If you encounter import errors, check the packages' documentation or PyPI names.
