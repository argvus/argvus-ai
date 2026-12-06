# ARGVUS Ferret

O ARGVUS Ferret é uma aplicação de conversação local para modelos GGUF e Ollama. Vem do pacote `argvus-ferret`, do qual o pacote opcional `argvus-ai` depende: ao instalar `argvus-ai`, o Ferret é instalado e adicionado ao lançador e ao menu de IA. A entrada de aplicação pertence ao pacote `argvus-ferret`.

```bash
argvus-ai menu
argvus-ai list --all
argvus-ai launch ferret
```


## Instalar os runtimes e obter modelos

O pacote `argvus-ferret` depende de `llama-cpp`, `ollama` e `bubblewrap`, que são instalados com ele. A aceleração Vulkan é opcional. Instale `ggml-vulkan` para llama.cpp ou `ollama-vulkan` para Ollama, caso sejam compatíveis com a GPU. O pacote opcional `argvus-ai` instala o Ferret e integra-o no lançador e no menu de IA.

Obtenha um modelo GGUF do Hugging Face através do llama.cpp e execute-o com o CLI local:

```bash
llama-cli -hf bartowski/Qwen2.5-1.5B-Instruct-GGUF:Q4_K_M
```

A opção `-hf` transfere o repositório e a quantização na primeira utilização. Para utilizar o Ollama, transfira e inicie um modelo com:

```bash
ollama run qwen2.5-coder:1.5b
```

O comando transfere o modelo se ainda não estiver instalado. Mantenha o serviço Ollama local disponível para o usar no Ferret. No Ferret, abra `/models` para escolher um modelo ou indique o nome do modelo Ollama. O Ferret inicia llama.cpp para ficheiros GGUF selecionados e liga-se automaticamente ao Ollama local.
