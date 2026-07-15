from django.shortcuts import render
from rest_framework.decorators import APIView
from acc_app.models import Account 
from django.http import HttpResponse
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import APIView
from django.db import IntegrityError
from django.core.exceptions import ValidationError

# Create your views here.



class AccountView(APIView): 

    def get(self, request):
        accounts = Account.objects.all().values(
            "account_number",
            "acc_holder_name",
            "acc_type",
            "balance"
        )

        return Response(
            {
                "status": "success",
                "message": "Accounts retrieved successfully.",
                "count": accounts.count(),
                "accounts": list(accounts),
            },
            status=status.HTTP_200_OK,
        )


    def post(self, request, *args, **kwargs):
        account_number = request.GET.get('account_number')
        name = request.GET.get('name')
        acc_type = request.GET.get('acc_type')
        if not account_number or not name or not acc_type:
            return Response(
                {
                    "status": "error",
                    "message": "account_number, name and acc_type are required."
                },
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            
            # account = Account.objects.create(account_number = account_number, acc_holder_name=name, acc_type=acc_type)
            account = Account(
            account_number=account_number,
            acc_holder_name=name,
            acc_type=acc_type,
            )

            account.full_clean()   # Validates choices and other fields
            account.save()
            return Response(
                {"status": "success","message": "Account created successfully.","account_id": account.id},status=status.HTTP_201_CREATED)
        except IntegrityError as e:
            return Response(
                {
                    "status": "error",
                    "message": "Database integrity error.",
                    "details": str(e),
                },
                status=status.HTTP_400_BAD_REQUEST,
            )
        except Exception as e:
            return Response(
                {
                    "status": "error",
                    "message": "An unexpected error occurred.",
                    "details": str(e),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

class AccountUpdateView(APIView):
    def put(self,request):
        account_number = request.data.get('account_numer')

        if not account_number:
            return Response(
                {"error": "account_number is required."},status=status.HTTP_400_BAD_REQUEST)
        
        try:
            account = Account.objects.get(account_numer= account_number)
            account.acc_holder_name = request.data.get("name", account.acc_holder_name)
            account.acc_type = request.data.get("acc_type", account.acc_type)
            account.balance = request.data.get("balance", account.balance)

            account.full_clean()
            account.save()

            return Response({"error":"Account updated successfully."},status=status.HTTP_200_OK)
        
        except Account.DoesNotExist:
            return Response({"error":"Account not found."},status=status.HTTP_404_NOT_FOUND)
        
        except ValidationError as e:
            return Response({"error":e.message_dict},status=status.HTTP_400_BAD_REQUEST)



class AccountPatchView(APIView):
    def patch(self, request):
        account_number = request.data.get("account_number")

        if not account_number:
            return Response({"status": "error", "message": "account_number is required."},status=status.HTTP_400_BAD_REQUEST)

        try:
            account = Account.objects.get(account_number=account_number)
            if "name" in request.data:
                account.acc_holder_name = request.data["name"]
            if "acc_type" in request.data:
                account.acc_type = request.data["acc_type"]
            if "balance" in request.data:
                account.balance = request.data["balance"]

            account.full_clean()
            account.save()
            return Response({"status": "success","message": "Account partially updated successfully."},status=status.HTTP_200_OK)

        except Account.DoesNotExist:
            return Response({"status": "error", "message": "Account not found."},status=status.HTTP_404_NOT_FOUND)
        except ValidationError as e:
            return Response({"status": "error", "details": e.message_dict},status=status.HTTP_400_BAD_REQUEST)
        