from rest_framework import serializers
from .models import course

class courseSerializer(serializers.Serializer):

    #course_id=serializers.IntegerField(primary_key=True)
    course_name=serializers.CharField(max_length=100)
    teacher_name=serializers.CharField(max_length=100)
    course_duration=serializers.IntegerField()
    course_fee=serializers.IntegerField()
    seats=serializers.IntegerField()
    

    def create(self, validated_data):
        return course.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.course_name = validated_data.get('course_name', instance.course_name)
        instance.teacher_name = validated_data.get('teacher_name', instance.teacher_name)
        instance.course_duration = validated_data.get('course_duration', instance.course_duration)
        instance.course_fee = validated_data.get('course_fee', instance.course_fee)
        instance.seats = validated_data.get('seats', instance.seats)
        instance.save()
        
        return instance