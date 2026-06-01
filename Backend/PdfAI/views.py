from rest_framework.views import APIView
from rest_framework.response import Response
import os
from .Vector_Store import ingest
from chatbot.graph import app
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
#UploadView
@method_decorator(csrf_exempt, name="dispatch")
class UploadPdf(APIView):
    def post(self, request):
        pdf_file = request.FILES.get('pdf_file')
        if not pdf_file:
            return JsonResponse({"error": "No PDF file provided"}, status=400)
        #save pdf to disk
        os.makedirs("uploads", exist_ok=True)
        pdf_path = f"uploads/{pdf_file.name}"
        with open(pdf_path, 'wb') as f:
            for chunk in pdf_file.chunks():
                f.write(chunk)
        #now pass path to ingest
        ingest(pdf_path, reset=True)
        return JsonResponse({"message": "PDF uploaded successfully"})
# ChatView — use APIView so request.data works for JSON (e.g. Postman)
@method_decorator(csrf_exempt, name="dispatch")
class ChatView(APIView):
    def post(self, request):
        question = request.data.get("question")
        thread_id = request.data.get("thread_id", "default")
        if not question:
            return JsonResponse({"error": "No question provided"}, status=400)
        result = app.invoke(
            {
                "question": question,
                "document": [],
                "answer": "",
                "is_relevant": False,
            },
            config={"configurable": {"thread_id": thread_id}},
        )
        return JsonResponse(
            {"message": "Question answered successfully", "answer": result["answer"]},
            status=200,
        )