from rest_framework.views import APIView
from rest_framework.response import Response

#UploadView
class UploadPdf(APIView):
    def post(self, request):
        return Response({'message': 'upload endpoint working'})
#ChatView
def post(request):
    return Response({'message': 'chat endpoint working'})