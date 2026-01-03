from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import (UserProfile, Follow, City, HashTag,
                    Post, PostContent, PostLike, Review, ReviewLike)


class PostInline(admin.TabularInline, TranslationAdmin):
    model = Post
    extra = 1


@admin.register(Post)
class PostAdmin(TranslationAdmin):
    list_display = (PostContent,)

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


admin.site.register(UserProfile)
admin.site.register(Follow)
admin.site.register(City)
admin.site.register(HashTag)
admin.site.register(PostLike)
admin.site.register(Review)
admin.site.register(ReviewLike)





