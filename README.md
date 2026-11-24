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

### 2. Windows PowerShell

```powershell
function prompt {
    Write-Host "$env:USERNAME@$env:COMPUTERNAME" -ForegroundColor Green -NoNewline
    Write-Host ":$PWD"
    return "> "
}
```

### 3. Windows CMD

```cmd
prompt $P$_$G
```

**Note:** These configurations only change the terminal's appearance. They do not affect Python or Conda environments.
