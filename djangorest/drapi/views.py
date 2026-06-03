from django.shortcuts import render
from .models import course
from .serializer import courseSerializer
from rest_framework.renderers import JSONRenderer
from django.http import HttpResponse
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