from django.shortcuts import render
from django.contrib.auth import authenticate

from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status



class LoginView(APIView):
    def post(self,request):
        username = request.data.get('username')
        password= request.data.get('password')


        user = authenticate(username = username, password= password)
        if not user:
            return Response({'error': 'Invalid credentianl'}, status = status.HTTP_401_UNAUTHORIZED)

    #    delete any old token
        Token.objects.filter(user = user).delete()


    # create new token
        token = Token.objects.create(user = user)


        return Response({'message': 'Login successful', 'token': token.key})




class LogoutView(APIView):
    def post(self, request):

        auth_header = (
            request.headers.get('Authorization')
            or request.META.get('HTTP_AUTHORIZATION')
        )

        if not auth_header:
            return Response({'error': 'Token not provided'}, status=status.HTTP_400_BAD_REQUEST)

        #  for Clean up header
        token_key = auth_header.replace('Token', '').strip()
        print("Received token in logout:", token_key)

        try:
            token = Token.objects.get(key=token_key)
            token.delete()
            return Response({'message': 'Logout successful'}, status=status.HTTP_200_OK)
        except Token.DoesNotExist:
            return Response({'error': 'Invalid token'}, status=status.HTTP_400_BAD_REQUEST)



# class LogoutView(APIView):
#     def post(self,request):
#         token_key =request.headers.get('Authorization')

#         if not token_key:

#          return Response({'error': 'Token not provided'}, status=status.HTTP_400_BAD_REQUEST)


#         token_key = token_key.replace('Token', ' ')
#         try:
#             token = Token.objects.get(key = token_key)
#             token.delete()
#             return Response({'message':"logout Succesfully"})
#         except Token.DoesNotExist:
#             return Response({'error':'Invalid token'},status=status.HTTP_400_BAD_REQUEST)
