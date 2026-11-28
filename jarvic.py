import sys
import os
import datetime
import time
import asyncio  
import ctypes
import wikipedia as wiki
import speech_recognition as sr
import edge_tts
import pygame
import pywhatkit
AUDIO_FILE = "reply.mp3"
VOICE_NAME = "ka-GE-GiorgiNeural" 
sys.stdout.reconfigure(encoding='utf-8')
sys.stdin.reconfigure(encoding='utf-8')
wiki.set_lang("ka")
wiki.set_user_agent("bot123")
def safe_print(text):
    try:
        sys.stdout.buffer.write((text + "\n").encode("utf-8", "replace"))
    except Exception:
        try:
            print(text.encode("ascii", "ignore").decode("ascii", "ignore"))
        except Exception:
            pass
def safe_init_pygame():
    try:
        if not pygame.mixer.get_init():
            pygame.mixer.init()
    except Exception as e:
        safe_print(f"[შეცდომა]: pygame mixer ვერ ჩაირთო: {e}")
def say_message(text):
    safe_print(f"--- ჯარვისი: {text}")
    try:
        safe_init_pygame()
        if os.path.exists(AUDIO_FILE):
            try:
                os.remove(AUDIO_FILE)
            except Exception:
                pass    
        communicate = edge_tts.Communicate(text, VOICE_NAME)
        asyncio.run(communicate.save(AUDIO_FILE))
        pygame.mixer.music.load(AUDIO_FILE)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)
        pygame.mixer.music.unload()
    except Exception as e:
        safe_print(f"[შეცდომა ლაპარაკისას]: {e}")
def listen_command():
    r = sr.Recognizer()
    r.dynamic_energy_threshold = True 
    with sr.Microphone() as source:
        safe_print("\n=== გისმენთ (ქართული ძრავი)... ===")
        r.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = r.listen(source, timeout=None, phrase_time_limit=7)
            text = r.recognize_google(audio, language='ka-GE')
            safe_print(f"[გაგონილი ტექსტი]: {text}")
            return text
        except sr.UnknownValueError:
            return ""
        except sr.RequestError as e:
            safe_print(f"Google API შეცდომა: {e}")
            return ""
        except Exception:
            return ""
#///////////////////////////////////////////////ბრძანებეი//////////////////////////////////////////////////////////////////////////////////////////
def do_this_message(message):
    m = message.lower().strip()

    # ელემენტარული მისალმება და გასაუბრება
    if "გამარჯობა" in m or "სალამი" in m:
        say_message("გამარჯობა ძმაო! რით შემიძლია დაგეხმარო?")

    elif "რა  შეგიძლაი " in m or "რის  გაკეთბა შეგიძლაი" in m:
        say_message("ამ  ეტაბზე მე  შეიმიძლაი კონკრეტულ კითხვებზე  პასუხის გაცემა  და  ასევე  ინტერნეტში ინფორმაცის მოძიება და  სიმღერის  და  აპლიკაციებსი გახსნა")

    elif "ვინ შეგქმან შენ" in  m:
        say_message("მე  ვარ  შექმნილი  მიუხაუზენის  მიერ")

    elif "როგორ ხარ" in m or "როგორ ხარო" in m:
        say_message("მადლობა, კარგად ვარ. შენ როგორ ხარ ძმაო? ")

    elif "დღეს  ჩემი  დის  დაბადების  დღეა" in m :
        say_message("გილოცავ  მარი  ბადაბების  დღეს  მრავალს  დაესწარი  გისურვებ  ყოველივე  კარგს")

    # დრო / საათი
    elif "საათი" in m or "დრო" in m:
        now = datetime.datetime.now().strftime("%H:%M")
        say_message(f"ახლა არის {now}")

    # იუთუბზე ჩართვა
    elif " გაუშვი " in m or "დაუკარი"  in m or "youtube "  in m:
        song = m.replace("გაუშვი", "").replace("დაუკარი", "").replace("youtube", "").strip()
        if song:
            say_message(f"ახლავე ჩავრთავ {song}-ს იუთუბზე")
            try:
                pywhatkit.playonyt(song)
            except Exception as e:
                say_message(f"ვერ ჩავრთე: {e}")
        else:
            say_message("რა სიმღერა ჩავრთო?")
    # ძებნა გუგლში
            query = m.replace("მოძებნე", "").replace("მოიძიე", "").replace("გუგლში", "").strip()
        if query:
            say_message(f"ვეძებ ინფორმაციას {query}-ს შესახებ")
            try:
                    pywhatkit.search(query)
            except Exception as e:
                say_message(f"ძებნისას დაფიქსირდა შეცდომა: {e}")
        else:
            say_message("რის მიძიება გსურთ?")
    #//////////////////////////////////ვიკიპედიაში ძებნა////////////////////////////////////////////////////
    elif "რას ნიშნავს" in m or "რა არის" in m  or "რას ნიშნავს სიტყვა " in m  or "სიტყვა " in m or "სად  იმყოფება " in m:
        query = m.replace("რას ნიშნავს", "").replace("რას ნიშნავს სიტყვა", "").replace("რა არის", "").replace("სიტყვა", ""). replace("სად  იმყოფება ", "").strip()
        if query.endswith("ს"):
            query = query[:-1] + "ი"
        if query:
            say_message(f"ვეძებ ინფორმაციას {query}-ს შესახებ")
            try:
                page = wiki.page(query)
                info = page.summary
                short_info = info[:1000] + "..." if len(info) > 1000 else info
                say_message(short_info)
            except Exception as e:
                say_message("მოხდა შეცდომა ძებნისას.")
    # ////////////////////////////////////////////////////////////////////////პროგრამების გახსნა//////////////////////////////
    elif "ქრომი" in m or "ბრაუზერი" in m:
        say_message("ვხსნი გუგლ ქრომს")
        try:
            os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
        except Exception:
            say_message("ქრომი ვერ ვიპოვე სტანდარტულ გზაზე.")
    #/////////////////////////////////////////////////////////////////////
    elif "ბლოკნოტი" in m or "ნოტები" in m:
        say_message("ვხსნი ბლოკნოტს")
        try:
            os.startfile("notepad.exe")
        except Exception:
            say_message("ბლოკნოტი ვერ გაიხსნა.")
  #////////////////////////////////////////////////////////////////
    elif "გახსენი vs kodi" in m or "გახსენი vs coodi" in m:
        say_message("ვხსნი ვიეს კოდს")
        try:
            os.startfile("code.exe")
        except Exception:
            say_message("ვიესს კოდი ვერ ვიპოვნე")

