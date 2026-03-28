# Store Analytics Dashboard

Dashboard interativo de análise de vendas construído com Python e Streamlit. Permite visualizar dados de vendas por produto de forma simples e direta.

![Dashboard Preview](docs/dashboard-preview.png)

---

## Funcionalidades

- Tabela com os dados de vendas
- Total geral de vendas em reais
- Gráfico de barras com vendas agrupadas por produto

---

## Tecnologias Utilizadas

| Tecnologia | Versão |
|------------|--------|
| Python | 3.12+ |
| Streamlit | 1.55.0 |
| Pandas | 2.3.3 |

---

## Como rodar localmente

**1. Clone o repositório**
```bash
git clone https://github.com/nanathdev/Store-Analytics-Dashboard.git
cd Store-Analytics-Dashboard
```

**2. Crie e ative o ambiente virtual**

Windows:
```powershell
python -m venv venv
venv\Scripts\activate
```

Linux/macOS:
```bash
python -m venv venv
source venv/bin/activate
```

**3. Instale as dependências**
```bash
pip install -r requirements.txt
```

**4. Rode o dashboard**
```bash
python -m streamlit run app.py
```

**5. Acesse no navegador**

Abra: [http://localhost:8501](http://localhost:8501)

---

## Estrutura do Projeto

```
store-analytics-dashboard/
├── docs/
│   └── dashboard-preview.png
├── app.py
├── vendas.csv
└── requirements.txt
```

---

## Licença

Este projeto está sob a licença MIT.
