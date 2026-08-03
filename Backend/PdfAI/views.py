import logging
import os

from rest_framework.views import APIView
from .Vector_Store import ingest
from chatbot.graph import app
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

logger = logging.getLogger(__name__)


#UploadView
@method_decorator(csrf_exempt, name="dispatch")
class UploadPdf(APIView):
    def post(self, request):
        pdf_file = request.FILES.get('pdf_file')
        if not pdf_file:
            return JsonResponse({"error": "No PDF file provided"}, status=400)
        try:
            # Save the uploaded file, then create its vector store.
            os.makedirs("uploads", exist_ok=True)
            pdf_path = f"uploads/{os.path.basename(pdf_file.name)}"
            with open(pdf_path, "wb") as file_handle:
                for chunk in pdf_file.chunks():
                    file_handle.write(chunk)

            ingest(pdf_path, reset=True)
            return JsonResponse({"message": "PDF uploaded successfully"})
        except Exception:
            logger.exception("PDF upload or ingestion failed")
            return JsonResponse(
                {"error": "Unable to process this PDF. Check the Render logs for details."},
                status=500,
            )
# ChatView — use APIView so request.data works for JSON (e.g. Postman)
@method_decorator(csrf_exempt, name="dispatch")
class ChatView(APIView):
    def post(self, request):
        question = request.data.get("question")
        thread_id = request.data.get("thread_id", "default")
        if not question:
            return JsonResponse({"error": "No question provided"}, status=400)
        try:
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
        except Exception:
            logger.exception("Chat request failed")
            return JsonResponse(
                {"error": "Unable to answer this question. Check the Render logs for details."},
                status=500,
            )
