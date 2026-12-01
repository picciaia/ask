# ask

Command-line tool that sends a question to an OpenAI-compatible API server (e.g. vLLM) and prints the answer in the terminal, formatted as Markdown thanks to the `rich` library.

- `ask.py` — Python script that performs the request to the model.
- `ask.ps1` — PowerShell wrapper that joins the arguments into a single string and passes them to `ask.py`.

## Default configuration

Default values are defined directly in `ask.py` and can be overridden via command-line parameters:

| Parameter       | Default                                   |
|-----------------|-------------------------------------------|
| `api_key`       | `YOUR-KEY-HERE`                           |
| `api_base`      | `https://localhost:8000/v1`               |
| `model`         | `Qwen3.8-27B`                             |
| `system_prompt` | `You are a helpful command line assistant...` |

## Installation

### 1. Requirements

- Python 3.8+ installed and reachable as `python` in the command line.
- Python modules:

```powershell
pip install openai httpx rich
```

> Note: `ask.py` also imports an `animation` module (used for the "Asking..." spinner): make sure it is available in the Python environment you use.

### 2. Add the folder to the `Path` environment variable

This makes `ask` callable from any folder.

**Permanently (from PowerShell, user scope):**

```powershell
[Environment]::SetEnvironmentVariable("Path", ([Environment]::GetEnvironmentVariable("Path", "User") + ";D:\repos\ask"), "User")
```

**Alternatively (Windows GUI):**

1. Press `Win + R`, type `sysdm.cpl` and press Enter.
2. **Advanced** tab → **Environment Variables...**
3. Under **User variables** select `Path` → **Edit...**
4. **New...** → enter `D:\repos\ask` (adjust the path to your installation) → OK on everything.

> Open a **new** terminal window for the updated `Path` to take effect.

## Usage

### From PowerShell (wrapper)

The whole request must be passed as **a single string argument**, wrapped in quotes:

```powershell
ask "THE FULL TEXT OF THE REQUEST"
```

The `ask.ps1` wrapper joins the arguments into a single string and runs `python ask.py --request "<request>"`.

### From Python (explicit parameters)

To specify all available parameters:

```powershell
python ask.py --request "Your question" [options]
```

| Parameter            | Description                                              | Example |
|----------------------|----------------------------------------------------------|---------|
| `--request`          | **Required.** The question to send to the model          | `--request "What is vLLM?"` |
| `--api_key`          | API key of the OpenAI-compatible service                 | `--api_key "sk-..."` |
| `--api_base`         | Base URL of the API (vLLM / OpenAI endpoint)             | `--api_base "https://localhost:8000/v1"` |
| `--model`            | Name of the model to use                                 | `--model "Qwen3.8-27B"` |
| `--system_prompt`    | System prompt to use                                     | `--system_prompt "You are a concise assistant."` |
| `--print_raw_response` | Print the raw response (full object) instead of formatted Markdown | (flag, no value) |

Full example:

```powershell
python ask.py `
    --api_base "https://localhost:8000/v1" `
    --model "Qwen3.8-27B" `
    --system_prompt "You are a helpful command line assistant." `
    --request "Explain briefly what vLLM is"
```

Without options, the defaults defined in `ask.py` are used.

## Output

- By default the answer is rendered in the terminal as formatted Markdown (color and structure).
- With `--print_raw_response` the full response object returned by the API is printed, useful for debugging.
