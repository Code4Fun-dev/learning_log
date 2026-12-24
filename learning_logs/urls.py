"""Defines URL patterns for learning_logs."""

from django.urls import path

from . import views

app_name = 'learning_logs'
urlpatterns = [
    # Home page
    path('', views.index, name='index'),
    # Page that shows all topics.
    path('topics/', views.topics, name='topics'),
    # Detail page for a single topic.
    path('topics/<int:topic_id>/', views.topic, name='topic'),
    # Page for adding a new topic.
    path('new_topic/', views.new_topic, name='new_topic'),
    # Page for adding a new entry.
    path('new_entry/<int:topic_id>/', views.new_entry, name='new_entry'),
    # Page for editing an entry.
    path('edit_entry/<int:entry_id>/', views.edit_entry, name='edit_entry'),
    # Pages for deleting a topic and an entry.
    path('topics/<int:topic_id>/delete/',
         views.delete_topic_entry, name='delete_topic_entry'),
    path('topics/<int:topic_id>/entries/<int:entry_id>/delete/',
         views.delete_topic_entry, name='delete_topic_entry'),
    # Page for renaming a topic.
    path('topics/<int:topic_id>/rename/',
        views.rename_topic, name='rename_topic'),
]
