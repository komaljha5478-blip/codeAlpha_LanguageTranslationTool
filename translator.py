from tkinter import *
from tkinter import ttk
from deep_translator import GoogleTranslator

def translate_text():
    text = input_text.get("1.0", END).strip()
    source = source_lang.get()
    target = target_lang.get()

    try:
        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        output_text.delete("1.0", END)
        output_text.insert(END, translated)

    except Exception as e:
        output_text.delete("1.0", END)
        output_text.insert(END, str(e))

root = Tk()
root.title("Language Translation Tool")
root.geometry("600x500")

Label(root, text="Enter Text").pack()

input_text = Text(root, height=6, width=60)
input_text.pack()

Label(root, text="Source Language").pack()
source_lang = ttk.Combobox(root, values=["auto", "en", "hi", "fr", "es"])
source_lang.set("auto")
source_lang.pack()

Label(root, text="Target Language").pack()
target_lang = ttk.Combobox(root, values=["en", "hi", "fr", "es"])
target_lang.set("hi")
target_lang.pack()

Button(root, text="Translate", command=translate_text).pack(pady=10)

Label(root, text="Translated Text").pack()

output_text = Text(root, height=6, width=60)
output_text.pack()

root.mainloop()