#////////////////////////////////////////////////////////////
    elif "შექმენი ახალი folder" in m or " შექმენი ახალი Folder" in m or "შექმენი ახალი საქალაქე" in m or "შექმენი ახალი საქაღალდე" in m or "new folder" in m or "NEW FOLDER" in m:
        say_message("ვქმნი ახალ საქაღალდეს")
        try:
               desktop = os.path.join(os.path.expanduser("~"), "Desktop")
               print(desktop)
               os.makedirs(os.path.join(desktop, "ახალი საქაღალდე"), exist_ok=True)
        except Exception:
            say_message("ვიესს კოდი ვერ ვიპოვნე")

#//////////////////////////////////////////////////////////////////////////////////////
    elif "მაჩვენე" in m or "გახსნი" in m:
        filename = m.replace("მაჩვენე ", "").replace("გახსენ", "").replace("გახსნი", "").strip()
        say_message("ვხსნი ფოლდესრ")
        try:
             os.startfile(r"C:\Users\MATHIAS\Desktop\{filename}")
        except Exception:
            say_message("ვიესს კოდი ვერ ვიპოვნე")
    # გამორთვა
    elif "ნახვამდის" in m or "გამოირთე" in m or "გამორთვა" in m:
        say_message("ნახვამდის ძმაო, დროებით!")
        sys.exit()
    else:
        if m:
            say_message("ეს ბრძანება ჯერ არ ვიცი. შეგიძლიათ სხვა რამ მითხრათ?")


# --- მთავარი ციკლი ---
def main():
    safe_print("--- ჯარვისი: იწყება ჩატვირთვა... ---")
    safe_init_pygame()
    say_message("გამარჯობა სერ")

    # სახელის სხვადასხვა ვარიანტები ფილტრაციისთვის
    name_variants = ["ჯარვის", "ჯიმა", "ჯარვისი", "ჯავის"]

    while True:
        phrase = listen_command()
        if not phrase:
            continue

        phrase_lower = phrase.lower()
        has_name = any(variant in phrase_lower for variant in name_variants)
        
        actual_command = phrase_lower
        for variant in name_variants:
            actual_command = actual_command.replace(variant, "")
        actual_command = actual_command.strip()
        
        # 1. თუ პირდაპირ თქვი ბრძანება სახელით
        if actual_command:
            do_this_message(actual_command)
            
        # 2. თუ მარტო სახელი დაუძახე
        elif has_name:
            say_message("გისმენთ, რა გავაკეთო?")
            next_phrase = listen_command()
            if next_phrase:
                for variant in name_variants:
                    next_phrase = next_phrase.lower().replace(variant, "")
                do_this_message(next_phrase.strip())


if __name__ == "__main__":
    main()



   