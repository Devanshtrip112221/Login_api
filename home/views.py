# from django.shortcuts import render
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from .models import student
# from .serializers import studentserilazers

# Create your views here.

# class studentAPI(APIView):
#     def get(self,request):
#         queryset = student.objects.all
#         serializers = studentserilazers(queryset,many = True)
#         return Response({
#             "status" : True,
#             "data" : serializers.data

#         })


from rest_framework.views import APIView
from rest_framework.response import Response
from .models import student
from .serializers import studentserilazers, LoginSerilazers
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token           

class studentAPI(APIView):
    def get(self, request):
        queryset = student.objects.all()
        serializer = studentserilazers(queryset, many=True)

        return Response({
            "status": True,
            "data": serializer.data
        })
    
class loginAPI(APIView):
    def post(self, request):
        serializer = LoginSerilazers(data=request.data)

        if not serializer.is_valid():
            return Response({
                "status": False,
                "errors": serializer.errors
            })

        username = serializer.validated_data['username']
        password = serializer.validated_data['password']

        user_obj = authenticate(username = username, password = password)
        if user_obj:
            token = Token.objects.get_or_create(user=user_obj)
            print(token)
            return Response({
            "status": True, 
            "data": {"token": ""}
            
        })  
        return Response({
            "status": False,
            "data": {},
            "massages":'invalid data'
        })  