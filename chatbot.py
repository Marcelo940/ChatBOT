#!/usr/bin/env python3
"""
ChatBot com IA - Assistente de Carreira Tech
Desenvolvido para demonstração de habilidades em Python e IA
"""

import os
import openai
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

class AIChatBot:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.setup_openai()
        self.conversation_history = []
        
    def setup_openai(self):
        """Configura a API da OpenAI"""
        if not self.api_key:
            print("🔑 MODO DEMO: Sem API Key - usando respostas simuladas")
            self.demo_mode = True
        else:
            openai.api_key = self.api_key
            self.demo_mode = False
    
    def get_ai_response(self, user_input):
        """Obtém resposta da OpenAI ou modo demo"""
        if self.demo_mode:
            return self.get_demo_response(user_input)
        
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Você é um assistente útil especializado em programação e carreira tech."},
                    {"role": "user", "content": user_input}
                ],
                max_tokens=150,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception:
            return self.get_demo_response(user_input)
    
    def get_demo_response(self, user_input):
        """Respostas inteligentes simuladas"""
        responses = {
            'saudacao': "Olá! Sou um chatbot com integração OpenAI. 👋",
            'python': "Python é excelente para IA e automação! 🐍",
            'carreira': "Projetos no GitHub são essenciais para demonstrar habilidades! 💼",
            'ia': "IA e Machine Learning estão em alta! 🤖",
            'github': "GitHub é seu portfólio profissional! 📁",
            'projetos': "Projetos práticos mostram suas habilidades! 🔧",
            'default': "Interessante! Posso ajudar com Python, IA ou carreira tech. 💡"
        }
        
        input_lower = user_input.lower()
        if any(p in input_lower for p in ['oi', 'olá']): return responses['saudacao']
        elif any(p in input_lower for p in ['python']): return responses['python']
        elif any(p in input_lower for p in ['carreira', 'emprego']): return responses['carreira']
        elif any(p in input_lower for p in ['ia', 'inteligência']): return responses['ia']
        elif any(p in input_lower for p in ['github']): return responses['github']
        elif any(p in input_lower for p in ['projeto']): return responses['projetos']
        else: return responses['default']
    
    def start_chat(self):
        """Inicia a conversação"""
        print("🤖 CHATBOT IA - ASSISTENTE TECH")
        print("=" * 50)
        
        if self.demo_mode:
            print("🔑 MODO DEMO ATIVADO")
            print("💡 Para IA real: Configure OPENAI_API_KEY no .env")
        else:
            print("✅ OpenAI API configurada!")
        
        print("=" * 50)
        print("Comandos: 'sair', 'limpar'")
        print("=" * 50)
        
        while True:
            try:
                user_input = input("\n👤 Você: ").strip()
                
                if user_input.lower() == 'sair':
                    print("🤖 Até logo! 🚀")
                    break
                elif user_input.lower() == 'limpar':
                    self.conversation_history = []
                    print("🤖 Histórico limpo!")
                    continue
                elif not user_input:
                    continue
                
                response = self.get_ai_response(user_input)
                print(f"🤖 IA: {response}")
                
            except KeyboardInterrupt:
                print("\n🤖 Conversa encerrada!")
                break

def main():
    bot = AIChatBot()
    bot.start_chat()

if __name__ == "__main__":
    main()