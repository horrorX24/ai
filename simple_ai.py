import g4f
from g4f.client import Client

MODEL_CANDIDATES = [
    "models/gemini-3-flash-preview",
    "models/gemini-2.5-flash",
    "models/gemini-flash-latest",
    "models/gemini-2.5-flash-lite",
    "gemini-3-flash-preview",
]


def request_with_fallback(client, user_input):
    errors = []

    for model_name in MODEL_CANDIDATES:
        try:
            response = client.chat.completions.create(
                model=model_name,
                provider=g4f.Provider.GeminiPro,
                messages=[{"role": "user", "content": user_input}],
            )
            return response, model_name
        except Exception as err:
            errors.append(f"{model_name}: {err}")

    error_report = "\n".join(errors)
    raise RuntimeError(f"All model attempts failed:\n{error_report}")


def simple_ai():
    print("--- Real Python AI (Powered by g4f) ---")
    print("Type 'exit' to quit.")
    
    client = Client()

    while True:
        user_input = input("\nYou: ").strip()
        
        if user_input.lower() == 'exit':
            print("Goodbye!")
            break
        
        if not user_input:
            continue

        try:
            print("AI is thinking...")
            response, used_model = request_with_fallback(client, user_input)
            
            ai_message = response.choices[0].message.content
            if ai_message:
                print(f"(Model: {used_model})")
                print(f"\nAI: {ai_message}")
            else:
                print("\nAI: (Empty response received. Please try again.)")
            
        except Exception as e:
            print(f"\nAI Error: {str(e)}")
            print("AI: I couldn't get a valid response from any configured model. Please try again.")

if __name__ == "__main__":
    simple_ai()
