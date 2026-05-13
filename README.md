Analisador de Documentos com IA

Ferramenta de linha de comando para análise de relatórios em PDF. Permite que analistas de negócio façam perguntas em linguagem natural sobre o conteúdo de um documento e obtenham insights estruturados juntamente com sugestões de perguntas de acompanhamento.

🚀 Requisitos

Python 3.8+

Chave de API da OpenAI

📦 Instalação

Clone o repositório:

git clone [https://github.com/AlmeidaCass/desafio_tecnico_ai_developer.git](https://github.com/AlmeidaCass/desafio_tecnico_ai_developer.git)
cd desafio_tecnico_ai_developer


Crie e ative um ambiente virtual:

python -m venv venv
source venv/bin/activate  # No Windows: .\venv\Scripts\activate


Instale as dependências:

pip install -r requirements.txt


Configure o ambiente:
Crie um ficheiro .env na raiz do projeto e adicione a sua chave:

OPENAI_API_KEY=sua_chave_aqui


🧠 Justificativa do Modelo

Utilizei o modelo gpt-4o-mini por ser a escolha mais equilibrada para esta tarefa:

Latência e Custo: É significativamente mais rápido e barato que o GPT-4o, ideal para ferramentas de BI de uso frequente.

Saída Estruturada: Possui suporte nativo para json_object, garantindo que a resposta siga rigorosamente o schema solicitado sem "alucinações" de formato.

Contexto: Com 128k de janela de contexto, suporta PDFs extensos sem necessidade de estratégias complexas de RAG para este desafio.

🛠️ Como Executar

python analyzer.py "caminho/do/arquivo.pdf" "Sua pergunta aqui"


🧪 Testes Realizados

Para garantir a robustez da solução, foram realizados testes com diferentes tipos de documentos:

Documento Curto: Validação da estrutura JSON e formatação Markdown.

Currículo Profissional: Teste de extração de entidades e dados estruturados em contexto médio.

Documento Denso (Teológico/Teórico): Validação de processamento de grande volume de texto (3.500+ tokens) e capacidade de síntese.

[!TIP]
Os logs detalhados de execução, incluindo tokens consumidos e custos estimados para cada teste, podem ser consultados em: TEST_RESULTS.md

📊 Formato de Saída (Exemplo)

{
  "type": "text",
  "text": "## Resumo...\n- Ponto 1...",
  "source": "arquivo.pdf",
  "suggestions": ["pergunta 1", "pergunta 2", "pergunta 3"]
}
