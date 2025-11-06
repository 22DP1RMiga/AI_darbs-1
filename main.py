# Ralfs Migals DP4-1

import os
import re
from openai import OpenAI
from dotenv import load_dotenv

# Izdzēš iepriekš izvadīto
os.system('cls')

# ANSI krāsu kodi
RESET = '\033[0m'
RED = '\033[91m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
CYAN = '\033[96m'

# Ielādē un piešķir konstantam mainīgajam API atslēgu no .env faila
load_dotenv()

# Inicializē OpenAI klientu ar Hugging Face API atslēgu
client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.environ["HUGGINGFACE_API_KEY"],
)

# Nolasa tekstu no input.txt faila. "r" režīms lasīšanai un UTF-8 kodējums
with open("input.txt", "r", encoding="utf-8") as f:
    user_text = f.read().strip()

# Pārbauda, vai teksts nav tukšs
if not user_text:
    raise ValueError("input.txt is empty")

print(f"{GREEN}Teksts ir veiksmīgi ielādēts!{RESET}")
print(f"{YELLOW}Teksta garums: {len(user_text)} rakstzīmes{RESET}\n")

# Funkcija, lai noņemtu <think> tagus un attīrītu tekstu
def remove_think_tags(text):
    """Noņem <think> sadaļu un atgriež tīru tekstu"""
    if not text:
        return text
    
    # Noņem <think> sadaļu ar visu saturu starp tiem
    clean_txt = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
    
    # Noņem atsevišķus <think> vai </think> tagus, ja tie palikuši
    clean_txt = re.sub(r"</?think>", "", clean_txt)
    
    # Noņem liekās atstarpes un tukšās rindas
    clean_txt = re.sub(r"\n\s*\n", "\n\n", clean_txt)
    
    return clean_txt.strip()

# Funkcija, lai iegūtu atbildi no modeļa ar drošiem fallbackiem
def get_model_response(prompt, model="MiniMaxAI/MiniMax-M2:novita"):
    try:
        completion = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}]
        )
        msg = completion.choices[0].message

        if hasattr(msg, "content"):
            text = msg.content
        elif isinstance(msg, dict):
            content = msg.get("content")
            if isinstance(content, dict):
                text = content.get("text") or content.get("content") or ""
            else:
                text = content or ""
        else:
            text = str(completion)

        # Attīra tekstu no <think> sadaļas
        return remove_think_tags(text)

    except Exception as e:
        return f"[Kļūda saņemot atbildi no modeļa]: {e}"

# ----- TEKSTA APKOPOŠANA ---------------------------------------------------
print(f"{CYAN}----- TEKSTA APKOPOŠANA -----{RESET}")

# Veic teksta apkopošanu
print(f"{GREEN}Apkopoju tekstu...{RESET}")

summarization_prompt = f"""
Apkopojiet šo tekstu latviešu valodā, izceļot galvenos punktus un svarīgāko informāciju. 
Apkopojumam jābūt kodolīgam un informatīvam.

Teksts:
{user_text}
"""

# Izmanto summarization ar attīrīšanu
summary_response = get_model_response(summarization_prompt)

# Izvada apkopojumu
print(f"{CYAN}\n--- TEKSTA APKOPOJUMS ---{RESET}")
print(summary_response)

# ----- LIETOTĀJU IEVADES PĀRBAUDE ---------------------------------------------------
print(f"{CYAN}\n----- LIETOTĀJU IEVADES PĀRBAUDE -----{RESET}")

# Lietotājs ievada, cik atslēgvārdus un jautājumus ģenerēt
while True:
    try:
        num_keywords = int(input("Cik atslēgvārdus izvadīt par tekstu? "))
        if num_keywords <= 0:
            print(f"{RED}Lūdzu ievadi pozitīvu veselu skaitli!{RESET}\n")
            continue
        else:
            break        
    except ValueError:
        print(f"{RED}Lūdzu ievadi derīgu pozitīvu veselu skaitli! {RESET}\n")

# Lietotājs ievada, cik viktorīnas jautājumus ģenerēt
while True:
    try:
        num_questions = int(input("Cik viktorīnas jautājumus ģenerēt? "))
        if num_questions <= 0:
            print(f"{RED}Lūdzu ievadi pozitīvu veselu skaitli!{RESET}\n")
            continue
        else:
            break        
    except ValueError:
        print(f"{RED}Lūdzu ievadi derīgu pozitīvu veselu skaitli! {RESET}\n")

# ----- ATSLĒGVĀRDU UN VIKTORĪNAS ĢENERĒŠANA --------------------------------
print(f"{CYAN}\n----- ATSLĒGVĀRDU UN VIKTORĪNAS ĢENERĒŠANA -----{RESET}")

# Ģenerē atslēgvārdus un viktorīnas jautājumus, izmantojot modeli
keywords_prompt = f"Izveido {num_keywords} atslēgvārdus par šo tekstu:\n\n{user_text}"
questions_prompt = (
    f"Izveido {num_questions} viktorīnas jautājumus par šo tekstu.\n"
    f"Katram jautājumam jābūt ar 4 atbilžu variantiem (A, B, C, D), "
    f"un zem katra jautājuma norādi pareizo atbildi šādā formātā: 'Pareizā atbilde: C'.\n"
    f"Lūdzu savieto atbildes tā, lai atbilžu burti neatkārtotos vairāk kā divas reizes pēc kārtas.\n\n"
    f"Teksts:\n{user_text}"
)

print(f"{GREEN}Ģenerēju atslēgvārdus...{RESET}")
# Veic pieprasījumus uz modeli, lai ģenerētu atslēgvārdus
keywords_response = get_model_response(keywords_prompt)

print(f"{GREEN}Ģenerēju viktorīnas jautājumus...{RESET}")
# Veic pieprasījumus uz modeli, lai ģenerētu viktorīnas jautājumus
questions_response = get_model_response(questions_prompt)

# Izvada ģenerētos atslēgvārdus un jautājumus
print(f"{CYAN}\n--- ĢENERĒTIE ATSLĒGVĀRDI ---{RESET}")
print(keywords_response)
print(f"{CYAN}\n--- ĢENERĒTIE VIKTORĪNAS JAUTĀJUMI ---{RESET}")
print(questions_response)