from .models import HashTag, Post, Review
from modeltranslation.translator import TranslationOptions,register

@register(HashTag)
class HashTagTranslationOptions(TranslationOptions):
    fields = ('hashtag_name', )

@register(Post)
class PostTranslationOptions(TranslationOptions):
    fields = ('description', )

@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('comment', )