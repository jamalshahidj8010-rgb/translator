import speech_recognition as sr
from deep_translator import GoogleTranslator

def main():
    recognizer = sr.Recognizer()

    print("Choose input method:")
    print("1. Speak using Microphone")
    print("2. Type text manually")

    choice = input("Enter 1 or 2: ")

    if choice == "1":
        try:
            with sr.Microphone() as source:
                print("🎤 Please start speaking in English...")
                audio = recognizer.listen(source)

                # Convert speech to text
                text = recognizer.recognize_google(audio, language="en")
                print(f"👉 You said: {text}")

                # Translate English → Marathi
                translated = GoogleTranslator(source="en", target="mr").translate(text)
                print(f"🌍 Translation in Marathi: {translated}")

        except sr.UnknownValueError:
            print("❌ Sorry, could not understand the audio. Try again.")
        except sr.RequestError:
            print("❌ Speech Recognition service is not available.")
        except Exception as e:
            print(f"⚠️ Error: {e}")

    elif choice == "2":
        text = input("✍ Please type a sentence in English: ")
        translated = GoogleTranslator(source="en", target="mr").translate(text)
        print(f"🌍 Translation in Marathi: {translated}")

    else:
        print("⚠️ Invalid choice. Please restart.")

if __name__ == "__main__":
    main()
