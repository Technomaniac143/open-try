import os
from swarm import Swarm
from agents import supervisor_agent
import dotenv
from openai import OpenAI

dotenv.load_dotenv()

openai_client = OpenAI(
    api_key=os.environ.get("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
client = Swarm(client=openai_client)

def run_demo():
    print("="*80)
    print("PolicyFlow AI: Transparent Multi-Agent RAG Demo")
    print("="*80)
    
    demo_input = "I have already worked remotely for three days this week and need emergency leave tomorrow. Am I eligible, and what should I tell my manager?"
    
    print(f"\n[User]: {demo_input}\n")
    print("-" * 80)
    
    messages = [{"role": "user", "content": demo_input}]
    current_agent = supervisor_agent
    
    try:
        response = client.run(
            agent=current_agent,
            messages=messages,
            debug=False
        )
        
        # Display the final output
        final_message = response.messages[-1]['content']
        if final_message:
            print("\n[Final Output]:")
            print(final_message)
            
    except Exception as e:
        print(f"\n[Error]: The pipeline encountered an error: {e}")
        print("Fallback to Supervisor error recovery...")

if __name__ == "__main__":
    if not os.environ.get("GEMINI_API_KEY"):
        print("WARNING: GEMINI_API_KEY is not set. Please set it in a .env file or environment variable to run the demo.")
    else:
        run_demo()
