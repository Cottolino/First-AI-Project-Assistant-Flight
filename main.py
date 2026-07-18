"""
AI Assistant Flight - Main Application
A Python chatbot for flight assistance using OpenAI
"""

import os
import json
from openai import OpenAI
from dotenv import load_dotenv

# Carica le variabili d'ambiente dal file .env
load_dotenv()

# Dati mock per i prezzi dei biglietti aerei
TICKET_PRICES = {
    "Roma": {"Milano": 89.99, "Napoli": 59.99, "Venezia": 79.99, "Firenze": 69.99},
    "Milano": {"Roma": 89.99, "Napoli": 109.99, "Venezia": 49.99, "Firenze": 59.99},
    "Napoli": {"Roma": 59.99, "Milano": 109.99, "Venezia": 129.99, "Firenze": 99.99},
    "Venezia": {"Roma": 79.99, "Milano": 49.99, "Napoli": 129.99, "Firenze": 69.99},
    "Firenze": {"Roma": 69.99, "Milano": 59.99, "Napoli": 99.99, "Venezia": 69.99},
    "Parigi": {"Roma": 149.99, "Milano": 139.99, "Londra": 89.99, "Madrid": 119.99},
    "Londra": {"Roma": 159.99, "Milano": 149.99, "Parigi": 89.99, "Madrid": 129.99},
    "Madrid": {"Roma": 139.99, "Milano": 129.99, "Parigi": 119.99, "Londra": 129.99},
    "New York": {"Roma": 599.99, "Milano": 589.99, "Parigi": 549.99, "Londra": 499.99},
    "Tokyo": {"Roma": 899.99, "Milano": 879.99, "Parigi": 849.99, "Londra": 799.99}
}


def get_ticket_price(origin: str, destination: str) -> dict:
    """
    Ottiene il prezzo di un biglietto aereo da una città di origine a una destinazione.
    
    Args:
        origin: Città di partenza
        destination: Città di destinazione
        
    Returns:
        dict: Dizionario contenente il prezzo e le informazioni sul volo
    """
    origin = origin.strip().title()
    destination = destination.strip().title()
    
    if origin not in TICKET_PRICES:
        return {
            "error": f"Città di origine '{origin}' non trovata nel database.",
            "available_origins": list(TICKET_PRICES.keys())
        }
    
    if destination not in TICKET_PRICES[origin]:
        return {
            "error": f"Nessun volo disponibile da {origin} a {destination}.",
            "available_destinations": list(TICKET_PRICES[origin].keys())
        }
    
    price = TICKET_PRICES[origin][destination]
    return {
        "origin": origin,
        "destination": destination,
        "price": price,
        "currency": "EUR",
        "message": f"Il prezzo del biglietto da {origin} a {destination} è €{price:.2f}"
    }


# Definizione del tool per OpenAI
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_ticket_price",
            "description": "Ottiene il prezzo di un biglietto aereo da una città di origine a una destinazione specifica",
            "parameters": {
                "type": "object",
                "properties": {
                    "origin": {
                        "type": "string",
                        "description": "La città di partenza, es. Roma, Milano, Parigi"
                    },
                    "destination": {
                        "type": "string",
                        "description": "La città di destinazione, es. Milano, Roma, Londra"
                    }
                },
                "required": ["origin", "destination"]
            }
        }
    }
]


def run_chatbot():
    """Esegue il chatbot con OpenAI e gestisce le function calls."""
    
    # Inizializza il client OpenAI
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "your_openai_api_key_here":
        print("❌ ERRORE: API key OpenAI non configurata!")
        print("Per favore, modifica il file .env e inserisci la tua API key OpenAI.")
        print("OPENAI_API_KEY=your_actual_api_key")
        return
    
    client = OpenAI(api_key=api_key)
    
    # Messaggio di sistema per configurare il comportamento del chatbot
    messages = [
        {
            "role": "system",
            "content": """Sei un assistente virtuale per la prenotazione di voli aerei. 
            Il tuo nome è AI Assistant Flight. Sei gentile, professionale e aiuti gli utenti 
            a trovare informazioni sui prezzi dei biglietti aerei. Quando un utente chiede 
            il prezzo di un volo, usa la funzione get_ticket_price per fornire informazioni accurate.
            Rispondi sempre in italiano."""
        }
    ]
    
    print("🛫 Benvenuto in AI Assistant Flight!")
    print("Sono il tuo assistente virtuale per i voli aerei.")
    print("Chiedimi il prezzo di un volo o qualsiasi informazione sui viaggi.")
    print("Digita 'esci' per terminare la conversazione.\n")
    
    while True:
        # Input utente
        user_input = input("Tu: ").strip()
        
        if user_input.lower() in ['esci', 'exit', 'quit', 'bye']:
            print("\n✈️ Grazie per aver usato AI Assistant Flight. Buon viaggio!")
            break
        
        if not user_input:
            continue
        
        # Aggiungi il messaggio dell'utente alla conversazione
        messages.append({"role": "user", "content": user_input})
        
        try:
            # Prima chiamata all'API OpenAI
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages,
                tools=tools,
                tool_choice="auto"
            )
            
            response_message = response.choices[0].message
            tool_calls = response_message.tool_calls
            
            # Aggiungi la risposta dell'assistente ai messaggi
            messages.append(response_message)
            
            # Gestisci le function calls se presenti
            if tool_calls:
                for tool_call in tool_calls:
                    function_name = tool_call.function.name
                    function_args = json.loads(tool_call.function.arguments)
                    
                    # Esegui la funzione appropriata
                    if function_name == "get_ticket_price":
                        function_response = get_ticket_price(
                            origin=function_args.get("origin"),
                            destination=function_args.get("destination")
                        )
                    else:
                        function_response = {"error": "Funzione non riconosciuta"}
                    
                    # Aggiungi il risultato della funzione ai messaggi
                    messages.append({
                        "tool_call_id": tool_call.id,
                        "role": "tool",
                        "name": function_name,
                        "content": json.dumps(function_response)
                    })
                
                # Seconda chiamata per ottenere la risposta finale
                second_response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=messages
                )
                
                final_message = second_response.choices[0].message.content
                messages.append({"role": "assistant", "content": final_message})
                print(f"\nAssistente: {final_message}\n")
            else:
                # Risposta diretta senza function call
                print(f"\nAssistente: {response_message.content}\n")
        
        except Exception as e:
            print(f"\n❌ Errore: {str(e)}\n")
            if "api_key" in str(e).lower():
                print("Verifica che l'API key nel file .env sia corretta.\n")


def main():
    """Main function to run the AI Assistant Flight application."""
    run_chatbot()


if __name__ == "__main__":
    main()
