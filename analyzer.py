import os
import json
import argparse
from pypdf import PdfReader
from dotenv import load_dotenv
from openai import OpenAI

# Carrega variáveis de ambiente (.env)
load_dotenv()

# Inicializa o client da OpenAI usando a chave da variável de ambiente
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Tabela de preços do gpt-4o-mini (em dólares por milhão de tokens)
PRICE_PER_1M_INPUT_TOKENS = 0.150
PRICE_PER_1M_OUTPUT_TOKENS = 0.600

def extract_text_from_pdf(pdf_path):
    """Extrai texto de um arquivo PDF local."""
    try:
        reader = PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text.strip()
    except Exception as e:
        raise Exception(f"Erro ao ler o arquivo PDF: {e}")

def calculate_cost(usage):
    """Calcula o custo estimado da chamada na API."""
    input_cost = (usage.prompt_tokens / 1_000_000) * PRICE_PER_1M_INPUT_TOKENS
    output_cost = (usage.completion_tokens / 1_000_000) * PRICE_PER_1M_OUTPUT_TOKENS
    return input_cost + output_cost

def analyze_document(pdf_path, question):
    """Envia o texto do PDF e a pergunta para a OpenAI e retorna o JSON estruturado."""
    
    filename = os.path.basename(pdf_path)
    document_text = extract_text_from_pdf(pdf_path)
    
    if not document_text:
         raise ValueError("Não foi possível extrair texto do PDF fornecido.")

    # System prompt rigoroso para forçar o output JSON exato solicitado no desafio
    system_prompt = f"""
    Você é um assistente de BI especializado em analisar relatórios.
    Responda à pergunta do usuário com base EXCLUSIVAMENTE no texto do documento fornecido.
    
    Sua resposta deve ser OBRIGATORIAMENTE um objeto JSON válido, sem nenhum texto adicional fora do objeto.
    A estrutura do JSON deve ser estritamente esta:
    {{
      "type": "text",
      "text": "<sua resposta formatada em Markdown com títulos, listas e destaques>",
      "source": "{filename}",
      "suggestions": ["<pergunta de acompanhamento 1>", "<pergunta de acompanhamento 2>", "<pergunta de acompanhamento 3>"]
    }}
    
    Atenção: A chave "suggestions" deve conter exatamente 3 perguntas.
    """

    user_prompt = f"Texto do Documento:\n{document_text}\n\nPergunta do usuário: {question}"

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format={ "type": "json_object" },
            temperature=0.3 # Temperatura baixa para respostas mais factuais
        )

        response_content = response.choices[0].message.content
        usage = response.usage
        
        # Validando se é um JSON parseável
        json_data = json.loads(response_content)
        
        cost = calculate_cost(usage)
        
        return json_data, cost, usage

    except json.JSONDecodeError:
        raise Exception("A API não retornou um JSON válido.")
    except Exception as e:
        raise Exception(f"Erro na comunicação com a API da OpenAI: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Analisador de Documentos com IA")
    parser.add_argument("pdf_path", help="Caminho local para o arquivo PDF")
    parser.add_argument("question", help="Pergunta em linguagem natural sobre o documento")
    
    args = parser.parse_args()

    try:
        resultado_json, custo, uso = analyze_document(args.pdf_path, args.question)
        
        # Imprime APENAS o JSON no output padrão, conforme requisito (sem texto fora do objeto)
        print(json.dumps(resultado_json, indent=2, ensure_ascii=False))
        
        # Imprime as métricas de custo no STDERR para não sujar o JSON do STDOUT
        import sys
        print(f"\n--- Métricas de Uso (Bônus) ---", file=sys.stderr)
        print(f"Tokens Input: {uso.prompt_tokens}", file=sys.stderr)
        print(f"Tokens Output: {uso.completion_tokens}", file=sys.stderr)
        print(f"Custo Estimado: ${custo:.6f} USD", file=sys.stderr)

    except Exception as e:
        print(json.dumps({"error": str(e)}))