# 🎵 API Busca Músicas

Uma aplicação web simples e elegante para buscar letras de músicas usando a API [lyrics.ovh](https://lyrics.ovh). Desenvolvida com Python e Streamlit.

## ✨ Funcionalidades

- 🔍 Busca de letras por artista e nome da música
- 🎨 Interface moderna e responsiva
- ⚡ Carregamento rápido com feedback visual
- 📋 Opção para copiar a letra encontrada
- 🛡️ Tratamento robusto de erros
- 📱 Design otimizado para mobile

## 🚀 Como usar

### Pré-requisitos

- Python 3.13+
- Poetry (para gerenciamento de dependências)


## 🛠️ Tecnologias utilizadas

- **Python 3.13** - Linguagem principal
- **Streamlit** - Framework web para interface
- **Requests** - Biblioteca para requisições HTTP
- **Poetry** - Gerenciamento de dependências
- **API lyrics.ovh** - Fonte das letras das músicas

## 📁 Estrutura do projeto

```
API-Busca-Musicas/
├── src/
│   └── app.py              # Aplicação principal
├── tests/
│   └── testes.ipynb        # Notebook de testes
├── .gitignore              # Arquivos ignorados pelo Git
├── pyproject.toml          # Configurações do Poetry
├── poetry.lock             # Lock das dependências
└── README.md               # Este arquivo
```

## 🎯 Como funciona

1. O usuário digita o nome do artista e da música
2. A aplicação faz uma requisição para a API lyrics.ovh
3. Se encontrada, a letra é exibida em uma área de texto
4. O usuário pode copiar a letra ou fazer uma nova busca

### Testando a API

Use o notebook `tests/testes.ipynb` para testar diferentes endpoints e funcionalidades.

## 📝 Exemplos de uso

- **Artista**: Coldplay, **Música**: Yellow
- **Artista**: Ed Sheeran, **Música**: Shape of You
- **Artista**: The Beatles, **Música**: Hey Jude

## 🤝 Contribuindo

Sinta-se à vontade para contribuir com melhorias:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request

## 👨‍💻 Autor

**Tiago Reis**
- Email: contactreis44@gmail.com

## 🙏 Agradecimentos

- [lyrics.ovh](https://lyrics.ovh) pela API gratuita de letras
- Comunidade Python e Streamlit pelo excelente ecossistema

---

⭐ Se este projeto foi útil para você, considere dar uma estrela no repositório!
