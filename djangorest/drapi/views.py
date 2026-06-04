from django.shortcuts import render
from .models import course
from .serializer import courseSerializer
from rest_framework.renderers import JSONRenderer
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
import io
from rest_framework.parsers import JSONParser
# Create your views here.
#Quueryset
def course_info(request):
    #comples Data
    ai=course.objects.all()
    #python dict
    serez=courseSerializer(ai, many=True)
    #render json
    jeson_data=JSONRenderer().render(serez.data)
    #jeson sent to user
    return HttpResponse(jeson_data, content_type='application/json')

#Model instance

def course_instance(request,pk):
    #comples Data
    ai=course.objects.get(id=pk)
    #python dict
    serez=courseSerializer(ai)
    #render json
    jeson_data=JSONRenderer().render(serez.data)
    #jeson sent to user
    return HttpResponse(jeson_data, content_type='application/json')
@csrf_exempt
def course_create(request):
    if request.method=='POST':
        jeson_data=request.body
        stream=io.BytesIO(jeson_data)
        pythondata=JSONParser().parse(stream)
        serz=courseSerializer(data=pythondata)
        if serz.is_valid():
            serz.save()
            res={"msg":"Course created successfully"}
            json_data=JSONRenderer().render(res)
            return HttpResponse(json_data, content_type='application/json')
        json_data=JSONRenderer().render(serz.errors)
        return HttpResponse(json_data, content_type='application/json')
    
    if request.method=='PUT':
        jeson_data=request.body
        stream = io.BytesIO(jeson_data)
        pythondata=JSONParser().parse(stream)
        id=pythondata.get('id')
        ai=course.objects.get(id=id)
        serz=courseSerializer(ai, data=pythondata, partial=True)

        if serz.is_valid():
            serz.save()
            res={"msg":"data updated successfully"}
            json_data=JSONRenderer().render(res)
            return HttpResponse(json_data, content_type='application/json')
        json_data=JSONRenderer().render(serz.errors)
        return HttpResponse(json_data, content_type='application/json')
    
