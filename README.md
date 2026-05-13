Analisador de Documentos com IA

Ferramenta de linha de comando para análise de relatórios em PDF. Permite que analistas de negócio façam perguntas em linguagem natural sobre o conteúdo de um documento e obtenham insights estruturados juntamente com sugestões de perguntas de acompanhamento.

Requisitos

Python 3.8+

Chave de API da OpenAI

Instalação

Clone o repositório:

git clone <URL_DO_SEU_REPOSITORIO>
cd desafio_tecnico_ai_developer


Crie e ative um ambiente virtual (recomendado):

python -m venv venv
source venv/bin/activate  # No Windows use: venv\Scripts\activate


Instale as dependências:

pip install -r requirements.txt


Configure as credenciais:
Crie um arquivo .env na raiz do projeto e adicione sua chave de API:

OPENAI_API_KEY=sk-sua-chave-api-aqui


Justificativa da Escolha do Modelo

Para este desafio, optei pela utilização do modelo gpt-4o-mini. A escolha baseia-se em três pilares:

Custo-benefício: Possui uma relação de valor excelente para tarefas de extração e estruturação de texto em comparação com os modelos maiores.

Janela de Contexto: Comporta até 128k tokens, o que é mais do que suficiente para processar relatórios gerenciais extensos em PDF em uma única chamada.

Suporte Nativo a JSON: O modelo lida de forma extremamente consistente com o modo json_object e instruções rigorosas de formatação de saída, garantindo que o retorno cumpra estritamente o schema exigido pelo desafio sem quebras de código.

Como Executar

Execute o script passando o caminho do PDF e a pergunta desejada como argumentos:

python analyzer.py "caminho/para/seu/relatorio.pdf" "Qual foi o faturamento total no último trimestre?"


Exemplo de Retorno

A saída padrão (STDOUT) retornará estritamente um JSON parseável:

{
  "type": "text",
  "text": "## Faturamento do Último Trimestre\n\nO faturamento total no **último trimestre** foi de **R$ 1.500.000,00**.\n\n### Detalhes:\n- Janeiro: R$ 400.000,00\n- Fevereiro: R$ 500.000,00\n- Março: R$ 600.000,00",
  "source": "relatorio.pdf",
  "suggestions": [
    "Qual foi o produto mais vendido no trimestre?",
    "Houve redução de custos em fevereiro?",
    "Qual a previsão de faturamento para o próximo trimestre?"
  ]
}


Nota: O script também calcula e exibe no STDERR o custo estimado da chamada da API e a contagem de tokens processados, separando métricas técnicas da resposta final exigida.