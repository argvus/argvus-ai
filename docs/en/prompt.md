# ARGVUS Ferret

ARGVUS Ferret is a local chat application for GGUF models and Ollama models. It comes from the `argvus-ferret` package, which the optional `argvus-ai` package depends on. Installing `argvus-ai` installs Ferret and adds it to the launcher and AI menu; the `argvus-ferret` package owns its desktop entry.

```bash
argvus-ai menu
argvus-ai list --all
argvus-ai launch ferret
```


## Install runtimes and download models

The `argvus-ferret` package depends on `llama-cpp`, `ollama` and `bubblewrap`, which are installed with it. Vulkan acceleration is optional. Install `ggml-vulkan` for llama.cpp or `ollama-vulkan` for Ollama when supported by your GPU. The optional `argvus-ai` package installs Ferret and adds launcher and AI menu integration.

Download a GGUF model from Hugging Face with llama.cpp, then use its local inference CLI:

```bash
llama-cli -hf bartowski/Qwen2.5-1.5B-Instruct-GGUF:Q4_K_M
```

The `-hf` option downloads the repository and quantization on first use. For the Ollama runtime, download and start a model with:

```bash
ollama run qwen2.5-coder:1.5b
```

`ollama run` downloads the model if it is not already present. Keep the local Ollama service available when using its model from Ferret. The two commands above run models directly in a terminal. In Ferret, open `/models` and select a model, or enter its Ollama model name. Ferret starts llama.cpp for selected GGUF files and connects to local Ollama automatically.
