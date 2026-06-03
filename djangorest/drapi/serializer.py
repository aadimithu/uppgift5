from rest_framework import serializers


class courseSerializer(serializers.Serializer):

    #course_id=serializers.IntegerField(primary_key=True)
    course_name=serializers.CharField(max_length=100)
    teacher_name=serializers.CharField(max_length=100)
    course_duration=serializers.IntegerField()
    course_fee=serializers.IntegerField()
    seats=serializers.IntegerField()
    