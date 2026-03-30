from django.shortcuts import render, get_object_or_404, redirect
from .models import Student
from django import forms

# Create your views here.
# Form
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'student_id', 'is_present', 'date']


# LIST VIEW
def student_list(request):
    students = Student.objects.all()
    return render(request, 'attendence/student_list.html', {'students': students})


# DETAIL VIEW
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'attendence/student_detail.html', {'student': student})


# CREATE VIEW
def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'attendence/student_form.html', {'form': form})


# UPDATE VIEW
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'attendence/student_form.html', {'form': form})


# DELETE VIEW
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'attendence/student_confirm_delete.html', {'student': student})
