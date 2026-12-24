from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.db.models import Q

from .models import Topic, Entry
from .forms import TopicForm, EntryForm

def index(request):
    """The home page for Learniing Log."""
    return render(request, 'learning_logs/index.html')

def topic(request, topic_id):
    """Show a single topic and all its entries."""
    topic = Topic.objects.get(id=topic_id)
    # Make sure the topic belongs to the current user.
    if topic.owner != request.user and not topic.public:
        raise Http404

    entries = topic.entry_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entries}
    return render(request, 'learning_logs/topic.html', context)

def topics(request):
    """Show all topics: own + public."""
    if request.user.is_authenticated:
        topics = Topic.objects.filter(
            Q(owner=request.user) | Q(public=True)
        ).order_by('date_added')
    else:
        topics = Topic.objects.filter(public=True).order_by('date_added')
    context = {'topics': topics}
    return render(request, 'learning_logs/topics.html', context)

@login_required
def new_topic(request):
    """Add a new topic."""
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = TopicForm()
    else:
        # POST data submitted; process data.
        form = TopicForm(data=request.POST)
        if form.is_valid():
            new_topic = form.save(commit=False)
            new_topic.owner = request.user
            new_topic.save()
            return redirect('learning_logs:topics')

    # Display a blank or invalid form.
    context = {'form': form}
    return render(request, 'learning_logs/new_topic.html', context)

@login_required
def new_entry(request, topic_id):
    """Add a new entry for a particular topic."""
    topic = Topic.objects.get(id=topic_id)

    check_topic_owner(topic, request)

    if request.method != 'POST':
        # No data  submitted; create a blank form.
        form = EntryForm()
    else:
        # POST data submitted; process data.
        form = EntryForm(data=request.POST)
        if form.is_valid():
            new_entry = form.save(commit=False)
            new_entry.topic = topic
            new_entry.save()
            return redirect('learning_logs:topic', topic_id=topic_id)

    # Display a blank or invalid form.
    context = {'topic': topic, 'form': form}
    return render(request, 'learning_logs/new_entry.html', context)
@login_required
def delete_topic_entry(request, topic_id, entry_id):
    """Delete an existing topic or entry."""
    topic = Topic.objects.get(id=topic_id)

    check_topic_owner(topic, request)

    if request.method == 'POST':
        if 'delete_topic' in request.POST:
            topic.delete()
            return redirect('learning_logs:topics')
        elif 'delete_entry' in request.POST:
            entry = Entry.objects.get(id=entry_id)
            if entry.topic == topic:
                entry.delete()
            return redirect('learning_logs:topics', topic_id=topic.id)

@login_required
def rename_topic_entry(request, topic_id, entry_id):
    """Rename an existing topic or entry."""
    topic = Topic.objects.get(id=topic_id)

    check_topic_owner(topic, request)

    if request.method == 'POST':
        if 'rename_topic' in request.POST:
            topic.name = request.POST['topic_name']
            topic.save()
            return redirect('learning_logs:topic', topic_id=topic.id)
        elif 'rename_entry' in request.POST:
            entry = Entry.objects.get(id=entry_id)
            if entry.topic == topic:
                entry.text = request.POST['entry_name']
                entry.save()
            return redirect('learning_logs:topic', entry_id=entry.id)

    if entry_id:
        entry = Entry.objects.get(id=entry_id)
        context = {'topic': topic, 'entry': entry}
        return render(request, 'learning_logs/rename_entry.html', context)
    else:
        context = {'topic': topic}
        return render(request, 'learning_logs/rename_topic.html', context)

@login_required
def edit_entry(request, entry_id):
    """Edit an existing entry."""
    entry = Entry.objects.get(id=entry_id)
    topic = entry.topic
    check_topic_owner(topic, request)

    if request.method != 'POST':
        # Initial request; pre-fill form with the current entry.
        form = EntryForm(instance=entry)
    else:
        # POST data submitted; process data.
        form = EntryForm(instance=entry, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('learning_logs:topic', topic_id=topic.id)

    context = {'entry': entry, 'topic': topic, 'form': form}
    return render(request, 'learning_logs/edit_entry.html', context)

def check_topic_owner(topic, request):
    """Check if a user is the topic`s owner."""
    if topic.owner != request.user:
            raise Http404
