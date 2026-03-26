from .graph import app

result = app.invoke({
    "question": "how does AgriWatch detect diseases?",
    "document": [],
    "answer": "",
    "is_relevant": False
})

print(result["answer"])