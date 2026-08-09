from django.shortcuts import render
from .models import Student


def students_list(request):
    template = 'school/students_list.html'

    # используйте этот параметр для упорядочивания результатов
    ordering = 'group'

    context = {
        'object_list': Student.objects.order_by(ordering).prefetch_related('teachers')
    }

    return render(request, template, context)