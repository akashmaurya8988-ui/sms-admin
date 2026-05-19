from django.shortcuts import render, redirect, get_object_or_404

from django.contrib.auth.decorators import login_required

from django.contrib import messages

from .models import Student


# =========================
# ADD STUDENT
# =========================

@login_required
def add_student(request):

    if request.method == 'POST':

        full_name = request.POST.get('full_name')

        email = request.POST.get('email')

        phone = request.POST.get('phone')

        roll_number = request.POST.get('roll_number')

        class_name = request.POST.get('class_name')

        gender = request.POST.get('gender')

        dob = request.POST.get('dob')

        address = request.POST.get('address')

        profile_pic = request.FILES.get('profile_pic')

        # Check Email Already Exists

        if Student.objects.filter(email=email).exists():

            messages.error(
                request,
                'Email already exists'
            )

            return redirect('add_student')

        # Create Student

        student = Student.objects.create(

            full_name=full_name,

            email=email,

            phone=phone,

            roll_number=roll_number,

            class_name=class_name,

            gender=gender,

            dob=dob,

            address=address,

            profile_pic=profile_pic
        )

        student.save()

        messages.success(
            request,
            'Student Added Successfully'
        )

        return redirect('add_student')

    return render(
        request,
        'add_student.html'
    )


# =========================
# ALL STUDENTS
# =========================

@login_required
def student_list(request):

    students = Student.objects.all().order_by('-id')

    context = {
        'students': students
    }

    return render(
        request,
        'student_list.html',
        context
    )


# =========================
# UPDATE STUDENT
# =========================

@login_required
def update_student(request, id):

    student = get_object_or_404(
        Student,
        id=id
    )

    if request.method == 'POST':

        student.full_name = request.POST.get(
            'full_name'
        )

        student.email = request.POST.get(
            'email'
        )

        student.phone = request.POST.get(
            'phone'
        )

        student.roll_number = request.POST.get(
            'roll_number'
        )

        student.class_name = request.POST.get(
            'class_name'
        )

        student.gender = request.POST.get(
            'gender'
        )

        student.dob = request.POST.get(
            'dob'
        )

        student.address = request.POST.get(
            'address'
        )

        # Update Image

        if request.FILES.get('profile_pic'):

            student.profile_pic = request.FILES.get(
                'profile_pic'
            )

        student.save()

        messages.success(
            request,
            'Student Updated Successfully'
        )

        return redirect('student_list')

    context = {
        'student': student
    }

    return render(
        request,
        'update_student.html',
        context
    )


# =========================
# DELETE STUDENT
# =========================

@login_required
def delete_student(request, id):

    student = get_object_or_404(
        Student,
        id=id
    )

    if request.method == 'POST':

        student.delete()

        messages.success(
            request,
            'Student Deleted Successfully'
        )

        return redirect('student_list')

    context = {
        'student': student
    }

    return render(
        request,
        'delete_student.html',
        context
    )