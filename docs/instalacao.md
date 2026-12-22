# Instalar e executar

**Etapa 1 de 5 · 15 min** · [Roteiro](../README.md#roteiro-da-aula)

## 1. Escolha a versão

Confira `git --version` e `python --version` no terminal. No Windows, tente também `py -3.12 --version`. No Linux ou macOS, use `python3.12 --version`. Se o Python abrir a Microsoft Store ou o terminal não reconhecer os comandos, instale [Python 3.12](https://www.python.org/downloads/) e, para clonar, [Git](https://git-scm.com/downloads). Reabra o terminal após instalar.

Se ainda não clonou o projeto, execute estes comandos no terminal.

```bash
git clone https://github.com/RafaSantos398/Ninja_Ia_robotica.git
cd Ninja_Ia_robotica
```

Na raiz do repositório, use **apenas um** dos comandos abaixo. Salve alterações locais antes de trocar de branch.

| Objetivo | Comando |
|---|---|
| Executar a solução completa | `git switch main` |
| Fazer os exercícios | `git switch atividade` |

Entre na pasta com `cd robo-laboratorio`. Se recebeu um ZIP, extraia e abra o terminal diretamente nessa pasta, sem usar Git. Execute todos os comandos da aula a partir dela.

## 2. Instale as dependências

Usamos Python 3.12.16. A instalação requer internet. A pasta `.venv` isola as bibliotecas do projeto. Escolha seu sistema e execute as linhas em ordem. Ao reabrir o terminal, repita apenas a segunda linha para ativar o ambiente.

<details open>
<summary><strong>Windows · PowerShell</strong></summary>

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (!(Test-Path .env)) { Copy-Item .env.example .env }
```

Se apenas `python` indicar a versão 3.12, use `python -m venv .venv` na primeira linha. Se a ativação for bloqueada, substitua `python` por `.\.venv\Scripts\python.exe` na instalação e nos comandos seguintes.

</details>

<details>
<summary><strong>Linux ou macOS · Bash ou Zsh</strong></summary>

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
test -f .env || cp .env.example .env
```

</details>

Confira a instalação sem usar a API.

```bash
python -m pip check
python -m unittest discover -s tests -p "test_laboratorio.py"
```

Os dez testes do simulador devem passar em ambas as versões.

## 3. Configure o Gemini

1. Entre no [Google AI Studio](https://aistudio.google.com/apikey). Use uma chave existente ou clique em **Criar chave de API** e selecione um projeto. Se ele não aparecer, consulte o [guia para importar projetos](https://ai.google.dev/gemini-api/docs/api-key).
2. Abra `.env` ao lado de `main.py` no editor. No Windows, use `notepad .env`. Cole sua chave depois do sinal de igual e salve.

```dotenv
GOOGLE_API_KEY=cole_sua_chave_aqui
```

O Git ignora o `.env`. Nunca coloque a chave em `.env.example`, capturas de tela ou entregas. Confira as cotas e os custos do projeto. Use dados fictícios, pois a missão e as observações são enviadas ao Google.

**Na branch atividade**, pule o passo 4 e siga para a lista de verificação no fim da página. Você pode configurar a chave até a etapa 5.

## 4. Execute a solução

Na `main` ou após concluir os exercícios, inicie o agente no terminal.

```bash
python main.py
```

Pressione Enter para aceitar a missão. Acompanhe as chamadas e confira se o resumo mostra `Entregas (2/2)` e `Simulador: missão concluída.`

<details>
<summary>Algo deu errado?</summary>

- **Módulo ausente.** Ative a venv e repita a instalação das dependências.
- **Chave ausente ou inválida.** Confira o nome `.env` sem `.txt`, a variável `GOOGLE_API_KEY` e o acesso ao modelo. Uma variável já exportada tem precedência.
- **Erro 429 ou 503.** Aguarde as novas tentativas automáticas. Se persistir, confira a cota ou tente mais tarde.
- **Limite de passos.** Procure ações repetidas no registro. O limite de 48 passos inclui decisões e ferramentas.

</details>

## Antes de continuar

- [ ] Estou na versão certa e na pasta `robo-laboratorio`.
- [ ] Instalei os pacotes na venv e os dez testes do simulador passaram.
- [ ] Configurei o Gemini ou reservei essa etapa para antes das missões.

---

[Início](../README.md) · [Do aspirador ao laboratório →](introducao.md)
