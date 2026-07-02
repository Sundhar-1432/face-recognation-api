from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from face_app.face_recognition.create_embeded import FaceRecognitionSystem

system = FaceRecognitionSystem()

class face_recognition(APIView):
    def post(self, request):
        image1 = request.FILES.get("image1")
        image2 = request.FILES.get("image2")

        if not image1 or not image2:
            return Response({
                "success": False,
                "message": "Both images are required."
            }, status=400)

        result = system.compare_faces(image1, image2)

        return Response(result)

        
    def patch(self, request):

        return Response("this is from patch method")
    def put(self, request):
        return Response("this is from put method")