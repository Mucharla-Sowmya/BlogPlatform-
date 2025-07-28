from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Post
from .forms import PostForm, RegisterForm, ProfileForm, CommentForm

# 🏠 Home view
def home(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'myapp/home.html', {'posts': posts})


# ➕ Add Post (login required)
@login_required
def add_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('home')
    else:
        form = PostForm()
    return render(request, 'myapp/add_post.html', {'form': form})


# ✏️ Edit Post (only by owner)
@login_required
def edit_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, author=request.user)
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('post_detail', post_id=post.id)
    else:
        form = PostForm(instance=post)
    return render(request, 'myapp/edit_post.html', {'form': form})


# ❌ Delete Post (only by owner)
@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if post.author != request.user:
        return redirect('home')

    if request.method == 'POST':
        post.delete()
        return redirect('home')

    return render(request, 'myapp/delete_post.html', {'post': post})


# 🧾 Post Detail & Comment Section
def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    comments = post.comments.all().order_by('-created_at')

    if request.method == 'POST':
        if request.user.is_authenticated:
            form = CommentForm(request.POST)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.post = post
                comment.author = request.user
                comment.save()
                return redirect('post_detail', post_id=post.id)
        else:
            return redirect('login')
    else:
        form = CommentForm()

    return render(request, 'myapp/post_detail.html', {
        'post': post,
        'comments': comments,
        'form': form
    })


# 👤 Public Profile
def user_profile(request, username):
    user = get_object_or_404(User, username=username)
    posts = Post.objects.filter(author=user).order_by('-created_at')
    return render(request, 'myapp/user_profile.html', {
        'profile_user': user,
        'posts': posts
    })


# 👋 Logout
def logout_view(request):
    logout(request)
    return redirect('home')


# 📝 Register
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})


# 🔧 Profile Edit View
@login_required
def profile_edit(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=request.user.profile)
        if form.is_valid():
            form.save()

            # Change password if provided
            password = request.POST.get('password')
            if password:
                request.user.set_password(password)
                request.user.save()
                update_session_auth_hash(request, request.user)  # Keep user logged in

            return redirect('user_profile', username=request.user.username)
    else:
        form = ProfileForm(instance=request.user.profile)

    return render(request, 'myapp/profile_edit.html', {'form': form})
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import update_session_auth_hash

from .forms import UserForm, ProfileForm, CustomPasswordChangeForm

@login_required
def profile_edit(request):
    if request.method == 'POST':
        u_form = UserForm(request.POST, instance=request.user)
        p_form = ProfileForm(request.POST, request.FILES, instance=request.user.profile)
        pw_form = CustomPasswordChangeForm(user=request.user, data=request.POST)

        if u_form.is_valid() and p_form.is_valid() and (not request.POST.get('old_password') or pw_form.is_valid()):
            u_form.save()
            p_form.save()

            # If password was submitted & valid, update it
            if request.POST.get('old_password') and pw_form.is_valid():
                pw_form.save()
                update_session_auth_hash(request, pw_form.user)  # Don't log out

            messages.success(request, 'Profile updated successfully.')
            return redirect('profile_edit')
    else:
        u_form = UserForm(instance=request.user)
        p_form = ProfileForm(instance=request.user.profile)
        pw_form = CustomPasswordChangeForm(user=request.user)

    return render(request, 'myapp/profile_edit.html', {
    'user_form': u_form,
    'profile_form': p_form,
    'password_form': pw_form,
})

