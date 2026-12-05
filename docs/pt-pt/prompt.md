# ARGVUS Ferret

O ARGVUS Ferret é uma aplicação de conversação local para modelos GGUF e Ollama. Instale o pacote opcional `argvus-ai` para o disponibilizar no lançador e no menu de IA.

```bash
argvus-ai menu
argvus-ai list --all
argvus-ai launch ferret
```


## Instalar os runtimes e obter modelos

O pacote `argvus` depende de `llama-cpp` e Ollama. Para os utilizar no terminal, instale-os explicitamente com `sudo pacman -S llama-cpp ollama`. A aceleração Vulkan é opcional. Instale `ggml-vulkan` para llama.cpp ou `ollama-vulkan` para Ollama, caso sejam compatíveis com a GPU. O pacote opcional `argvus-ai` integra o Ferret no lançador e no menu de IA.

Obtenha um modelo GGUF do Hugging Face através do llama.cpp e execute-o com o CLI local:

```bash
llama-cli -hf bartowski/Qwen2.5-1.5B-Instruct-GGUF:Q4_K_M
```

A opção `-hf` transfere o repositório e a quantização na primeira utilização. Para utilizar o Ollama, transfira e inicie um modelo com:

```bash
ollama run qwen2.5-coder:1.5b
```

O comando transfere o modelo se ainda não estiver instalado. Mantenha o serviço Ollama local disponível para o usar no Ferret. No Ferret, abra `/models` para escolher um modelo ou indique o nome do modelo Ollama. O Ferret inicia llama.cpp para ficheiros GGUF selecionados e liga-se automaticamente ao Ollama local.
