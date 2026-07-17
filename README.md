# 🪪 Badge Generator

Gerador de **crachás** em Python: a partir de uma lista de funcionários, cria imagens PNG de crachá com identificação, setor e **código de barras** — prontas para impressão.

> ⚙️ **Sobre este projeto:** reimplementação autoral de um script que desenvolvi na indústria MultiTools para automatizar a emissão de crachás. Código escrito do zero, com dados fictícios — nada proprietário da empresa.

## ✨ O que faz

- Lê uma lista de funcionários (dados fictícios no próprio script)
- Desenha o crachá com **Pillow**: cabeçalho da empresa, foto (placeholder com iniciais), nome, cargo, setor e matrícula
- Gera um **código de barras** (CODE128) da matrícula
- Exporta um PNG por funcionário na pasta `output/`

## 🛠️ Tecnologias

- **Python 3**
- **Pillow** (processamento e composição de imagem)
- **python-barcode** (geração de código de barras)

## 🚀 Como rodar

```bash
git clone https://github.com/matheusnsi/badgeGenerator.git
cd badgeGenerator
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python badge_generator.py
```

Os crachás serão gerados em `output/cracha_<matricula>.png`.

## 📁 Estrutura

```
├── badge_generator.py    # script principal
├── requirements.txt      # dependências
└── output/               # crachás gerados (criada ao rodar)
```

---

Desenvolvido por **Matheus Nascimento Silveira** · [LinkedIn](https://linkedin.com/in/matheusnsi) · [GitHub](https://github.com/matheusnsi)
