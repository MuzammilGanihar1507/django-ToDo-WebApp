from django.urls import path
from .views import *

urlpatterns = [
    # base urls
    path("", home, name='home'),
    path("add-task/", add_task, name='add_task'),
    path("completed-tasks/", completed, name='completed'),
    path("deleted-tasks/", deleted, name='deleted'),
    path("about/", about, name='about'),

    # home page
    path("complete-all-tasks/", complete_all_tasks, name='complete_all_tasks'),
    path("delete-all-tasks/", delete_all_tasks, name='delete_all_tasks'),

    # operations on tasks
    path("update/<int:id>", update_task, name='update_task'),
    path("complete_task/<int:id>", complete_task, name='complete_task'),
    path("delete_task/<int:id>", delete_task, name='delete_task'),

    # completed page
    path("restore-completed-task/<int:id>", restore_completed_task, name='restore_completed_task'),
    path("restore-all-completed-tasks/", restore_all_completed_tasks, name='restore_all_completed_tasks'),
    path("delete-completed-task/<int:id>", delete_completed_task, name='delete_completed_task'),
    path("delete-all-completed-tasks/", delete_all_completed_tasks, name='delete_all_completed_tasks'),

    # deleted page
    path("restore-deleted-task/<int:id>", restore_deleted_task, name='restore_deleted_task'),
    path("restore-all-deleted-tasks/", restore_all_deleted_task, name='restore_all_deleted_task'),
    path("delete-deleted-task/<int:id>", delete_deleted_task, name='delete_deleted_task'),
    path("delete-all-deleted-tasks/", delete_all_deleted_task, name='delete_all_deleted_task'),

]