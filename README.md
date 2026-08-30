# lecture98

Small collection of Python scripts used in an AI engineering course lecture, including examples of calling the OpenAI API (plain calls and generating song lyrics) and simple sales-calculation helpers.

## Files

- `openai2.py` — minimal example of calling the OpenAI Responses API.
- `generate_song.py` — uses the OpenAI API to generate short song lyrics.
- `sales.py` / `app.py` — simple sales total calculation example.

## Setup

1. Clone the repository and move into it:

   ```bash
   git clone <repo-url>
   cd lecture98
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root with your OpenAI API key:

   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

   Get a key from https://platform.openai.com/api-keys. **Never commit `.env`** — it's already listed in `.gitignore`.

## Usage

Run any script with Python, for example:

```bash
python generate_song.py
```

```bash
python openai2.py
```

```bash
python app.py
```
