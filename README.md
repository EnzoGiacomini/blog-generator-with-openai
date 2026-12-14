# Blog Generator

A small command-line Python program that writes blog paragraphs with the OpenAI API.

You type a topic, and the program asks an OpenAI model to write one paragraph about it. You can write as many paragraphs as you want in one session.

## How it works

1. The program asks: `Write a paragraph? Y for yes, anything else for no.`
2. If you type `Y`, it asks for a topic.
3. It sends the topic to OpenAI (Responses API, model `gpt-5.4-mini`) and prints the paragraph.
4. It repeats until you type anything other than `Y`.

## Requirements

- Python 3.10 or newer
- An OpenAI API key ([get one here](https://platform.openai.com/api-keys))

## Setup

1. Clone the project and enter the folder:

   ```bash
   git clone https://github.com/EnzoGiacomini/blog-generator-with-openai.git
   cd blog-generator-with-openai
   ```

2. Create and turn on a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   On Windows, use `.venv\Scripts\activate` instead.

3. Install the packages:

   ```bash
   pip install openai python-dotenv
   ```

4. Create a file named `.env` in the project folder with your API key:

   ```
   OPENAI_API_KEY=your-api-key-here
   ```

   The `.env` file is listed in `.gitignore`, so your key is not sent to Git. Never commit it.

## Usage

With the virtual environment on, run:

```bash
python blog_generator.py
```

Example:

```
Write a paragraph? Y for yes, anything else for no. Y
What should this paragraph talk about? The history of coffee in Brazil
<the generated paragraph appears here>
Write a paragraph? Y for yes, anything else for no. n
```

## Configuration

You can change these values in `generate_blog()` inside `blog_generator.py`:

| Setting             | Default          | What it does                          |
| ------------------- | ---------------- | ------------------------------------- |
| `model`             | `gpt-5.4-mini`   | The OpenAI model that writes the text |
| `max_output_tokens` | `400`            | The maximum length of each paragraph  |

## Troubleshooting

- **`ModuleNotFoundError: No module named 'openai'`**: the virtual environment is off, or your editor uses another Python. Run `source .venv/bin/activate`, or select the `.venv` Python in your editor.
- **`KeyError: 'OPENAI_API_KEY'`**: the `.env` file is missing, or the key name is wrong. Run the program from the project folder.
- **Model not found error**: the model may be retired. Check [OpenAI's deprecations page](https://developers.openai.com/api/docs/deprecations) and update `model`.

## Project structure

```
projeto_py_openai/
├── blog_generator.py   # The program
├── .env                # Your API key (not in Git)
├── .gitignore
└── README.md
```
