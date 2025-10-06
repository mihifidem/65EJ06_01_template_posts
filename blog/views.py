from django.shortcuts import render, get_object_or_404
from .models import Post

def lista_posts(request):
    posts = Post.objects.all().order_by('-fecha_publicacion')
    total_P = posts.count()
    titulo = f"Hay {total_P} publicaci{'ones' if total_P != 1 else 'ón'}"
    return render(request,'blog/lista_posts.html',{"posts":posts,"titulo":titulo})

def detalle_post(request,post_id):
    post = get_object_or_404(Post, id=post_id)
    return render(request,'blog/detalle_post.html',{"post":post})