from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import authorwork
from .serializers import authorworkSerializer
from restserver.utils import paginate_queryset
from django.db.models import Q



class authorworkAPIView(APIView):
    def get(self, request, id=None):
        if id:
            product = authorwork.objects.filter(id=id).first()
            if product:
                serializer = authorworkSerializer(product)
                return Response({"status": "success", "data": serializer.data}, status=status.HTTP_200_OK)
            else:
                return Response({"status": "error", "msg": "Product not found"}, status=status.HTTP_404_NOT_FOUND)

        # Global search
        search = request.query_params.get("search", "").strip()
        products = authorwork.objects.all()

        # Build Q object for search
        search_q = Q()
        if search:
            search_q |= Q(name__icontains=search)
            search_q |= Q(description__icontains=search)
            search_q |= Q(gender__icontains=search)
            search_q |= Q(category__name__icontains=search)
            search_q |= Q(title_types__icontains=search)
            search_q |= Q(size_tags__icontains=search)

        # Additional filters
        filters = {}
        name = request.query_params.get("name")
        price = request.query_params.get("price")
        in_stock = request.query_params.get("in_stock")
        gender = request.query_params.get("gender")
        category = request.query_params.get("category")
        size_tags = request.query_params.get("size_tags")
        title_types = request.query_params.get("title_types")

        if name:
            filters["name__icontains"] = name
        if price:
            filters["price"] = price
        if in_stock is not None:
            if in_stock.lower() == "true":
                filters["in_stock"] = True
            elif in_stock.lower() == "false":
                filters["in_stock"] = False
        if gender:
            filters["gender__iexact"] = gender
        if category:
            filters["category__id"] = category
        if size_tags:
            filters["size_tags__contains"] = size_tags
        if title_types:
            filters["title_types"] = title_types

        # Final filtered queryset
        products = products.filter(search_q).filter(**filters).distinct()

        # Pagination
        products_page, pagination_data = paginate_queryset(products, request)
        serializer = authorworkSerializer(products_page, many=True)

        return Response({
            "status": "success",
            "data": serializer.data,
            "msg": "Products fetched successfully",
            "pagination": pagination_data
        }, status=status.HTTP_200_OK)

    def post(self, request, org_id=None):
        serializer = authorworkSerializer(data=request.data)
        if serializer.is_valid():
            product = serializer.save()
            return Response({
                "status": "success",
                "data": serializer.data,
                "msg": "Product created successfully"
            }, status=status.HTTP_200_OK)
        return Response({
            "status": "Please provide mandatory fields",
            "data": serializer.errors,
            "msg": "Please provide mandatory fields"
        }, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, id=None):
        if not id:
            return Response({"status": "error", "msg": "ID is required for update"}, status=status.HTTP_400_BAD_REQUEST)
        product = authorwork.objects.filter(id=id).first()
        if not product:
            return Response({"status": "error", "msg": "Product not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = authorworkSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": "success", "data": serializer.data}, status=status.HTTP_200_OK)
        return Response({"status": "error", "msg": "Invalid data", "data": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, id=None):
        if not id:
            return Response({"status": "error", "msg": "ID is required for partial update"}, status=status.HTTP_400_BAD_REQUEST)
        product = authorwork.objects.filter(id=id).first()
        if not product:
            return Response({"status": "error", "msg": "Product not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = authorworkSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": "success", "data": serializer.data}, status=status.HTTP_200_OK)
        return Response({"status": "error", "msg": "Invalid data", "data": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id=None):
        if not id:
            return Response({"status": "error", "msg": "ID is required for deletion"}, status=status.HTTP_400_BAD_REQUEST)
        product = authorwork.objects.filter(id=id).first()
        if not product:
            return Response({"status": "error", "msg": "Product not found"}, status=status.HTTP_404_NOT_FOUND)

        product.delete()
        return Response({"status": "success", "msg": "Product deleted successfully"}, status=status.HTTP_200_OK)