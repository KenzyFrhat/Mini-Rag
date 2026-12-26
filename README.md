# Mini-RAG

A minimal implementation of a Retrieval-Augmented Generation (RAG) model for question answering.

## Requirements

- Python 3.8 or later
- MiniConda

## Install Python Using MiniConda

1. Download and install MiniConda from [here](https://www.anaconda.com/download/success?reg=skipped-miniconda&path=miniconda).

2. Create a new Conda environment:

   ```bash
   conda create -n mini-rag python=3.8
   ```

3. Activate the environment:

   ```bash
   conda activate mini-rag
   ```

## (Optional) Customize Your Command-Line Interface

You can customize your terminal prompt for better readability.

Choose the configuration that matches your terminal:

### 1. Git Bash / Linux / WSL (Bash)

```bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$ "
```

## Install the requirements variables 

```bash
$ cp .env.example .env
```
set your environment variable in the `.env` file. Like `OPENAI_API_KEY` value.

## Run the FastAPI

```bash
$ cd src 
$ uvicorn main:app --reload --host 0.0.0.0 --port 5000
```

## POSTMAN Collection
Download the POSTMAN collection from [/assets/mini-rag-app.postman_collection.json](/assets/mini-rag-app.postman_collection.json)


