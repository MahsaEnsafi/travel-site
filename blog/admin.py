from django.contrib import admin
from blog.models import Post,Category,Comments
from django_summernote.admin import SummernoteModelAdmin

admin.site.enable_nav_sidebar = False
class PostAdmin(SummernoteModelAdmin):
    date_hierarchy='created_date'
    list_display=['title','author_fk']

class CommentAdmin(admin.ModelAdmin):
    date_hierarchy='created_date'
    list_display=['name','post','approved']

admin.site.register(Category)
admin.site.register(Post,PostAdmin)
admin.site.register(Comments,CommentAdmin)
# Register your models here.
