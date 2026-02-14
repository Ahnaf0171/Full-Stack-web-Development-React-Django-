from django.http import HttpResponse
from django.shortcuts import render
from . models import Post, ExtraInfo, comment, Tag
from django.db import models

# Create your views here.

def index(request):
    ''' 1st type of add
    my_post = Post(
        title = "first Post",
        content = "this is my first post",
        published = True,
    )
    my_post.save()
    # INSERT INTO blog_post (title, content, published) VALUES ("first post", "this is my first post", True)   
    # 2nd type of add 
    Post.objects.create(
         title = "third Post",
        content = "this is my third post",
        published = False,
    )
    '''
    #for all select * from Post
    all_post = Post.objects.all()
    #print(all_post)
    #for post in all_post:
        #print(post.title)
    #print(all_post[0].title)
    #print("1st post")
    #filter
    #second_post = Post.objects.get(id=2")
    
    # For 1 query answer
    first_post1 = Post.objects.get(title="first Post")
    #print(first_post.content)

    #some rows so use filter
    #select * from Post where published = True
    published_table = Post.objects.filter(published= True)
    #print(published_table)

    # some rows so use filter
    p_table = Post.objects.all().exclude(published = False)
    #print(p_table)

    # lookups
    #Select * from Post where title like '%my%'
    table = Post.objects.filter( title__icontains = "my")
    #print(table)

    #id 1-3
    #table1 = Post.objects.filter(id__in =[1,3])  
    #print(table1)
    # Update 
    # update blog_post set title = "fifth Post" where id=2 
    
    #post1 = Post.objects.get(id=5)
    #post1.title = "fifth Post"
    #post1.save()
    #post2 = Post.objects.all()
    #for post in post2:
        #post.published = False
        #post.save()
    post4 = Post.objects.filter(published= False)
    #post4.update(published=True)
    
    #Delete
    #post5 = Post.objects.get(id=7)
    #post5.delete()
    
    '''comment.objects.create(
        content = "Nice writing",
        post_id = 1
    )
    comment.objects.create(
        content = "Nice post",
        post_id = 1
    )
    comment.objects.create(
        content = "Nice blog",
        post_id = 1
    )'''
    post7  = Post.objects.get(id=1)
    #print(post7.comment_set.all())
    #print(post7.com.all())
    comments = comment.objects.get(id=2)
    #print(comments.post)

    '''Tag.objects.bulk_create(
        [
            Tag(name = "python"),
            Tag(name = "django"),
            Tag(name= "HTML"),
        ]
    )'''
    post8 = Post.objects.get(id=2)

    tag1 = Tag.objects.get(id=1)
    tag2 = Tag.objects.get(id=2)

    post8.tags.add(tag1,tag2)

    #print(post8.tags.all())
    #print(tag1.tag.all())
    # print(tag2.post_set.all()) related name delete kore then migrate korle ata kaj korbe 

    # Advanced Query
    #chaining
    post9 = Post.objects.filter(published = True).filter(content__icontains = 'my').exclude(title__icontains ='third')
    #print(post9)

    #orderBy
    post10 = Post.objects.all().order_by('updated_at')
    post11 = Post.objects.all().order_by('-updated_at') # reverse
    #print(post10)
    #print(post11)

    # slicing
    post12 = Post.objects.all()[:2]
    #print(post12)

    #And or OR operation
    post13 = Post.objects.filter(models.Q(content__icontains = "my") | models.Q(title__icontains = "third"))
    #print(post13)

    post14 = Post.objects.filter(models.Q(content__icontains = "my") & models.Q(title__icontains = "third"))
    #print(post14)

    #Filter Related field
    post15 = Post.objects.filter(tags__name ="python")
    #print(post15)  
    
    post16 = Post.objects.filter(com__id = 2) # here com is a related name 
    #print(post16)
    post17 = Post.objects.all() 
    ''' 1+N problem database a 100 ta row thakle query cholbe 101 ta 
    for post in post17:
        print(post.title)
        for comments in post.com.all():  
            print(comments.content)
    '''

    
    # prefetch_related is for backword
    post18 = Post.objects.all().prefetch_related('com')
    #print(post18)

    #select_related is fro forward (it means in the table any instance will show)
    comment1 = comment.objects.all()

    ''' all comment er post ki ki  
    for c in comment1:
        print(c.content)
        print(c.post)
    '''
    comment2 = comment.objects.all().select_related('post')
    
    for c1 in comment2:
        print(c1.content)
        print(c1.post.title)





    

 
    return HttpResponse("hello i am ahnaf")
