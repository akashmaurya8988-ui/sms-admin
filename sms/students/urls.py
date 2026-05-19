from django.urls import path

from .views import (
    add_student,
    student_list,
    update_student,
    delete_student,
)


urlpatterns = [

    # =========================
    # STUDENT LIST
    # =========================

    path(
        'student-list/',
        student_list,
        name='student_list'
    ),

    # =========================
    # ADD STUDENT
    # =========================

    path(
        'add-student/',
        add_student,
        name='add_student'
    ),

    # =========================
    # UPDATE STUDENT
    # =========================

    path(
        'update-student/<int:id>/',
        update_student,
        name='update_student'
    ),

    # =========================
    # DELETE STUDENT
    # =========================

    path(
        'delete-student/<int:id>/',
        delete_student,
        name='delete_student'
    ),

]