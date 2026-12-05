# ARGVUS Ferret

O ARGVUS Ferret é um aplicativo de chat local para modelos GGUF e Ollama. Instale o pacote opcional `argvus-ai` para disponibilizá-lo no launcher e no menu de IA.

```bash
argvus-ai menu
argvus-ai list --all
argvus-ai launch ferret
```


## Instalar os runtimes e baixar modelos

O pacote `argvus` depende de `llama-cpp` e Ollama. Para usar pelo terminal, instale-os explicitamente com `sudo pacman -S llama-cpp ollama`. A aceleração Vulkan é opcional. Instale `ggml-vulkan` para llama.cpp ou `ollama-vulkan` para Ollama, se forem compatíveis com sua GPU. O pacote opcional `argvus-ai` integra o Ferret ao launcher e ao menu de IA.

Baixe um modelo GGUF do Hugging Face com llama.cpp e inicie-o pelo CLI local:

```bash
llama-cli -hf bartowski/Qwen2.5-1.5B-Instruct-GGUF:Q4_K_M
```

A opção `-hf` baixa o repositório e a quantização no primeiro uso. Para usar o runtime Ollama, baixe e inicie um modelo com:

```bash
ollama run qwen2.5-coder:1.5b
```

O `ollama run` baixa o modelo se ainda não estiver instalado. Mantenha o serviço Ollama local disponível ao usar esse modelo no Ferret. Os comandos acima executam os modelos diretamente no terminal. No Ferret, abra `/models` e selecione um modelo, ou informe o nome do modelo Ollama. O Ferret inicia llama.cpp para arquivos GGUF selecionados e conecta-se automaticamente ao Ollama local.
