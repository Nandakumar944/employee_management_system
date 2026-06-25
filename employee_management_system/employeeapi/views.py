from django.http import JsonResponse 
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view
from .models import Employee
from .serializers import EmployeeSerializer
import json

def build_response(success, message, status, data=None, errors=None):
    response_data = {
        "success": success,
        "message": message,
    }

    if data is not None:
        response_data["data"] = data

    if errors is not None:
        response_data["errors"] = errors

    return JsonResponse(response_data, status=status)


@csrf_exempt
@api_view(['GET', 'POST'])
def employee_list_view(request):

    if request.method == 'GET':
        employees = Employee.objects.all()
        serializer = EmployeeSerializer(employees, many=True)

        return build_response(
            True,
            'Employees fetched successfully',
            status=200,
            data=serializer.data
        )

    elif request.method == 'POST':
        try:
            request_data = json.loads(request.body)
        except json.JSONDecodeError:
            return build_response(
                False,
                'Invalid JSON data',
                status=400
            )

        serializer = EmployeeSerializer(data=request_data)

        if serializer.is_valid():
            serializer.save()

            return build_response(
                True,
                'Employee created successfully',
                status=201,
                data=serializer.data
            )

        return build_response(
            False,
            'Validation error',
            status=400,
            errors=serializer.errors
        )

    return build_response(
        False,
        'Only GET and POST methods are allowed',
        status=405
    )


@csrf_exempt
@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def employee_details_view(request, employee_id):

    try:
        employee = Employee.objects.get(id=employee_id)

    except Employee.DoesNotExist:
        return build_response(
            False,
            'Employee not found',
            status=404
        )

    if request.method == 'GET':
        serializer = EmployeeSerializer(employee)

        return build_response(
            True,
            'Employee fetched successfully',
            status=200,
            data=serializer.data
        )

    elif request.method == 'PUT':

        try:
            request_data = json.loads(request.body)
        except json.JSONDecodeError:
            return build_response(
                False,
                'Invalid JSON data',
                status=400
            )

        serializer = EmployeeSerializer(
            instance=employee,
            data=request_data
        )

        if serializer.is_valid():
            serializer.save()

            return build_response(
                True,
                'Employee updated successfully',
                status=200,
                data=serializer.data
            )

        return build_response(
            False,
            'Validation error',
            status=400,
            errors=serializer.errors
        )

    elif request.method == 'PATCH':

        try:
            request_data = json.loads(request.body)
        except json.JSONDecodeError:
            return build_response(
                False,
                'Invalid JSON data',
                status=400
            )

        serializer = EmployeeSerializer(
            instance=employee,
            data=request_data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            return build_response(
                True,
                'Employee updated successfully',
                status=200,
                data=serializer.data
            )

        return build_response(
            False,
            'Validation error',
            status=400,
            errors=serializer.errors
        )

    elif request.method == 'DELETE':
        employee.delete()

        return build_response(
            True,
            'Employee deleted successfully',
            status=200
        )

    return build_response(
        False,
        'Only GET, PUT, PATCH and DELETE methods are allowed',
        status=405
    )