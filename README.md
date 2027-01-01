# CognitiveGuard AI

**Learning reflection and calibration tracker** | MVP v0.1.0 | Open source

Compara respostas de recuperação ativa com gabaritos explícitos, registra confiança informada e identifica lacunas e excesso de confiança. Sugere revisão por tópico e uma fila de prática baseada em regras reproduzíveis.

## Executar

Python 3.11+; sem dependências externas ou credenciais.

```bash
python app.py example.json
python app.py --serve
```

Abra http://127.0.0.1:8000 para editar os dados JSON fictícios e executar a análise no navegador. Cada projeto é independente; use uma porta diferente com `--port 8001` se necessário. O CLI imprime o relatório em JSON e pode ser redirecionado para um arquivo.

## Testes reproduzíveis

```bash
python -m unittest discover -s tests -v
```

## Docker (opcional)

```bash
docker build -t cognitiveguard-ai .
docker run --rm -p 127.0.0.1:8000:8000 cognitiveguard-ai
```

## Arquitetura

- `engine.py`: lógica determinística de domínio, independente do servidor.
- `app.py`: CLI e interface web local.
- `example.json`: demonstração fictícia.
- `example_report.json`: saída de referência reproduzível.
- `tests/`: casos normais, extremos e falhas.
- `.github/workflows/ci.yml`: configuração CI para testes Python.

## Escopo e limitações

Não diagnostica inteligência, cognição ou altas habilidades. A correção por correspondência de texto pode rejeitar sinônimos; cadastre todas as respostas aceitáveis. Não monitora o navegador.

A designação AI expressa o domínio de aplicação; o MVP é um motor determinístico e não utiliza LLM treinado, API de IA, serviços pagos ou dados pessoais reais. Não se apresenta como software pronto para produção. A interface local não possui autenticação; não exponha o serviço à internet. As avaliações de valor comercial e diferenciação são hipóteses, não resultados de pesquisa de mercado.

## License

MIT.
