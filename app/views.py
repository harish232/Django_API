from django.shortcuts import render

# Create your views here.
from rest_framework.viewsets import ViewSet
from  app.serializers import *
from rest_framework.response import Response

class StudentCrudByVS(ViewSet):
    def list(self,request):
        QLSTO=student.objects.all()
        SJO=StudentModelSerializer(QLSTO,many=True)
        return Response(SJO.data)
    def retrieve(self,request,pk):
        SO=student.objects.get(pk=pk)
        JO=StudentModelSerializer(SO)
        return Response (JO.data)
    def create(self,request):
        JD=request.data
        SORMO=StudentModelSerializer(data=JD)
        if SORMO.is_valid():
            SORMO.save()
            return Response({'success':'Data is created'})
        else:
            return Response({'Invalid':'Data is not valid'})
    def update(self,request,pk):
        JD=request.data
        SO=student.objects.get(pk=pk)
        SORMO=StudentModelSerializer(SO,data=JD)
        if SORMO.is_valid():
            SORMO.save()
            return Response({'success':'Data is update'})
        else:
            return Response({'Invalid':'Data not valid'})
        
    def partial_update(self,request,pk):
        JD=request.data
        SO=student.objects.get(pk=pk)
        SORMO=StudentModelSerializer(SO,data=JD,partial=True)
        if SORMO.is_valid():
            SORMO.save()
            return Response({'success':'Data is update'})
        else:
            return Response({'Invalid':'Data not valid'})
    def destroy(self,request,pk):
        SO=student.objects.get(pk=pk)
        SO.delete
        return Response({'Deleted':'data is deleted'})