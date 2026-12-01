from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def student_list(request):
    return render(request, 'students/list.html', {'students': Student.objects.all()})

def student_add(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST['name'],
            age=request.POST['age'],
            email=request.POST['email'],
            course=request.POST['course'],
        )
        return redirect('student_list')
    return render(request, 'students/form.html', {'title': 'Add Student'})

def student_edit(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.email = request.POST['email']
        student.course = request.POST['course']
        student.save()
        return redirect('student_list')
    return render(request, 'students/form.html', {'student': student, 'title': 'Edit Student'})

def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'students/delete.html', {'student': student})