# 🎨 Voice → Image Studio

Voice → Image Studio is a Streamlit web app that turns **your voice** or **uploaded audio files** into **AI-generated images**.

The app uses:
- **Whisper** (speech-to-text)
- **DALL·E 3** (image generation)

---

## 🚀 What This App Does

- 🎙 Record audio directly in the browser  
- 📂 Upload audio files (mp3 / wav / m4a)  
- 🤖 Convert voice → text using Whisper  
- 🎨 Create HD images using DALL·E 3  
- 🔁 Generate additional versions (variations)  
- 🕘 View image history (thumbnails)  
- 🪄 Automatic prompt builder  
- 🧪 Logging system (console + app.log)

---

## 🔐 Important: OpenAI API Keys

This project **does not include any API keys inside the code**.
You must create your own `.env` file:
```
OPENAI_API_KEY=your_key_here
```
---

## 📁 Project Structure

```
├── app.py
├── logging_config.py
├── requirements.txt
├── ui/
│   ├── recorder_ui.py
│   ├── upload_ui.py
│   ├── sidebar.py
│   └── status_bar.py
├── utils/
│   ├── image_utils.py
│   └── prompt_builder.py
└── README.md
```

---

## 📝 Examples 

<img width="1919" height="1018" alt="image_2025-11-15_12-35-59" src="https://github.com/user-attachments/assets/15aff9a5-b622-4a20-90c3-37e02ec0e986" />

<img width="1909" height="1011" alt="image_2025-11-15_12-36-33" src="https://github.com/user-attachments/assets/3f473657-e7ba-4b33-9abc-7f2f30067765" />

<img width="1904" height="1019" alt="image_2025-11-15_12-37-54" src="https://github.com/user-attachments/assets/45b7d585-5c6b-4cbe-9d79-d34e3365b3cd" />

<img width="1887" height="1010" alt="image_2025-11-15_13-05-51" src="https://github.com/user-attachments/assets/f776f345-9de6-46cc-970a-7539f84107e9" />

<img width="1886" height="1003" alt="image_2025-11-15_13-06-24" src="https://github.com/user-attachments/assets/97a2e6af-61fd-4a61-b740-b32695efa43d" />

<img width="1887" height="1004" alt="image_2025-11-15_13-09-46" src="https://github.com/user-attachments/assets/170053d1-dbe7-41af-a1cf-93947764835c" />


---

## 💡 Notes

- Logging is enabled:
  - to the console  
  - to `app.log`
- Thumbnails are used for fast history display  
- Variations reuse the same base prompt  
- Works with Python 3.10+
