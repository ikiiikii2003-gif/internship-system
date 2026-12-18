
from rest_framework import serializers
from .models import InternshipRequest


class StudentSerializer(serializers.ModelSerializer):
    role = serializers.SerializerMethodField()

    class Meta:
        model = InternshipRequest._meta.get_field('student').remote_field.model
        fields = ['username', 'email', 'role']

    def get_role(self, obj):
        if obj.is_staff:
            return 'Admin'
        return 'Student'


class InternshipRequestSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)

    class Meta:
        model = InternshipRequest
        fields = [
            'id',
            'student',
            'company_name',
            'position',
            'start_date',
            'end_date',
            'status',
            'created_at'
        ]
        read_only_fields = ['id', 'student', 'status', 'created_at']

    def validate(self, data):
        start_date = data.get(
            'start_date',
            self.instance.start_date if self.instance else None
        )
        end_date = data.get(
            'end_date',
            self.instance.end_date if self.instance else None
        )

        if start_date and end_date and start_date >= end_date:
            raise serializers.ValidationError({
                'end_date': 'End date must be later than start date.'
            })

        return data
