# تسليم الكورس - 3 تاسكات

كل تاسك في مجلد لوحده، وله شرح مذاكرة بالمصري (`SHARH-AR.md`).

| المجلد | التاسك | الملفات المهمة |
|---|---|---|
| `task1-model-comparison/` | مقارنة موديلات | `compare_models.py` + `results-table.md` + `answers/` |
| `task2-chatbot/` | شات بوت LangChain | `app.py` (Gradio - المطلوب) و `streamlit_app.py` (نسخة Streamlit) |
| `task3-rag/` | مشروع الـ RAG | `ingest.py` + `rag.py` + `app.py` (Gradio) و `streamlit_app.py` |

## انهي ملف أشغّل؟

| عايز إيه | شغّل |
|---|---|
| نسخة الـ Gradio (اللي التاسك طالبها) | `python app.py` |
| نسخة الـ Streamlit | `streamlit run streamlit_app.py` |

## التشغيل السريع

```bash
pip install -r requirements.txt      # من جذر الريبو
export GOOGLE_API_KEY=...            # مفتاح Gemini من aistudio.google.com

# Task 1
cd task1-model-comparison && python compare_models.py

# Task 2
cd task2-chatbot && python app.py                 # أو: streamlit run streamlit_app.py

# Task 3
cd task3-rag && python ingest.py && python app.py # أو: streamlit run streamlit_app.py
```

## الاختبارات

```bash
cd task2-chatbot && python tests/test_memory.py
cd task3-rag     && python tests/test_grounding.py
```

## ملاحظات

- على Streamlit Community Cloud: المفاتيح بتتحط في **Secrets** في لوحة التحكم، مش في الريبو.
- Task 3 محتاج مجلد `chroma_db/` (موجود في الريبو) أو تشغّل `python ingest.py` تاني.
