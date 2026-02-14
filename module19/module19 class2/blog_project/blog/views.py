from django.shortcuts import render
from django.http import HttpResponse
from .models import Post

# Create your views here.
def home(request):
    return HttpResponse("hello i am home")

def about(request):
    return HttpResponse("hello i am about")

def post_title(request):
    result =""
    post_table = Post.objects.all() 
    for post in post_table:
        result = result + post.title +"<br/>"
    return HttpResponse(result)

def all_books(request):
    post_table = Post.objects.all() 
    context = {
          "name":"Ahnaf",
          "post_table": post_table,
      }
    return render(request, "book.html",context)

def post_detail(request,post_id):
    result = ""
    post_table =Post.objects.get(id=post_id)
    
    result =f"{post_table.title}<br/>{post_table.author}<br/>{post_table.year}"
    return HttpResponse(result)
