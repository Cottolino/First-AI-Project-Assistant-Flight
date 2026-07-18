# AI Assistant Flight ✈️

Un chatbot intelligente per assistenza sui voli aerei, powered by OpenAI.

## 📋 Descrizione

AI Assistant Flight è un chatbot che utilizza l'API di OpenAI per fornire assistenza nella ricerca di informazioni sui voli aerei. Il bot include la funzionalità di **function calling** per recuperare i prezzi dei biglietti aerei da un database mock.

## 🚀 Funzionalità

- **Chatbot conversazionale**: Interazione naturale in italiano
- **Ricerca prezzi voli**: Tool `get_ticket_price` per ottenere prezzi dei biglietti
- **Database mock**: Include prezzi per varie destinazioni europee e internazionali
- **Function calling OpenAI**: Integrazione avanzata con GPT-4

## 🗺️ Destinazioni Disponibili

Il database mock include voli tra le seguenti città:
- **Italia**: Roma, Milano, Napoli, Venezia, Firenze
- **Europa**: Parigi, Londra, Madrid
- **Internazionale**: New York, Tokyo

## 📦 Installazione

1. **Clona o scarica il progetto**

2. **Crea un ambiente virtuale:**
```powershell
python -m venv venv
```

3. **Attiva l'ambiente virtuale:**
   - Windows: 
   ```powershell
   .\venv\Scripts\activate
   ```
   - Linux/Mac: 
   ```bash
   source venv/bin/activate
   ```

4. **Installa le dipendenze:**
```powershell
pip install -r requirements.txt
```

5. **Configura l'API key di OpenAI:**
   - Apri il file `.env`
   - Sostituisci `your_openai_api_key_here` con la tua API key OpenAI:
   ```
   OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxx
   ```

## 🎮 Utilizzo

Esegui il chatbot:
```powershell
python main.py
```

### Esempi di conversazione:

```
Tu: Ciao!
Assistente: Ciao! Sono AI Assistant Flight, il tuo assistente virtuale...

Tu: Quanto costa un volo da Roma a Milano?
Assistente: Il prezzo del biglietto da Roma a Milano è €89.99

Tu: E da Napoli a Venezia?
Assistente: Il prezzo del biglietto da Napoli a Venezia è €129.99
```

Digita `esci` per terminare la conversazione.

## 🛠️ Struttura del Progetto

```
AI Assistant Flight/
├── main.py              # Script principale con chatbot e function calling
├── requirements.txt     # Dipendenze Python
├── .env                 # Configurazione API key (da personalizzare)
├── .env.example         # Template per configurazione
├── .gitignore          # File da ignorare in Git
└── README.md           # Questo file
```

## 🔧 Requisiti

- Python 3.8 o superiore
- Account OpenAI con API key
- Connessione internet

## 📚 Dipendenze

- `openai>=1.0.0` - SDK ufficiale OpenAI
- `python-dotenv>=1.0.0` - Gestione variabili d'ambiente

## 🔑 API Key OpenAI

Per ottenere una API key:
1. Vai su [platform.openai.com](https://platform.openai.com)
2. Crea un account o effettua il login
3. Vai su API keys nella sezione del tuo account
4. Crea una nuova API key
5. Copia la key nel file `.env`

**⚠️ Importante**: Non condividere mai la tua API key e non caricarla su repository pubblici!

## 🎯 Come Funziona

1. Il chatbot utilizza GPT-4 di OpenAI per comprendere le richieste dell'utente
2. Quando viene richiesto un prezzo, OpenAI riconosce automaticamente la necessità di chiamare la funzione `get_ticket_price`
3. La funzione cerca nel database mock e restituisce il prezzo
4. OpenAI formula una risposta naturale all'utente con le informazioni ottenute

## 🤝 Contributi

Contributi sono benvenuti! Sentiti libero di aprire issue o pull request.

## 📄 Licenza

MIT License
# First-AI-Project-Assistant-Flight
