# Deploy Gratuito no Hugging Face Spaces (Streamlit)

Siga os passos:

1. Faça fork deste repositório no GitHub.
2. Crie um Space em `Hugging Face` com template `Streamlit`.
3. Na criação, selecione a opção `From Git repository` e informe a URL do seu fork.
4. Confirme os arquivos:
   - `README.md` contém o header YAML:
     ```yaml
     ---
     title: Agente Contábil e Fiscal (NFST/ISS)
     sdk: streamlit
     app_file: app/main.py
     python_version: 3.11
     ---
     ```
   - `requirements.txt` e `runtime.txt` estão na raiz.
5. Clique em `Create Space`. O build iniciará automaticamente.
6. Ao finalizar, o Space gera uma URL pública, ex: `https://huggingface.co/spaces/SEU_USUARIO/agente-contabil-fiscal`.

Observações:
- Se precisar de variáveis (ex: GEMINI_API_KEY), adicione em `Settings > Variables and secrets` do Space.
- Este protótipo não exige chave para rodar o fluxo básico NFST/ISS.